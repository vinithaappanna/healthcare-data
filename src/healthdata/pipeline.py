"""Claims pipeline: validate, dedupe, enrich, and aggregate to monthly marts.

Plain Python + CSV, no external services, so it runs anywhere. The pipeline
is append-only and idempotent: re-running with the same claims changes
nothing (dedupe on claim_id).
"""
from __future__ import annotations

import math
import re

import calendar
import csv
import datetime as dt
from bisect import bisect_right
from collections import Counter
from decimal import Decimal, InvalidOperation
from pathlib import Path
from tempfile import NamedTemporaryFile

from .claims import AGE_BANDS, PLAN_TYPES

FIELDNAMES = ["claim_id", "member_id", "plan_type", "age_band", "service_date",
              "procedure_code", "diagnosis_code", "billed_amount",
              "allowed_amount", "paid_amount", "status", "denial_reason", "data_origin"]

REQUIRED = ["claim_id", "member_id", "service_date", "billed_amount", "status"]
VALID_STATUSES = {"paid", "denied", "adjusted"}
INVALID_SERVICE_MONTH = "Invalid service date"


def parse_service_date(value) -> dt.date:
    """Require the YYYY-MM-DD form used by the service-month aggregates."""
    text = str(value)
    day = dt.date.fromisoformat(text)
    if day.isoformat() != text:
        raise ValueError("service date must use YYYY-MM-DD")
    return day



def has_fractional_cent(value) -> bool:
    """Identify sub-cent amounts from the input digits, without rounding them away."""
    try:
        decimal = Decimal(str(value))
    except InvalidOperation:
        return False  # non-numeric inputs are reported separately
    if not decimal.is_finite() or not decimal:
        return False  # non-finite inputs are also reported separately
    _, digits, exponent = decimal.as_tuple()
    return exponent < -2 and any(digits[exponent + 2:])


def validate(claim: dict) -> list[str]:
    """Return a list of problems with one claim; empty means clean."""
    problems = []
    for field in REQUIRED:
        if not claim.get(field):
            problems.append(f"missing {field}")
    if claim.get("claim_id") and not isinstance(claim["claim_id"], str):
        problems.append("claim_id must be text")
    import math
    try:
        billed = float(claim.get("billed_amount", 0))
        if not math.isfinite(billed):
            problems.append("billed_amount not finite")      # nan/inf would pass a < 0 test and poison every sum
        elif billed < 0:
            problems.append("negative billed_amount")
    except (TypeError, ValueError):
        problems.append("billed_amount not numeric")
    for field in ("allowed_amount", "paid_amount"):
        try:
            v = float(claim.get(field) or 0)
        except (TypeError, ValueError):
            problems.append(f"{field} not numeric")
            continue
        if not math.isfinite(v):
            problems.append(f"{field} not finite")
        elif v < 0:
            problems.append(f"negative {field}")
    for field in ("billed_amount", "allowed_amount", "paid_amount"):
        if has_fractional_cent(claim.get(field)):
            problems.append(f"{field} has a fractional cent")
    # Same rules the quality gates enforce, applied at the door so a bad row is rejected with a reason
    # instead of entering the store and failing the gates afterwards.
    try:
        billed_f, allowed_f, paid_f = (float(claim.get(f) or 0) for f in ("billed_amount", "allowed_amount", "paid_amount"))
        if all(math.isfinite(x) for x in (billed_f, allowed_f, paid_f)):
            if paid_f > allowed_f:
                problems.append(f"paid_amount {paid_f} exceeds allowed_amount {allowed_f}")
            if allowed_f > billed_f:
                problems.append(f"allowed_amount {allowed_f} exceeds billed_amount {billed_f}")
    except (TypeError, ValueError):
        pass        # already reported as not numeric
    if claim.get("service_date"):
        try:
            parse_service_date(claim["service_date"])
        except ValueError:
            problems.append(f"unparseable service_date {claim['service_date']!r}")
    if claim.get("plan_type") and claim["plan_type"] not in PLAN_TYPES:
        problems.append(f"unknown plan_type {claim['plan_type']!r}")
    if claim.get("age_band") and claim["age_band"] not in AGE_BANDS:
        problems.append(f"unknown age_band {claim['age_band']!r}")
    if claim.get("member_id") and not str(claim["member_id"]).strip():
        problems.append("blank member_id")
    if claim.get("status") and claim["status"] not in VALID_STATUSES:
        problems.append(f"unknown status {claim['status']!r}")
    status = claim.get("status")
    reason = claim.get("denial_reason")
    if status == "denied" and (not isinstance(reason, str) or not reason.strip()):
        problems.append("denied without denial_reason")
    if status in ("paid", "adjusted") and reason:
        problems.append(f"denial_reason on a {status} claim")
    try:
        paid = float(claim.get("paid_amount") or 0)
    except (TypeError, ValueError):
        pass  # reported by amount validation above
    else:
        if math.isfinite(paid) and paid >= 0:
            if status == "denied" and paid != 0:
                problems.append("denied claim has a payment")
            elif status in ("paid", "adjusted") and paid == 0:
                problems.append(f"{status} claim has no payment")
    return problems


REDATE_TAG = "2026-11-23"       # data_origin suffix for rows whose service_date was redistributed


# A new service year takes over the year views once stored service dates in it
# reach this month (April), so a few January claims do not replace a full year.
YEAR_TAKEOVER_MONTH = 4


def reporting_date(days) -> dt.date:
    """The latest date of the service year that year views describe: the latest
    stored year, unless its latest date is before April and the year before it
    has records, in which case the year before."""
    days = list(days)
    latest = max(days)
    if latest.month < YEAR_TAKEOVER_MONTH:
        prior = [d for d in days if d.year == latest.year - 1]
        if prior:
            return max(prior)
    return latest


class InvalidStoredClaims(ValueError):
    """The existing CSV has an invalid structure and must not be rewritten."""


class DuplicateStoredClaim(InvalidStoredClaims):
    """The CSV contains more than one stored row for the same claim ID ignoring case and padding."""


def read_stored_rows(path: Path) -> list[dict]:
    """Read structurally valid claims rows without dropping duplicate IDs."""
    try:
        with path.open(newline="", encoding="utf-8") as fh:
            reader = csv.DictReader(fh, strict=True)
            header = reader.fieldnames or []
            if len(header) != len(FIELDNAMES) or set(header) != set(FIELDNAMES):
                raise InvalidStoredClaims("stored CSV header must contain each claims column exactly once")
            rows = []
            for row in reader:
                if None in row or None in row.values():
                    raise InvalidStoredClaims(f"stored CSV row ending at line {reader.line_num} has the wrong number of fields")
                rows.append(row)
            return rows
    except (csv.Error, UnicodeError) as exc:
        raise InvalidStoredClaims("stored CSV could not be parsed as UTF-8 claims data") from exc


class Pipeline:
    """Append claims to a CSV store and rebuild aggregates."""

    def __init__(self, store_path):
        self.store_path = Path(store_path)

    def load_store(self) -> dict[str, dict]:
        if not self.store_path.exists():
            return {}
        store = {}
        normalized = set()
        for row in read_stored_rows(self.store_path):
            cid = row["claim_id"]
            key = cid.strip().upper()
            if key in normalized:
                raise DuplicateStoredClaim("duplicate claim id in stored CSV; run the gates query for details")
            normalized.add(key)
            store[cid] = row
        return store

    def _write_store(self, store: dict[str, dict]) -> None:
        """Replace the CSV only after its new contents have been written."""
        self.store_path.parent.mkdir(parents=True, exist_ok=True)
        temp = None
        try:
            with NamedTemporaryFile(mode="w", newline="", encoding="utf-8", delete=False,
                                    dir=self.store_path.parent, prefix=f".{self.store_path.name}-") as fh:
                temp = Path(fh.name)
                writer = csv.DictWriter(fh, fieldnames=FIELDNAMES)
                writer.writeheader()
                writer.writerows(store.values())
            temp.replace(self.store_path)
        finally:
            if temp is not None:
                temp.unlink(missing_ok=True)

    def ingest(self, claims: list[dict], *, expected_new: int | None = None) -> dict:
        """Validate and append new claims. Returns ingest stats; bad rows are
        rejected with their problems listed; an id already in the store is kept as is
        (first row wins) and counted in `duplicates`; ids with padding spaces or that
        differ from a known id only in case are rejected. If expected_new is set,
        any rejection, duplicate or count mismatch prevents the entire write.
        accepted counts valid new rows; added counts rows actually written."""
        store = self.load_store()
        original_total = len(store)
        rejected = []
        added = 0
        duplicates = 0
        folded = {k.strip().upper(): k for k in store}      # case/space-insensitive view of known ids
        for claim in claims:
            problems = validate(claim)
            cid = claim.get("claim_id")
            if isinstance(cid, str) and cid and not problems:
                if cid != cid.strip():
                    problems = ["claim_id has surrounding spaces"]
                elif cid not in store and cid.upper() in folded:
                    problems = [f"claim_id differs only in case from existing {folded[cid.upper()]!r}"]
            if problems:
                rejected.append({"claim_id": claim.get("claim_id", "?"),
                                 "problems": problems})
                continue
            if claim["claim_id"] in store:
                duplicates += 1          # first row wins; counted so a replayed batch is visible
                continue
            folded[claim["claim_id"].upper()] = claim["claim_id"]
            store[claim["claim_id"]] = {name: claim.get(name, "") for name in FIELDNAMES}
            store[claim["claim_id"]]["data_origin"] = claim.get("data_origin") or "generated"
            added += 1
        if expected_new is not None and (added != expected_new or rejected or duplicates):
            return {"added": 0, "accepted": added, "duplicates": duplicates,
                    "rejected": rejected, "total": original_total}
        if added or not self.store_path.exists():
            self._write_store(store)
        stats = {"added": added, "duplicates": duplicates, "rejected": rejected, "total": len(store)}
        if expected_new is not None:
            stats["accepted"] = added
        return stats

    def harmonize_members(self) -> int:
        """Repair older synthetic history in place: one stable plan_type and
        age_band per member (claims.member_profile), and no age-implausible
        procedure/diagnosis (claims.repair_age_plausibility). Changed rows get
        data_origin = ORIGIN_REGENERATED so regenerated history stays
        distinguishable from claims generated under the current rules.
        Idempotent; returns the number of rows changed."""
        from .claims import ORIGIN_REGENERATED, member_profile, repair_age_plausibility

        store = self.load_store()
        changed = 0
        for row in store.values():
            plan, band = member_profile(row["member_id"])
            touched = False
            if row["plan_type"] != plan or row["age_band"] != band:
                row["plan_type"], row["age_band"] = plan, band
                touched = True
            if repair_age_plausibility(row):
                touched = True
            if touched:
                row["data_origin"] = ORIGIN_REGENERATED
                changed += 1
        changed += self._repair_unsupported_duplicate_denials(store)
        changed += self._redistribute_service_dates(store)
        if changed:
            self._write_store(store)
        return changed

    @staticmethod
    def _repair_unsupported_duplicate_denials(store: dict) -> int:
        """Older history drew "duplicate claim" at random, so many denials had no
        earlier matching claim. Reassign those to another denial reason, chosen
        by hash of claim_id (status, amounts and the denial itself are kept) and
        tag the row regenerated. Idempotent."""
        import hashlib
        from .claims import RANDOM_DENIAL_REASONS

        first: dict[tuple, str] = {}
        for r in store.values():
            key = (r["member_id"], r["procedure_code"], r["service_date"])
            if key not in first or r["claim_id"] < first[key]:
                first[key] = r["claim_id"]
        n = 0
        for r in store.values():
            key = (r["member_id"], r["procedure_code"], r["service_date"])
            if (r["status"] == "denied" and r["denial_reason"] == "duplicate claim"
                    and first[key] == r["claim_id"]):
                h = hashlib.sha256((r["claim_id"] + "r").encode()).digest()[0]
                r["denial_reason"] = RANDOM_DENIAL_REASONS[h % len(RANDOM_DENIAL_REASONS)]
                # keep earlier repair provenance: add this repair's date instead of overwriting
                prev = r.get("data_origin") or ""
                r["data_origin"] = (prev if "2026-11-22" in prev else
                                    f"{prev}+2026-11-22" if prev.startswith("regenerated") else "regenerated-2026-11-22")
                n += 1
        return n

    @staticmethod
    def _add_origin_tag(row: dict, tag: str) -> None:
        """Add a repair date tag to data_origin, keeping earlier provenance:
        generated -> regenerated-TAG, regenerated-A -> regenerated-A+TAG.
        A tag already present is not added twice."""
        prev = row.get("data_origin") or ""
        if prev.startswith("regenerated"):
            if tag not in prev.split("-", 1)[1].split("+"):
                row["data_origin"] = f"{prev}+{tag}"
        else:
            row["data_origin"] = f"regenerated-{tag}"

    @staticmethod
    def _redistribute_service_dates(store: dict, spread_days: int | None = None) -> int:
        """Older daily batches stamped every claim with the batch day, so the
        store was concentrated in the latest month. A batch is "legacy" when
        every one of its rows (2+) carries the single service date the claim-id
        day prefix names. Each such claim moves 0..spread_days-1 days earlier by
        a hash of (member, procedure, date), so claims sharing those three
        (repeats included) keep sharing a date and duplicate-denial support is
        unchanged. Only service_date moves (amounts, status, reasons, members stay); moved rows
        are tagged REDATE_TAG in data_origin. Idempotent: a redistributed batch
        no longer has one date. Returns rows moved."""
        import datetime as dt
        import hashlib
        from .claims import SERVICE_SPREAD_DAYS

        spread = spread_days or SERVICE_SPREAD_DAYS
        groups: dict[str, list[dict]] = {}
        for r in store.values():
            if "-B" in r["claim_id"]:
                groups.setdefault(r["claim_id"].rsplit("-", 1)[0], []).append(r)
        moved = 0
        for key, rows in groups.items():
            dates = {r["service_date"] for r in rows}
            if len(rows) < 2 or len(dates) != 1:
                continue
            day = dt.date.fromisoformat(next(iter(dates)))
            prefix = key.split("-B")[0]                    # CLM-61123
            if prefix != f"CLM-{int(day.strftime('%Y%m%d')) % 100000:05d}":
                continue
            for r in rows:
                h = hashlib.sha256(
                    f"{r['member_id']}|{r['procedure_code']}|{r['service_date']}|redate".encode()
                ).digest()
                offset = int.from_bytes(h[:4], "big") % spread
                if offset:
                    r["service_date"] = (day - dt.timedelta(days=offset)).isoformat()
                    Pipeline._add_origin_tag(r, REDATE_TAG)
                    moved += 1
        return moved

    def origin_counts(self) -> dict[str, int]:
        """Claims per data_origin; blank legacy values count as generated."""
        return dict(sorted(Counter(r.get("data_origin") or "generated"
                                   for r in self.load_store().values()).items()))

    def _out_of_pocket_checks(self, store: dict) -> list[tuple]:
        """The out-of-pocket screen and its stop-loss what-if against a separate
        Decimal rollup of the raw store: cost share and members above each limit
        per service year, then for the latest year members and dollars above
        each attachment as paid and with cost share above the limit added."""
        rollup: dict[int, dict[str, list[Decimal]]] = {}
        days, claim_days = [], []
        for row in store.values():
            try:
                day = parse_service_date(row["service_date"])
            except ValueError:
                continue
            year = day.year
            days.append(day)
            if row["status"] != "denied":
                claim_days.append(day)
            cell = rollup.setdefault(year, {}).setdefault(row["member_id"], [Decimal(0), Decimal(0), Decimal(0)])
            paid = Decimal(str(row["paid_amount"] or 0))
            cell[0] += paid
            if row["status"] != "denied":
                cell[1] += Decimal(str(row["allowed_amount"] or 0)) - paid
                cell[2] += 1                                  # non-denied claims
        if not rollup:
            return []
        checks = []
        screen = {y["year"]: y for y in self.out_of_pocket_screen()["years"]}
        for year, members in sorted(rollup.items()):
            shares = [c[1] for c in members.values() if c[2]]
            view = screen.get(year, {})
            checks.append((f"out-of-pocket {year}: members", view.get("members", 0), len(shares)))
            checks.append((f"out-of-pocket {year}: cost share $", view.get("cost_share", 0.0),
                           float(sum(shares, Decimal(0)))))
            for layer in view.get("layers", []):
                checks.append((f"out-of-pocket {year}: above ${layer['limit']:,.0f}", layer["members_above"],
                               sum(s > Decimal(str(layer["limit"])) for s in shares)))
        # By-plan and crossing-month views use the latest year with a non-denied claim.
        claim_year = reporting_date(claim_days).year if claim_days else None
        if claim_year is not None:
            shares = [c[1] for c in rollup[claim_year].values() if c[2]]
            plans = self.out_of_pocket_by_plan()
            months = self.out_of_pocket_crossing_months()["months"]
            above = sum(s > Decimal(str(plans["limit"])) for s in shares)
            watch = self.out_of_pocket_watch()
            low = Decimal(str(watch["limit"])) * Decimal(str(watch["watch_share"]))
            checks.append(("out-of-pocket watch: members", len(watch["members"]),
                           sum(low <= s <= Decimal(str(watch["limit"])) for s in shares)))
            checks += [("out-of-pocket by plan: members", sum(p["members"] for p in plans["plans"]), len(shares)),
                       ("out-of-pocket by plan: above", sum(p["above"] for p in plans["plans"]), above),
                       ("out-of-pocket crossing months: above by latest date",
                        months[-1]["above_by_month_end"] if months else 0, above)]
        latest = list(rollup[reporting_date(days).year].values())
        for r in self.out_of_pocket_stop_loss_shift()["rows"]:
            limit, a = Decimal(str(r["limit"])), Decimal(str(r["attachment"]))
            for when, totals in (("before", [c[0] for c in latest]),
                                 ("after", [c[0] + max(c[1] - limit, Decimal(0)) for c in latest])):
                label = f"out-of-pocket ${r['limit']:,.0f} / ${r['attachment']:,.0f} {when}"
                checks.append((f"{label}: members above", r[f"members_{when}"], sum(t > a for t in totals)))
                checks.append((f"{label}: $ above", r[f"excess_{when}"],
                               float(sum((t - a for t in totals if t > a), Decimal(0)))))
        return checks

    def _stop_loss_checks(self, store: dict) -> list[tuple]:
        """The stop-loss views against one rollup of the raw store: members above
        each attachment in the reporting service year, as counted by the watch
        list, the plan split, the lookback and the procedure breakdown, plus
        members with a claim and dollars above the attachment."""
        dated = []
        for row in store.values():
            try:
                dated.append((parse_service_date(row["service_date"]), row))
            except ValueError:
                continue
        if not dated:
            return []
        year = reporting_date(d for d, _ in dated).year
        paid: dict[str, list] = {}
        for day, row in dated:
            if day.year == year:
                paid.setdefault(row["member_id"], []).append(float(row["paid_amount"] or 0))
        totals = [round(math.fsum(v), 2) for v in paid.values()]
        checks = []
        for a in (25000.0, 50000.0):
            label = f"stop-loss ${a:,.0f}"
            above = sum(t > a for t in totals)
            plans = self.stop_loss_by_plan(a)["plans"]
            checks += [
                (f"{label}: watch list above", self.stop_loss_watch(a)["above"], above),
                (f"{label}: plan split members", sum(p["members"] for p in plans), len(totals)),
                (f"{label}: plan split above", sum(p["above"] for p in plans), above),
                (f"{label}: plan split $ above", round(math.fsum(p["paid_above"] for p in plans), 2),
                 round(math.fsum(t - a for t in totals if t > a), 2)),
                (f"{label}: duplicate what-if above", self.stop_loss_duplicate_exposure(a)["above"], above),
                (f"{label}: procedure breakdown above", self.stop_loss_drivers(a)["members_above"], above),
            ]
            groups = self.stop_loss_lookback(a)["groups"]
            if groups:          # no cutoff early in a year
                checks += [(f"{label}: lookback members", sum(g["members"] for g in groups), len(totals)),
                           (f"{label}: lookback above by latest", sum(g["above_by_latest"] for g in groups), above)]
        return checks

    def reconcile(self) -> list[dict]:
        """Cross-check that each aggregate view accounts for the whole store:
        claim counts (monthly, plan mix, plan performance, age bands, per-member
        plans), billed/allowed/paid dollars in the monthly view, paid dollars
        in the age-band and dollar waterfall views, status counts and paid dollars, and denial counts
        against the raw store, including the denial follow-up denominators, the
        stop-loss views and the out-of-pocket screen and what-if.
        Returns one row per check with the two compared values and ok.
        Money compares to the cent. Views that drop rows silently (a blank
        plan, an unknown month) show up here as a mismatch."""
        store = self.load_store()
        n = len(store)
        dollars = {field: round(math.fsum(float(r[f"{field}_amount"] or 0)
                                          for r in store.values()), 2)
                   for field in ("billed", "allowed", "paid")}
        monthly = self.monthly_financials()
        bands = self.age_band_costs()
        waterfall = self.dollar_waterfall()
        parts = ("denied_billed", "network_discount", "member_share", "plan_paid")
        store_statuses = Counter(r["status"] or "unknown" for r in store.values())
        raw_paid_by_status = {}
        for row in store.values():
            raw_paid_by_status.setdefault(row["status"] or "unknown", []).append(float(row["paid_amount"] or 0))
        view_statuses = Counter()
        view_paid_by_status = {}
        for row in self.status_breakdown():
            view_statuses[row["status"]] += row["claims"]
            view_paid_by_status.setdefault(row["status"], []).append(row["paid"])
        denied = store_statuses["denied"]
        followup = self.denial_followups()
        valid_dates = []
        matchable_denials = []
        raw_paid_dates: dict[tuple, set[dt.date]] = {}
        for row in store.values():
            try:
                date = parse_service_date(row["service_date"])
            except ValueError:
                continue
            valid_dates.append(date)
            key = tuple((row[field] or "").strip() for field in ("member_id", "procedure_code"))
            if all(key):
                if row["status"] == "denied":
                    matchable_denials.append((key, date, row.get("plan_type") or "Unknown"))
                elif row["status"] == "paid":
                    raw_paid_dates.setdefault(key, set()).add(date)
        horizon = dt.timedelta(days=30)
        cutoff = max(valid_dates) - horizon if valid_dates else None
        eligible_rows = [(key, day, plan) for key, day, plan in matchable_denials if cutoff is not None and day <= cutoff]
        raw_matches = sum(any(day < paid <= day + horizon for paid in raw_paid_dates.get(key, ()))
                          for key, day, _plan in eligible_rows)
        statuses = sorted(VALID_STATUSES | store_statuses.keys() | view_statuses.keys())
        checks = [
            ("claims: monthly view", sum(m["claims"] for m in monthly), n),
            ("claims: plan mix", sum(c for _p, c in self.plan_mix()), n),
            ("claims: plan performance", sum(p["claims"] for p in self.plan_performance()), n),
            ("claims: age bands", sum(b["claims"] for b in bands), n),
            ("claims: cost per member", sum(p["claims"] for p in self.plan_per_member()), n),
            *((f"{field} $: monthly view", round(math.fsum(m[field] for m in monthly), 2), total)
              for field, total in dollars.items()),
            ("paid $: age bands", round(math.fsum(b["total_paid"] for b in bands), 2), dollars["paid"]),
            ("billed $: waterfall components", round(math.fsum(waterfall[k] for k in parts), 2), dollars["billed"]),
            ("paid $: waterfall", waterfall["plan_paid"], dollars["paid"]),
            ("denied claims: monthly view", sum(m["denied"] for m in monthly), denied),
            ("denied claims: reasons", sum(c for _r, c in self.denial_reasons()), denied),
            ("denial follow-up: matchable denials", followup["denied_claims"], len(matchable_denials)),
            ("denial follow-up: 30-day eligible denials", followup["fixed_window"]["eligible_denials"], len(eligible_rows)),
            ("denial follow-up: matches within 30 days",
             followup["fixed_window"]["with_later_paid_within_window"], raw_matches),
            *((f"claims by status: {status}", view_statuses[status], store_statuses[status])
              for status in statuses),
            *((f"paid $ by status: {status}", round(math.fsum(view_paid_by_status.get(status, ())), 2),
               round(math.fsum(raw_paid_by_status.get(status, ())), 2)) for status in statuses),
        ]
        plan_rows = {row["plan"]: row for row in followup["fixed_window_by_plan"]}
        for plan in sorted({plan for _k, _d, plan in matchable_denials} | plan_rows.keys()):
            mine = [(key, day) for key, day, p in eligible_rows if p == plan]
            view = plan_rows.get(plan, {})
            checks.append((f"denial follow-up: {plan} eligible denials", view.get("eligible_denials", 0), len(mine)))
            checks.append((f"denial follow-up: {plan} matches within 30 days",
                           view.get("with_later_paid_within_window", 0),
                           sum(any(day < paid <= day + horizon for paid in raw_paid_dates.get(key, ()))
                               for key, day in mine)))
        paid_keys = {(r["member_id"], r["procedure_code"], r["service_date"])
                     for r in store.values() if float(r["paid_amount"] or 0) > 0}
        checks.append(("duplicate denials with nothing paid on the service key",
                       self.duplicate_leakage()["duplicate_denials_nothing_paid"],
                       sum(r["status"] == "denied" and r["denial_reason"] == "duplicate claim"
                           and (r["member_id"], r["procedure_code"], r["service_date"]) not in paid_keys
                           for r in store.values())))
        checks += self._stop_loss_checks(store)
        checks += self._out_of_pocket_checks(store)
        out = []
        for name, a, b, *tol in checks:
            out.append({"check": name, "view": a, "store": b, "ok": abs(a - b) <= (tol[0] if tol else 0.001)})
        return out

    SIZE_BANDS = [("under $100", 0, 100), ("$100-$999", 100, 1000), ("$1,000-$9,999", 1000, 10000),
                  ("$10,000+", 10000, float("inf"))]

    def claim_size_bands(self) -> list[dict]:
        """Claims, paid dollars and denial rate by billed-amount band, smallest
        band first, with each band's share of claims and of paid dollars. Shows
        how a few large claims dominate spend while most claims are small.
        Band edges are illustrative. Every claim lands in exactly one band."""
        agg = [{"claims": 0, "paid": 0.0, "denied": 0} for _ in self.SIZE_BANDS]
        for r in self.load_store().values():
            billed = float(r["billed_amount"] or 0)
            for i, (_n, lo, hi) in enumerate(self.SIZE_BANDS):
                if lo <= billed < hi:
                    agg[i]["claims"] += 1
                    agg[i]["paid"] += float(r["paid_amount"] or 0)
                    agg[i]["denied"] += r["status"] == "denied"
                    break
        tc = sum(a["claims"] for a in agg)
        tp = sum(a["paid"] for a in agg)
        return [{"band": name, "claims": a["claims"],
                 "claim_share": round(a["claims"] / tc, 4) if tc else 0.0,
                 "paid": round(a["paid"], 2),
                 "paid_share": round(a["paid"] / tp, 4) if tp else 0.0,
                 "denial_rate": round(a["denied"] / a["claims"], 4) if a["claims"] else 0.0}
                for (name, _lo, _hi), a in zip(self.SIZE_BANDS, agg)]

    def member_claim_distribution(self) -> list[dict]:
        """Members grouped by how many claims they have (1, 2, 3, 4+): members,
        share of members, and share of paid dollars. Shows whether spend sits
        with frequent users. Synthetic, illustrative; no enrollment data, so
        members with zero claims are not visible."""
        per: dict[str, list] = {}
        for r in self.load_store().values():
            m = per.setdefault(r["member_id"], [0, 0.0])
            m[0] += 1
            m[1] += float(r["paid_amount"] or 0)
        labels = [("1 claim", 1, 1), ("2 claims", 2, 2), ("3 claims", 3, 3), ("4+ claims", 4, 10**9)]
        agg = [[0, 0.0] for _ in labels]
        for n, paid in per.values():
            for i, (_l, lo, hi) in enumerate(labels):
                if lo <= n <= hi:
                    agg[i][0] += 1
                    agg[i][1] += paid
                    break
        tm = sum(a[0] for a in agg)
        tp = sum(a[1] for a in agg)
        return [{"bucket": l, "members": a[0], "member_share": round(a[0] / tm, 4) if tm else 0.0,
                 "paid": round(a[1], 2), "paid_share": round(a[1] / tp, 4) if tp else 0.0}
                for (l, _lo, _hi), a in zip(labels, agg)]

    def profile(self) -> list[dict]:
        """Column profile of the store: rows, blank count, distinct values and,
        for numeric columns, min and max. A first look at a data extract before
        any analysis. Numeric means every non-blank value parses as a number."""
        rows = list(self.load_store().values())
        if not rows:
            return []
        out = []
        for col in rows[0].keys():
            vals = [r.get(col) for r in rows]
            filled = [v for v in vals if v not in (None, "")]
            entry = {"column": col, "rows": len(vals), "blank": len(vals) - len(filled),
                     "distinct": len(set(filled))}
            try:
                nums = [float(v) for v in filled]
            except (TypeError, ValueError):
                nums = []
            if nums:
                entry["min"], entry["max"] = min(nums), max(nums)
            out.append(entry)
        return out

    def status_breakdown(self) -> list[dict]:
        """Claims, billed and paid dollars per claim status (paid, denied,
        adjusted first in that order, then any others by name). The base view
        the other sections slice; shares are of all claims in the store."""
        agg: dict[str, dict] = {}
        for r in self.load_store().values():
            a = agg.setdefault(r["status"] or "unknown", {"claims": 0, "billed": 0.0, "paid": 0.0})
            a["claims"] += 1
            a["billed"] += float(r["billed_amount"] or 0)
            a["paid"] += float(r["paid_amount"] or 0)
        total = sum(a["claims"] for a in agg.values())
        order = {"paid": 0, "adjusted": 1, "denied": 2}
        return [{"status": k, "claims": a["claims"],
                 "share": round(a["claims"] / total, 4) if total else 0.0,
                 "billed": round(a["billed"], 2), "paid": round(a["paid"], 2)}
                for k, a in sorted(agg.items(), key=lambda kv: (order.get(kv[0], 9), kv[0]))]

    def status_payment_ratios(self) -> list[dict]:
        """Per status: claims with a positive allowed amount, mean paid/allowed
        and mean allowed/billed (claim-level ratios averaged, not dollar
        weighted). Denied claims pay zero; most still carry a nominal
        generator-assigned allowed amount, so their allowed/billed is not a payer decision. In this generator "adjusted" is only a status
        label with no separate adjustment logic, so it should look like "paid"."""
        agg: dict[str, list] = {}
        for r in self.load_store().values():
            a = agg.setdefault(r["status"] or "unknown", [0, 0, 0.0, 0.0])
            a[0] += 1
            allowed, billed, paid = (float(r[k] or 0) for k in ("allowed_amount", "billed_amount", "paid_amount"))
            if allowed > 0 and billed > 0:
                a[1] += 1
                a[2] += paid / allowed
                a[3] += allowed / billed
        order = {"paid": 0, "adjusted": 1, "denied": 2}
        return [{"status": k, "claims": a[0], "priced": a[1],
                 "paid_to_allowed": round(a[2] / a[1], 4) if a[1] else 0.0,
                 "allowed_to_billed": round(a[3] / a[1], 4) if a[1] else 0.0}
                for k, a in sorted(agg.items(), key=lambda kv: (order.get(kv[0], 9), kv[0]))]

    def diagnosis_summary(self, top: int = 6) -> list[dict]:
        """Top diagnosis codes by total paid, with description, claim count,
        average billed and denial rate. Codes and descriptions are an
        illustrative teaching list, not authoritative coding. Synthetic data."""
        from .claims import DIAGNOSES

        desc = {code: d for code, d in DIAGNOSES}
        agg: dict[str, dict] = {}
        for row in self.load_store().values():
            a = agg.setdefault(row["diagnosis_code"] or "Unknown",
                               {"claims": 0, "denied": 0, "billed": 0.0, "paid": 0.0})
            a["claims"] += 1
            a["denied"] += row["status"] == "denied"
            a["billed"] += float(row["billed_amount"] or 0)
            a["paid"] += float(row["paid_amount"] or 0)
        out = [{"code": code, "description": desc.get(code, ""), "claims": a["claims"],
                "avg_billed": round(a["billed"] / a["claims"], 2), "paid": round(a["paid"], 2),
                "denial_rate": round(a["denied"] / a["claims"], 4)} for code, a in agg.items()]
        return sorted(out, key=lambda r: (-r["paid"], r["code"]))[:top]

    def diagnosis_denial_intervals(self, min_claims: int = 30, z: float = 1.96) -> list[dict]:
        """Denial rate per diagnosis code with a Wilson score interval, for
        codes with at least `min_claims` claims. A code `differs_from_overall`
        only when its interval excludes the overall rate. Because many codes are
        tested at once, about 5% would show up by chance, so read a flag as a
        prompt to look, not a finding. Synthetic data: denials are drawn at one
        rate, so a flag here is expected noise."""
        import math

        agg: dict[str, list] = {}
        for r in self.load_store().values():
            c = agg.setdefault(r["diagnosis_code"] or "Unknown", [0, 0])
            c[0] += 1
            c[1] += r["status"] == "denied"
        total_n = sum(n for n, _ in agg.values())
        overall = sum(d for _, d in agg.values()) / total_n if total_n else 0.0
        out = []
        for code, (n, d) in agg.items():
            if n < min_claims:
                continue
            p = d / n
            denom = 1 + z * z / n
            centre = (p + z * z / (2 * n)) / denom
            half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / denom
            lo, hi = max(0.0, centre - half), min(1.0, centre + half)
            out.append({"code": code, "claims": n, "denial_rate": round(p, 4), "low": round(lo, 4),
                        "high": round(hi, 4), "differs_from_overall": not (lo <= overall <= hi)})
        return sorted(out, key=lambda r: (-r["claims"], r["code"]))

    def utilization_distribution(self) -> dict:
        """Claims per member: members with a claim, mean, median, max and how
        many members sit at 1, 2, 3-4 and 5+ claims, plus the share of all
        claims held by the busiest 10% of members. Counts members who have at
        least one claim only (no enrollment table), so zero-claim members are
        invisible. Synthetic data: reflects how the generator assigns members."""
        import statistics as _st
        counts: dict = {}
        for r in self.load_store().values():
            counts[r["member_id"]] = counts.get(r["member_id"], 0) + 1
        if not counts:
            return {"members": 0, "claims": 0, "mean": None, "median": None, "max": None, "buckets": {}, "top_decile_claim_share": None}
        vals = sorted(counts.values(), reverse=True)
        buckets = {"1": 0, "2": 0, "3-4": 0, "5+": 0}
        for v in vals:
            buckets["1" if v == 1 else "2" if v == 2 else "3-4" if v <= 4 else "5+"] += 1
        k = max(1, len(vals) // 10)
        total = sum(vals)
        return {"members": len(vals), "claims": total, "mean": round(total / len(vals), 3),
                "median": _st.median(vals), "max": vals[0], "buckets": buckets,
                "top_decile_claim_share": round(sum(vals[:k]) / total, 4)}

    def diagnosis_procedure_pairs(self, min_claims: int = 10, top: int = 6) -> list[dict]:
        """Most frequent diagnosis/procedure pairs with at least min_claims
        claims: claim count, denial rate and total paid. Pairs come from
        independent synthetic draws, so this shows generator mix, not clinical
        practice. Illustrative codes, synthetic data."""
        agg: dict[tuple[str, str], dict] = {}
        for r in self.load_store().values():
            key = (r["diagnosis_code"] or "Unknown", r["procedure_code"] or "Unknown")
            a = agg.setdefault(key, {"claims": 0, "denied": 0, "paid": 0.0})
            a["claims"] += 1
            a["denied"] += r["status"] == "denied"
            a["paid"] += float(r["paid_amount"] or 0)
        out = [{"diagnosis": d, "procedure": p, "claims": a["claims"],
                "denial_rate": round(a["denied"] / a["claims"], 4),
                "paid": round(a["paid"], 2)}
               for (d, p), a in agg.items() if a["claims"] >= min_claims]
        return sorted(out, key=lambda r: (-r["claims"], r["diagnosis"], r["procedure"]))[:top]

    def month_distribution(self) -> list[dict]:
        """Claims and share of the store per service month, oldest first, plus
        whether the month is the largest. Shows how generator-shaped the
        monthly views are (see docs/service-date-redistribution.md); the
        service month concentration gate caps the largest share at 50%. Invalid
        dates get a separate row and still count in the share denominator."""
        counts = Counter()
        days: dict[str, set[dt.date]] = {}
        invalid = 0
        for row in self.load_store().values():
            try:
                day = parse_service_date(row["service_date"])
            except ValueError:
                invalid += 1
                continue
            month = day.isoformat()[:7]
            counts[month] += 1
            days.setdefault(month, set()).add(day)
        total = sum(counts.values()) + invalid
        biggest = max(counts.values(), default=0)
        distribution = [{"month": m, "claims": n, "share": round(n / total, 4), "largest": n == biggest,
                         "dates_with_claims": len(days[m]),
                         "calendar_days": calendar.monthrange(int(m[:4]), int(m[5:]))[1]}
                        for m, n in sorted(counts.items())]
        if invalid:
            distribution.append({"month": INVALID_SERVICE_MONTH, "claims": invalid,
                                 "share": round(invalid / total, 4), "largest": False,
                                 "dates_with_claims": 0, "calendar_days": None})
        return distribution

    def store_summary(self) -> dict:
        """One-line facts about the whole store: claims, distinct members,
        months with valid service dates, billed/paid totals, denial rate and
        the data_origin split. Invalid dates do not change store-wide totals."""
        store = self.load_store()
        n = len(store)
        denied = sum(1 for r in store.values() if r["status"] == "denied")
        valid_months = set()
        invalid_dates = 0
        for r in store.values():
            try:
                valid_months.add(parse_service_date(r["service_date"]).isoformat()[:7])
            except ValueError:
                invalid_dates += 1
        months = sorted(valid_months)
        return {"claims": n,
                "members": len({r["member_id"] for r in store.values()}),
                "months": len(months),
                "claims_with_invalid_service_date": invalid_dates,
                "first_month": months[0] if months else None,
                "last_month": months[-1] if months else None,
                "billed": round(sum(float(r["billed_amount"] or 0) for r in store.values()), 2),
                "paid": round(sum(float(r["paid_amount"] or 0) for r in store.values()), 2),
                "denial_rate": round(denied / n, 4) if n else 0.0,
                "origins": self.origin_counts()}

    def monthly_financials(self) -> list[dict]:
        """Financials by service month, with invalid dates in their own bucket.

        Keep the bucket in this view so dollars and claim counts reconcile.
        Time-series consumers should omit it.
        """
        store = self.load_store()
        months: dict[str, dict] = {}
        for row in store.values():
            try:
                month = parse_service_date(row["service_date"]).isoformat()[:7]
            except ValueError:
                month = INVALID_SERVICE_MONTH
            m = months.setdefault(month, {"month": month, "claims": 0,
                                          "billed": 0.0, "allowed": 0.0,
                                          "paid": 0.0, "denied": 0})
            m["claims"] += 1
            m["billed"] += float(row["billed_amount"] or 0)
            m["allowed"] += float(row["allowed_amount"] or 0)
            m["paid"] += float(row["paid_amount"] or 0)
            if row["status"] == "denied":
                m["denied"] += 1
        out = []
        for month in sorted(months, key=lambda m: (m == INVALID_SERVICE_MONTH, m)):
            m = months[month]
            out.append({
                "month": month,
                "claims": m["claims"],
                "billed": round(m["billed"], 2),
                "allowed": round(m["allowed"], 2),
                "paid": round(m["paid"], 2),
                "denied": m["denied"],
                "denial_rate": round(m["denied"] / m["claims"], 4) if m["claims"] else 0.0,
            })
        return out

    def denial_reasons(self) -> list[tuple[str, int]]:
        store = self.load_store()
        counts = Counter(row["denial_reason"] for row in store.values()
                         if row["status"] == "denied" and row["denial_reason"])
        return counts.most_common()

    def denial_reasons_by_month(self, min_denials: int = 10) -> list[dict]:
        """Per service month: denied claims and the leading denial reason with
        its share of that month's denials. Months with fewer than min_denials
        denials are omitted (shares on tiny counts mislead). Ties break by
        reason name. Invalid service dates are excluded. Synthetic, illustrative."""
        months: dict[str, Counter] = {}
        for r in self.load_store().values():
            if r["status"] == "denied" and r["denial_reason"]:
                try:
                    month = parse_service_date(r["service_date"]).isoformat()[:7]
                except ValueError:
                    continue
                months.setdefault(month, Counter())[r["denial_reason"]] += 1
        out = []
        for month in sorted(months):
            c = months[month]
            total = sum(c.values())
            if total < min_denials:
                continue
            reason, n = sorted(c.items(), key=lambda kv: (-kv[1], kv[0]))[0]
            out.append({"month": month, "denials": total, "top_reason": reason,
                        "top_share": round(n / total, 4)})
        return out

    def plan_mix(self) -> list[tuple[str, int]]:
        store = self.load_store()
        counts = Counter(row["plan_type"] for row in store.values() if row["plan_type"])
        return counts.most_common()

    def plan_performance(self) -> list[dict]:
        """Per plan type: claims, denial rate, paid-to-billed ratio.

        Illustrative synthetic metrics - the kind of plan-level view a
        claims analyst starts from. Sorted by claim count, descending.
        """
        store = self.load_store()
        plans: dict[str, dict] = {}
        for row in store.values():
            plan = row["plan_type"] or "Unknown"
            p = plans.setdefault(plan, {"plan": plan, "claims": 0, "denied": 0,
                                        "billed": 0.0, "paid": 0.0})
            p["claims"] += 1
            p["denied"] += row["status"] == "denied"
            p["billed"] += float(row["billed_amount"] or 0)
            p["paid"] += float(row["paid_amount"] or 0)
        out = [{"plan": p["plan"], "claims": p["claims"],
                "denial_rate": round(p["denied"] / p["claims"], 4),
                "paid_to_billed": round(p["paid"] / p["billed"], 4) if p["billed"] else 0.0}
               for p in plans.values()]
        return sorted(out, key=lambda r: (-r["claims"], r["plan"]))

    def denial_reason_shift(self, z: float = 1.96) -> dict:
        """Change in each denial reason's share of all claims between the two
        latest ended service months, with a Newcombe interval (built from
        Wilson intervals) for the difference. The month of the latest stored
        service date is treated as not ended. Returns {"rows": []} when there
        are no two consecutive ended months. One interval per reason with no
        multiple-comparison adjustment, and claims counted as independent
        although members hold many, so some intervals will exclude zero by
        chance. Synthetic data; it describes the store, not a cause."""
        months: dict[tuple[int, int], dict] = {}
        for r in self.load_store().values():
            try:
                day = parse_service_date(r["service_date"])
            except ValueError:
                continue
            m = months.setdefault((day.year, day.month), {"claims": 0, "reasons": Counter()})
            m["claims"] += 1
            if r["status"] == "denied":
                m["reasons"][r["denial_reason"] or "no reason recorded"] += 1
        ended = sorted(months)[:-1]
        if len(ended) < 2:
            return {"rows": []}
        prev_key, cur_key = ended[-2], ended[-1]
        if cur_key[0] * 12 + cur_key[1] - (prev_key[0] * 12 + prev_key[1]) != 1:
            return {"rows": []}
        prev, cur = months[prev_key], months[cur_key]

        def wilson(k, n):
            p = k / n
            denom = 1 + z * z / n
            centre = (p + z * z / (2 * n)) / denom
            half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / denom
            return p, max(0.0, centre - half), min(1.0, centre + half)

        rows = []
        for reason in set(prev["reasons"]) | set(cur["reasons"]):
            p1, l1, u1 = wilson(cur["reasons"][reason], cur["claims"])
            p0, l0, u0 = wilson(prev["reasons"][reason], prev["claims"])
            diff = p1 - p0
            low = diff - math.sqrt((p1 - l1) ** 2 + (u0 - p0) ** 2)
            high = diff + math.sqrt((u1 - p1) ** 2 + (p0 - l0) ** 2)
            rows.append({"reason": reason, "previous": prev["reasons"][reason], "current": cur["reasons"][reason],
                         "previous_share": p0, "current_share": p1, "change": diff, "low": low, "high": high,
                         "excludes_zero": low > 0 or high < 0})
        rows.sort(key=lambda r: (-abs(r["change"]), r["reason"]))
        return {"previous_month": "%04d-%02d" % prev_key, "current_month": "%04d-%02d" % cur_key,
                "previous_claims": prev["claims"], "current_claims": cur["claims"], "rows": rows}

    def paid_change_bridge(self) -> dict:
        """Split the change in paid dollars between the two latest ended service
        months into three parts that add up exactly: claim volume, procedure
        mix, and paid per claim within procedure (which includes denial-rate
        changes, since a denied claim pays nothing). The month of the latest
        stored service date is treated as not ended. Returns {} when there are
        no two consecutive ended months. Synthetic data: monthly volume here
        follows how batches were generated, not real utilization."""
        months: dict[tuple[int, int], dict] = {}
        for r in self.load_store().values():
            try:
                day = parse_service_date(r["service_date"])
            except ValueError:
                continue
            cell = months.setdefault((day.year, day.month), {}).setdefault(r["procedure_code"], [0, 0.0])
            cell[0] += 1
            cell[1] += float(r["paid_amount"] or 0)
        ended = sorted(months)[:-1]
        if len(ended) < 2:
            return {}
        prev_key, cur_key = ended[-2], ended[-1]
        if cur_key[0] * 12 + cur_key[1] - (prev_key[0] * 12 + prev_key[1]) != 1:
            return {}
        prev, cur = months[prev_key], months[cur_key]
        n0, n1 = sum(n for n, _ in prev.values()), sum(n for n, _ in cur.values())
        paid0, paid1 = sum(p for _, p in prev.values()), sum(p for _, p in cur.values())
        a0 = paid0 / n0
        mix = rate = 0.0
        for code in set(prev) | set(cur):
            c0, p0 = prev.get(code, (0, 0.0))
            c1, p1 = cur.get(code, (0, 0.0))
            # A procedure new this month has no earlier average; using its own
            # puts all of its effect in mix and none in paid per claim.
            base = p0 / c0 if c0 else p1 / c1
            mix += n1 * (c1 / n1 - c0 / n0) * base
            if c1:
                rate += c1 * (p1 / c1 - base)
        return {"previous_month": "%04d-%02d" % prev_key, "current_month": "%04d-%02d" % cur_key,
                "previous_claims": n0, "current_claims": n1,
                "previous_paid": round(paid0, 2), "current_paid": round(paid1, 2),
                "change": round(paid1 - paid0, 2), "volume_effect": round((n1 - n0) * a0, 2),
                "mix_effect": round(mix, 2), "paid_per_claim_effect": round(rate, 2)}

    def stop_loss_drivers(self, attachment: float = 50000.0) -> dict:
        """Paid dollars by procedure for members above an attachment point in
        the reporting service year, next to the same split for all other
        members. Membership in the top group is defined by paid dollars, so
        costly procedures are expected to dominate it; this shows what the
        dollars are, not why a member got there. Returns {"procedures": []}
        when nobody is above. Synthetic data."""
        watch = self.stop_loss_watch(attachment, 1.0)
        above = {m["member_id"] for m in watch["members"] if m["status"] == "above"}
        if not above:
            return {"attachment": attachment, "year": watch["year"], "members_above": 0, "procedures": []}
        paid: dict[str, list] = {}
        for row in self.load_store().values():
            try:
                day = parse_service_date(row["service_date"])
            except ValueError:
                continue
            if day.year != watch["year"]:
                continue
            cell = paid.setdefault(row["procedure_code"], [0.0, 0.0, set()])
            top = row["member_id"] in above
            amount = float(row["paid_amount"] or 0)
            cell[0 if top else 1] += amount
            if top and amount > 0:
                cell[2].add(row["member_id"])
        total_top = sum(c[0] for c in paid.values())
        total_rest = sum(c[1] for c in paid.values())
        procedures = [{"procedure": code, "paid_above_group": round(t, 2),
                       "share_above_group": t / total_top if total_top else 0.0,
                       "share_rest": r / total_rest if total_rest else 0.0,
                       "members_above_with_it": len(members)}
                      for code, (t, r, members) in paid.items()]
        procedures.sort(key=lambda p: (-p["paid_above_group"], p["procedure"]))
        return {"attachment": attachment, "year": watch["year"], "members_above": len(above),
                "paid_above_group": round(total_top, 2), "procedures": procedures}

    def member_cost_shares(self) -> dict:
        """Each member's cost share (allowed minus paid on non-denied claims) in
        the reporting service year that has any, on the same basis as the
        out-of-pocket screen. Returns {"year": None, ...} when there is none.
        Synthetic data."""
        years: dict[int, dict[str, int]] = {}
        latest: dict[int, dt.date] = {}
        for row in self.load_store().values():
            if row["status"] == "denied":
                continue
            try:
                day = parse_service_date(row["service_date"])
            except ValueError:
                continue
            members = years.setdefault(day.year, {})
            members[row["member_id"]] = (members.get(row["member_id"], 0)
                                         + round(float(row["allowed_amount"] or 0) * 100)
                                         - round(float(row["paid_amount"] or 0) * 100))
            latest[day.year] = max(latest.get(day.year, day), day)
        if not years:
            return {"year": None, "latest_service_date": None, "shares": []}
        year = reporting_date(latest.values()).year
        return {"year": year, "latest_service_date": latest[year].isoformat(),
                "shares": sorted(c / 100 for c in years[year].values())}

    def out_of_pocket_by_plan(self, limit: float = 6000.0, z: float = 1.96) -> dict:
        """Per plan type, in the reporting service year with a non-denied claim:
        members with one, members whose cost share is above a hypothetical
        `limit`, and that share with a 95% Wilson interval. Same members and
        cost share as the out-of-pocket screen; a member is filed under the plan
        on their latest non-denied claim. No enrollment data, and the generator
        applies no plan design, so this is not a comparison of benefit plans.
        Synthetic data."""
        if not math.isfinite(limit) or limit <= 0:
            raise ValueError("limit must be a finite positive number")
        dated = []
        for row in self.load_store().values():
            if row["status"] == "denied":
                continue
            try:
                dated.append((parse_service_date(row["service_date"]), row))
            except ValueError:
                continue
        if not dated:
            return {"limit": limit, "year": None, "plans": []}
        year = reporting_date(d for d, _ in dated).year
        members: dict[str, list] = {}
        for day, row in sorted(dated, key=lambda x: (x[0], x[1]["claim_id"])):
            if day.year == year:
                m = members.setdefault(row["member_id"], [row["plan_type"], 0])
                m[0] = row["plan_type"]
                m[1] += round(float(row["allowed_amount"] or 0) * 100) - round(float(row["paid_amount"] or 0) * 100)
        by_plan: dict[str, list[int]] = {}
        for plan, cents in members.values():
            by_plan.setdefault(plan, []).append(cents)
        plans = []
        for plan, shares in sorted(by_plan.items()):
            n = len(shares)
            above = sum(c > round(limit * 100) for c in shares)
            p = above / n
            centre = (p + z * z / (2 * n)) / (1 + z * z / n)
            half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
            plans.append({"plan": plan, "members": n, "above": above, "share": p,
                          "low": max(0.0, centre - half), "high": min(1.0, centre + half)})
        return {"limit": limit, "year": year, "plans": plans}

    def out_of_pocket_crossing_months(self, limit: float = 6000.0) -> dict:
        """When members of the reporting service year first went above a
        hypothetical `limit`, adding cost share in service-date order (claim id
        breaks ties). Returns members newly above per service month and the
        running total, which ends at the out-of-pocket screen's count. Order is
        by service date, not by when claims arrived, and months before the
        daily batches are sparse backfill, so early months are not comparable
        with later ones. The latest month may be partial. Synthetic data."""
        if not math.isfinite(limit) or limit <= 0:
            raise ValueError("limit must be a finite positive number")
        dated = []
        for row in self.load_store().values():
            if row["status"] == "denied":
                continue
            try:
                dated.append((parse_service_date(row["service_date"]), row))
            except ValueError:
                continue
        if not dated:
            return {"limit": limit, "year": None, "latest_service_date": None, "months": []}
        latest = reporting_date(d for d, _ in dated)
        running: dict[str, int] = {}
        crossed: set[str] = set()
        months: dict[str, int] = {}
        for day, row in sorted(dated, key=lambda x: (x[0], x[1]["claim_id"])):
            if day.year != latest.year:
                continue
            months.setdefault(f"{day:%Y-%m}", 0)
            member = row["member_id"]
            running[member] = (running.get(member, 0) + round(float(row["allowed_amount"] or 0) * 100)
                               - round(float(row["paid_amount"] or 0) * 100))
            if running[member] > round(limit * 100) and member not in crossed:
                crossed.add(member)
                months[f"{day:%Y-%m}"] += 1
        total, rows = 0, []
        for month, new in sorted(months.items()):
            total += new
            rows.append({"month": month, "newly_above": new, "above_by_month_end": total})
        return {"limit": limit, "year": latest.year, "latest_service_date": latest.isoformat(), "months": rows}

    def out_of_pocket_watch(self, limit: float = 6000.0, watch_share: float = 0.8) -> dict:
        """Members of the reporting service year whose cost share is at least
        `watch_share` of a hypothetical `limit` but not above it, closest first.
        Same cost share as the out-of-pocket screen (non-denied claims). Being
        close does not predict crossing. The generator applies no limit.
        Synthetic data."""
        if not math.isfinite(limit) or limit <= 0:
            raise ValueError("limit must be a finite positive number")
        if not math.isfinite(watch_share) or not 0 < watch_share <= 1:
            raise ValueError("watch share must be above 0 and at most 1")
        dated = []
        for row in self.load_store().values():
            if row["status"] == "denied":
                continue
            try:
                dated.append((parse_service_date(row["service_date"]), row))
            except ValueError:
                continue
        base = {"limit": limit, "watch_share": watch_share}
        if not dated:
            return {**base, "year": None, "latest_service_date": None, "members": []}
        latest = reporting_date(d for d, _ in dated)
        cents: dict[str, int] = {}
        for day, row in dated:
            if day.year == latest.year:
                cents[row["member_id"]] = (cents.get(row["member_id"], 0) + round(float(row["allowed_amount"] or 0) * 100)
                                           - round(float(row["paid_amount"] or 0) * 100))
        cap, floor = round(limit * 100), round(limit * watch_share * 100)
        members = [{"member_id": m, "cost_share": c / 100, "remaining_to_limit": (cap - c) / 100}
                   for m, c in cents.items() if floor <= c <= cap]
        members.sort(key=lambda r: (r["remaining_to_limit"], r["member_id"]))
        return {**base, "year": latest.year, "latest_service_date": latest.isoformat(), "members": members}

    def out_of_pocket_screen(self, limits: tuple[float, ...] = (3000.0, 6000.0, 9000.0)) -> dict:
        """Member cost share (allowed minus paid on non-denied claims) added up
        per member and service calendar year, compared with hypothetical annual
        out-of-pocket limits. Shows how many members would reach each limit and
        the cost share above it, which a plan with that limit would have had to
        absorb. The generator applies no benefit design, deductible or limit, so
        members above a limit are not adjudication errors. Denied claims are
        left out (the store does not say who owes them), as are rows without a
        usable service date. Years sorted ascending. Synthetic data."""
        if not limits or not all(math.isfinite(x) and x > 0 for x in limits):
            raise ValueError("limits must be finite positive numbers")
        years: dict[int, dict[str, int]] = {}
        undated = 0
        for row in self.load_store().values():
            if row["status"] == "denied":
                continue
            try:
                year = parse_service_date(row["service_date"]).year
            except ValueError:
                undated += 1
                continue
            share = round(float(row["allowed_amount"] or 0) * 100) - round(float(row["paid_amount"] or 0) * 100)
            members = years.setdefault(year, {})
            members[row["member_id"]] = members.get(row["member_id"], 0) + share
        out = []
        for year, members in sorted(years.items()):
            layers = []
            for limit in sorted(limits):
                over = [c - round(limit * 100) for c in members.values() if c > round(limit * 100)]
                layers.append({"limit": limit, "members_above": len(over), "cost_share_above": sum(over) / 100})
            out.append({"year": year, "members": len(members), "cost_share": sum(members.values()) / 100,
                        "largest_member_cost_share": max(members.values()) / 100, "layers": layers})
        return {"years": out, "claims_without_usable_date": undated}

    def out_of_pocket_stop_loss_shift(self, limits: tuple[float, ...] = (3000.0, 6000.0, 9000.0),
                                      attachments: tuple[float, ...] = (25000.0, 50000.0)) -> dict:
        """What-if for the reporting service year: if the plan had absorbed
        each member's cost share above a hypothetical out-of-pocket limit, that
        amount would add to the member's paid dollars. Shows how many members
        are above each stop-loss attachment, and the dollars above it, before
        and after. Real stop-loss contracts define which dollars count; this
        assumes all of them do. Synthetic data, not plan or contract terms."""
        if not limits or not attachments or not all(math.isfinite(x) and x > 0 for x in (*limits, *attachments)):
            raise ValueError("limits and attachments must be finite positive numbers")
        days: list[dt.date] = []
        members: dict[tuple[int, str], list[int]] = {}
        for row in self.load_store().values():
            try:
                day = parse_service_date(row["service_date"])
                year = day.year
            except ValueError:
                continue
            days.append(day)
            cell = members.setdefault((year, row["member_id"]), [0, 0])    # paid cents, cost share cents
            paid = round(float(row["paid_amount"] or 0) * 100)
            cell[0] += paid
            if row["status"] != "denied":
                cell[1] += round(float(row["allowed_amount"] or 0) * 100) - paid
        if not members:
            return {"year": None, "rows": []}
        year = reporting_date(days).year
        cells = [c for (y, _m), c in members.items() if y == year]
        rows = []
        for limit in sorted(limits):
            for attachment in sorted(attachments):
                a, cap = round(attachment * 100), round(limit * 100)
                before = [p - a for p, _s in cells if p > a]
                after = [p + max(s - cap, 0) - a for p, s in cells if p + max(s - cap, 0) > a]
                rows.append({"limit": limit, "attachment": attachment, "members_before": len(before),
                             "members_after": len(after), "excess_before": sum(before) / 100,
                             "excess_after": sum(after) / 100})
        return {"year": year, "rows": rows}

    def plan_denial_intervals(self, z: float = 1.96) -> list[dict]:
        """Denial rate per plan with a Wilson score interval (95% by default),
        so small plans are not over-read. Plans are 'distinguishable' from the
        overall rate only when their interval excludes it. Synthetic data: the
        generator draws denials at the same rate for every plan, so a plan
        whose interval excludes the overall rate would point to a data or
        generator problem. Overlap describes this store and is not evidence
        of fairness. Claims are counted as independent although members hold
        many, so the intervals are narrower than they should be."""
        import math

        agg: dict[str, list] = {}
        for r in self.load_store().values():
            c = agg.setdefault(r["plan_type"] or "Unknown", [0, 0])
            c[0] += 1
            c[1] += r["status"] == "denied"
        total_n = sum(n for n, _ in agg.values())
        overall = sum(d for _, d in agg.values()) / total_n if total_n else 0.0
        out = []
        for plan, (n, d) in agg.items():
            p = d / n
            denom = 1 + z * z / n
            centre = (p + z * z / (2 * n)) / denom
            half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / denom
            lo, hi = max(0.0, centre - half), min(1.0, centre + half)
            out.append({"plan": plan, "claims": n, "denial_rate": round(p, 4),
                        "low": round(lo, 4), "high": round(hi, 4),
                        "differs_from_overall": not (lo <= overall <= hi)})
        return sorted(out, key=lambda r: (-r["claims"], r["plan"]))

    def procedure_denial_intervals(self, z: float = 1.96, min_claims: int = 30) -> dict:
        """Denial rate per procedure code with a 95% Wilson interval. Codes with
        fewer than min_claims claims are counted but not listed, so thin codes
        are not over-read. A code is flagged only when its interval excludes
        the overall rate. With many codes some flags are expected by chance
        alone (about 1 in 20), and claims are treated as independent although
        members hold many, so intervals are narrower than they should be."""
        import math

        agg: dict[str, list] = {}
        for r in self.load_store().values():
            c = agg.setdefault(r["procedure_code"] or "Unknown", [0, 0])
            c[0] += 1
            c[1] += r["status"] == "denied"
        total_n = sum(n for n, _ in agg.values())
        overall = sum(d for _, d in agg.values()) / total_n if total_n else 0.0
        rows, thin = [], 0
        for code, (n, d) in agg.items():
            if n < min_claims:
                thin += 1
                continue
            p = d / n
            denom = 1 + z * z / n
            centre = (p + z * z / (2 * n)) / denom
            half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / denom
            lo, hi = max(0.0, centre - half), min(1.0, centre + half)
            rows.append({"procedure_code": code, "claims": n, "denial_rate": round(p, 4),
                         "low": round(lo, 4), "high": round(hi, 4),
                         "differs_from_overall": not (lo <= overall <= hi)})
        rows.sort(key=lambda r: (-r["claims"], r["procedure_code"]))
        return {"overall_denial_rate": round(overall, 4), "min_claims": min_claims,
                "codes_listed": len(rows), "codes_below_min": thin,
                "flagged": sum(r["differs_from_overall"] for r in rows), "procedures": rows}

    def age_band_denial_intervals(self, z: float = 1.96) -> list[dict]:
        """Denial rate per age band (AGE_BANDS order, unknown bands last) with
        a Wilson score interval (95% by default), so a thin band is not
        over-read. `differs_from_overall` is True when the band's interval
        excludes the all-claims rate. Claims are counted as independent, but
        one member can hold many claims, so the intervals are narrower than
        they should be and a flag is a prompt to look, not a finding. Age band
        is a synthetic label. Rows with a blank age band are listed as
        Unknown."""
        import math
        from .claims import AGE_BANDS

        agg: dict[str, list] = {}
        for r in self.load_store().values():
            c = agg.setdefault(r["age_band"] or "Unknown", [0, 0])
            c[0] += 1
            c[1] += r["status"] == "denied"
        total_n = sum(n for n, _ in agg.values())
        overall = sum(d for _, d in agg.values()) / total_n if total_n else 0.0
        order = {b: i for i, b in enumerate(AGE_BANDS)}
        out = []
        for band, (n, d) in sorted(agg.items(), key=lambda kv: (order.get(kv[0], 99), kv[0])):
            p = d / n
            denom = 1 + z * z / n
            centre = (p + z * z / (2 * n)) / denom
            half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / denom
            lo, hi = max(0.0, centre - half), min(1.0, centre + half)
            out.append({"age_band": band, "claims": n, "denied": d, "denial_rate": round(p, 4),
                        "low": round(lo, 4), "high": round(hi, 4), "differs_from_overall": not (lo <= overall <= hi)})
        return out

    def dollar_waterfall(self) -> dict:
        """Where every billed dollar goes. Denied claims count whole under
        denied_billed (their nominal allowed amount is ignored). On non-denied
        claims billed splits into network discount (billed - allowed), member
        share (allowed - paid) and plan paid. Reconcile the displayed totals at
        cent precision using decimal arithmetic. Synthetic data."""
        parts = ("denied_billed", "network_discount", "member_share", "plan_paid")
        t = dict.fromkeys(("billed", *parts), Decimal(0))
        for row in self.load_store().values():
            b = Decimal(str(row["billed_amount"] or 0))
            t["billed"] += b
            if row["status"] == "denied":
                t["denied_billed"] += b
                continue
            a = Decimal(str(row["allowed_amount"] or 0))
            p = Decimal(str(row["paid_amount"] or 0))
            t["network_discount"] += b - a
            t["member_share"] += a - p
            t["plan_paid"] += p
        rounded = {k: round(v, 2) for k, v in t.items()}
        discrepancy = rounded["billed"] - sum(rounded[k] for k in parts)
        out = {k: float(v) for k, v in rounded.items()}
        out["unreconciled"] = float(discrepancy) if discrepancy else 0.0
        out["shares"] = {k: float(round(t[k] / t["billed"], 4)) if t["billed"] else 0.0 for k in parts}
        return out

    def cost_sharing_by_age_band(self, min_claims: int = 20) -> list[dict]:
        """Member cost share (allowed minus paid, as a share of allowed) per age
        band on non-denied claims, plus each band's gap to the overall share in
        percentage points. Bands under `min_claims` are listed but flagged
        `low_volume`. Descriptive and synthetic: benefit design is not modeled,
        so a gap is a pattern in this data, not a finding about any real group."""
        bands: dict[str, dict] = {}
        for row in self.load_store().values():
            if row["status"] == "denied":
                continue
            b = bands.setdefault(row["age_band"] or "Unknown", {"claims": 0, "allowed": 0.0, "paid": 0.0})
            b["claims"] += 1
            b["allowed"] += float(row["allowed_amount"] or 0)
            b["paid"] += float(row["paid_amount"] or 0)
        tot_allowed = sum(b["allowed"] for b in bands.values())
        tot_paid = sum(b["paid"] for b in bands.values())
        overall = (tot_allowed - tot_paid) / tot_allowed if tot_allowed else 0.0
        out = []
        for name, b in bands.items():
            share = (b["allowed"] - b["paid"]) / b["allowed"] if b["allowed"] else 0.0
            out.append({"age_band": name, "claims": b["claims"],
                        "member_cost_share": round(share, 4),
                        "gap_pp": round((share - overall) * 100, 2),
                        "low_volume": b["claims"] < min_claims})
        return sorted(out, key=lambda r: (-r["member_cost_share"], r["age_band"]))

    def member_paid_concentration(self, top_share: float = 0.1, min_members: int = 10) -> dict:
        """How concentrated paid dollars are across members: the share of paid
        dollars held by the top `top_share` of members (at least one member),
        plus a Gini coefficient over per-member paid totals. Denied claims pay
        zero and are included in the member count. Returns {"members": n} only,
        with no shares, below `min_members` or when nothing was paid. Synthetic
        data: the pattern reflects the generator, not real populations."""
        totals: dict[str, float] = {}
        for row in self.load_store().values():
            totals[row["member_id"]] = totals.get(row["member_id"], 0.0) + float(row["paid_amount"] or 0)
        vals = sorted(totals.values(), reverse=True)
        n, grand = len(vals), sum(vals)
        if n < min_members or grand <= 0:
            return {"members": n}
        k = max(1, int(n * top_share))
        asc = vals[::-1]
        gini = sum((2 * (i + 1) - n - 1) * v for i, v in enumerate(asc)) / (n * grand)
        return {"members": n, "top_members": k, "top_share_of_paid": round(sum(vals[:k]) / grand, 4),
                "gini": round(gini, 4)}

    def claim_paid_concentration(self, fractions: tuple = (0.01, 0.05, 0.1), min_claims: int = 50) -> dict:
        """Claim-level concentration of paid dollars: among claims with a
        positive finite paid amount, the share of paid dollars held by the top
        1%, 5% and 10% of those claims (at least one claim each), plus the
        largest single claim's share. Tiers report the actual fraction used
        after rounding down to whole claims (minimum one), the smallest included
        payment, and how many claims tied at that amount but fell outside the tier.
        Equal amounts at the boundary make no difference to the paid-dollar share.
        memberconc measures concentration across
        members; this measures it across claims, which is the view a stop-loss
        or large-claim review looks at. Denied, zero-paid, blank and
        non-numeric paid amounts are skipped. Returns {"claims": n} only below
        `min_claims`. Synthetic data: the pattern reflects the generator."""
        if any(isinstance(f, bool) or not isinstance(f, (int, float)) or not 0 < f <= 1 for f in fractions):
            raise ValueError("top fractions must be numbers greater than zero and at most one")
        vals = []
        for r in self.load_store().values():
            try:
                v = float(r["paid_amount"])
            except (TypeError, ValueError):
                continue
            if r["status"] != "denied" and math.isfinite(v) and v > 0:
                vals.append(v)
        n, grand = len(vals), sum(vals)
        if not n or n < min_claims:
            return {"claims": n}
        vals.sort(reverse=True)
        tops = []
        for fraction in fractions:
            k = max(1, int(n * Decimal(str(fraction))))
            cutoff = vals[k - 1]
            tied_outside = 0
            for i in range(k, n):
                if vals[i] != cutoff:
                    break
                tied_outside += 1
            tops.append({"top_fraction": fraction, "claims": k, "actual_fraction": round(k / n, 6),
                         "minimum_paid_in_tier": cutoff, "cutoff_ties_excluded": tied_outside,
                         "share_of_paid": round(sum(vals[:k]) / grand, 4)})
        return {"claims": n, "paid_total": round(grand, 2), "tops": tops, "largest_claim_share": round(vals[0] / grand, 4)}

    def member_arrivals_by_month(self) -> dict:
        """Per service month: active members (at least one claim that month),
        how many of them have their first claim in the store that month (new)
        and how many appeared in an earlier month (returning). Split returning
        members between those with a claim in the preceding calendar month
        and those seen again after at least one calendar month with no claim.
        The first month
        in the store is all new by construction, so it is listed but flagged
        `first_month`. Rows with an unparseable service date or blank member
        are skipped (counted in skipped_rows). 'New' means first seen in this
        store, not newly enrolled: the store is a sample with a fixed window,
        so it is a coverage view and not a measure of enrollment or churn.
        Synthetic data."""
        first: dict[str, dt.date] = {}
        active: dict[dt.date, set[str]] = {}
        skipped = 0
        for r in self.load_store().values():
            m = (r["member_id"] or "").strip()
            try:
                month = parse_service_date(r["service_date"]).replace(day=1)
            except ValueError:
                skipped += 1
                continue
            if not m:
                skipped += 1
                continue
            active.setdefault(month, set()).add(m)
            if m not in first or month < first[m]:
                first[m] = month
        months = sorted(active)
        rows = []
        prior_index = None
        prior_active: set[str] = set()
        for i, month in enumerate(months):
            new = sum(first[m] == month for m in active[month])
            n = len(active[month])
            returning = n - new
            index = month.year * 12 + month.month
            consecutive = len(active[month] & prior_active) if prior_index == index - 1 else 0
            rows.append({"month": month.isoformat()[:7], "active_members": n, "new_members": new,
                         "returning_members": returning, "also_seen_previous_month": consecutive,
                         "returning_after_gap": returning - consecutive,
                         "new_share": round(new / n, 4), "first_month": i == 0})
            prior_index, prior_active = index, active[month]
        return {"months": rows, "skipped_rows": skipped}

    def denials_by_weekday(self, min_claims: int = 30) -> list[dict]:
        """Claims, denials and denial rate by service-date weekday (Monday
        first). Weekdays under `min_claims` are listed but flagged `low_volume`.
        Rows with an unparseable service date are skipped. Synthetic data: the
        generator does not model weekday effects, so differences here are noise
        unless they are large relative to the volume."""
        import datetime as _dt
        names = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
        counts = [[0, 0] for _ in names]
        for row in self.load_store().values():
            try:
                wd = _dt.date.fromisoformat(row["service_date"]).weekday()
            except (ValueError, TypeError):
                continue
            counts[wd][0] += 1
            counts[wd][1] += row["status"] == "denied"
        return [{"weekday": names[i], "claims": c, "denied": d,
                 "denial_rate": round(d / c, 4) if c else 0.0, "low_volume": c < min_claims}
                for i, (c, d) in enumerate(counts) if c]

    def allowed_variation_by_procedure(self, min_claims: int = 10, top: int = 6) -> list[dict]:
        """Per procedure code, the mean allowed amount on non-denied claims in
        each plan with at least `min_claims` claims, and the spread between the
        highest and lowest plan mean as a share of the lowest. Only procedures
        with two or more qualifying plans are returned, widest spread first
        (ties by code). Synthetic: the generator has no plan-specific contract
        rates, so spreads show sampling noise and mix, not negotiated prices."""
        groups: dict[str, dict[str, list[float]]] = {}
        for r in self.load_store().values():
            if r["status"] == "denied":
                continue
            groups.setdefault(r["procedure_code"], {}).setdefault(r["plan_type"], []).append(float(r["allowed_amount"] or 0))
        out = []
        for code, plans in groups.items():
            means = {pl: sum(v) / len(v) for pl, v in plans.items() if len(v) >= min_claims}
            if len(means) < 2:
                continue
            lo, hi = min(means.values()), max(means.values())
            if lo <= 0:
                continue
            out.append({"procedure_code": code,
                        "plan_means": {k: round(v, 2) for k, v in sorted(means.items())},
                        "spread_pct": round((hi - lo) / lo * 100, 1)})
        return sorted(out, key=lambda r: (-r["spread_pct"], r["procedure_code"]))[:top]

    def paid_per_active_member_by_month(self, min_members: int = 20) -> list[dict]:
        """Paid dollars per member with at least one claim that service month
        (a utilization-side stand-in for PMPM: true PMPM needs enrollment, which
        this store does not have). Months with fewer than `min_members` active
        members are flagged `low_volume`. Months sort ascending; rows without a
        parseable service date are skipped. Synthetic data."""
        months: dict[str, dict] = {}
        for r in self.load_store().values():
            try:
                m = parse_service_date(r["service_date"]).isoformat()[:7]
            except ValueError:
                continue
            a = months.setdefault(m, {"members": set(), "paid": 0.0, "claims": 0})
            a["members"].add(r["member_id"])
            a["paid"] += float(r["paid_amount"] or 0)
            a["claims"] += 1
        return [{"month": m, "active_members": len(a["members"]), "claims": a["claims"],
                 "paid": round(a["paid"], 2), "paid_per_active_member": round(a["paid"] / len(a["members"]), 2),
                 "low_volume": len(a["members"]) < min_members}
                for m, a in sorted(months.items())]

    def plan_cost_sharing(self) -> list[dict]:
        """Per plan type, on non-denied claims: network discount (billed to
        allowed) and member cost share (allowed minus paid, as a share of
        allowed). Illustrative synthetic metrics, not real benefit design."""
        plans: dict[str, dict] = {}
        for row in self.load_store().values():
            if row["status"] == "denied":
                continue
            p = plans.setdefault(row["plan_type"] or "Unknown",
                                 {"claims": 0, "billed": 0.0, "allowed": 0.0, "paid": 0.0})
            p["claims"] += 1
            p["billed"] += float(row["billed_amount"] or 0)
            p["allowed"] += float(row["allowed_amount"] or 0)
            p["paid"] += float(row["paid_amount"] or 0)
        out = [{"plan": name, "claims": p["claims"],
                "network_discount": round(1 - p["allowed"] / p["billed"], 4) if p["billed"] else 0.0,
                "member_cost_share": round((p["allowed"] - p["paid"]) / p["allowed"], 4)
                if p["allowed"] else 0.0}
               for name, p in plans.items()]
        return sorted(out, key=lambda r: (-r["member_cost_share"], r["plan"]))

    def procedure_cost_sharing(self, min_claims: int = 30) -> dict:
        """Per procedure code, on non-denied claims: network discount (billed
        to allowed), member cost share (allowed minus paid, as a share of
        allowed) and average allowed amount per claim, all dollar-weighted.
        Codes under min_claims claims are counted, not listed. Highest member
        cost share first, then code. Illustrative synthetic metrics, not real
        benefit design; a code with a high cost share here says how this
        generator prices it."""
        agg: dict[str, dict] = {}
        for row in self.load_store().values():
            if row["status"] == "denied":
                continue
            a = agg.setdefault(row["procedure_code"] or "Unknown", {"n": 0, "b": 0.0, "al": 0.0, "pd": 0.0})
            a["n"] += 1
            a["b"] += float(row["billed_amount"] or 0)
            a["al"] += float(row["allowed_amount"] or 0)
            a["pd"] += float(row["paid_amount"] or 0)
        rows, thin = [], 0
        for code, a in agg.items():
            if a["n"] < min_claims:
                thin += 1
                continue
            rows.append({"procedure_code": code, "claims": a["n"],
                         "network_discount": round(1 - a["al"] / a["b"], 4) if a["b"] else 0.0,
                         "member_cost_share": round((a["al"] - a["pd"]) / a["al"], 4) if a["al"] else 0.0,
                         "avg_allowed": round(a["al"] / a["n"], 2)})
        rows.sort(key=lambda r: (-r["member_cost_share"], r["procedure_code"]))
        return {"min_claims": min_claims, "codes_listed": len(rows), "codes_below_min": thin, "procedures": rows}

    def cost_share_spread(self, min_claims: int = 30) -> dict:
        """Per plan type, the spread of the per-claim member cost share
        ((allowed - paid) / allowed) on non-denied claims: 10th, 50th and 90th
        percentile (nearest rank) and the mean. plan_cost_sharing gives one
        dollar-weighted figure per plan; this shows how much individual claims
        vary around it. Claims with a zero, blank or non-numeric allowed amount
        or a non-numeric paid amount are skipped. Plans under min_claims are
        left out. Illustrative synthetic metric, not real benefit design."""
        import math
        by: dict[str, list[float]] = {}
        for r in self.load_store().values():
            if r["status"] == "denied":
                continue
            try:
                al, pd_ = float(r["allowed_amount"]), float(r["paid_amount"])
            except (TypeError, ValueError):
                continue
            if not (math.isfinite(al) and math.isfinite(pd_)) or al <= 0:
                continue
            by.setdefault(r["plan_type"] or "Unknown", []).append((al - pd_) / al)
        def pct(v, q):
            return v[max(0, math.ceil(q * len(v)) - 1)]
        rows = []
        for k, v in sorted(by.items()):
            if len(v) < min_claims:
                continue
            v.sort()
            rows.append({"plan": k, "claims": len(v), "p10": round(pct(v, 0.1), 4), "p50": round(pct(v, 0.5), 4),
                         "p90": round(pct(v, 0.9), 4), "mean": round(sum(v) / len(v), 4)})
        return {"plans": rows}

    def denial_rate_outliers(self, z: float = 2.0, min_claims: int = 20) -> list[dict]:
        """Plan/month cells whose denial rate differs from the overall rate by
        at least `z` binomial standard errors. A statistical screen for where
        to look first, not proof of anything; synthetic data, illustrative.
        Invalid service dates are excluded from both cells and the benchmark.
        Cells with fewer than `min_claims` claims are not screened but still
        contribute to the benchmark. Sorted by |z|."""
        cells: dict[tuple[str, str], list[int]] = {}
        for r in self.load_store().values():
            try:
                month = parse_service_date(r["service_date"]).isoformat()[:7]
            except ValueError:
                continue
            c = cells.setdefault((r["plan_type"] or "Unknown", month), [0, 0])
            c[0] += 1
            c[1] += r["status"] == "denied"
        total = sum(n for n, _ in cells.values())
        denied = sum(d for _, d in cells.values())
        if denied in (0, total):
            return []
        overall = denied / total
        out = []
        for (plan, month), (n, d) in cells.items():
            if n < min_claims:
                continue
            se = math.sqrt(overall * (1 - overall) / n)
            score = (d / n - overall) / se
            if abs(score) >= z:
                out.append({"plan": plan, "month": month, "claims": n,
                            "denial_rate": round(d / n, 4), "overall_rate": round(overall, 4),
                            "z": round(score, 2)})
        return sorted(out, key=lambda r: (-abs(r["z"]), r["plan"], r["month"]))

    def paid_concentration(self, tiers=(0.01, 0.05, 0.10)) -> dict:
        """Share of total paid dollars held by the top X% of claims (by paid).

        Classic insurance concentration view: a few large claims usually
        carry a big share of spend. Each tier takes ceil(n * pct) claims, at
        least one. Synthetic data, illustrative."""
        import math

        paid = sorted((float(r["paid_amount"] or 0) for r in self.load_store().values()), reverse=True)
        total = sum(paid)
        out = {"claims": len(paid), "total_paid": round(total, 2), "tiers": [], "gini": None}
        if not paid or total <= 0:
            return out
        asc = paid[::-1]          # Gini of paid per claim: 0 = equal, 1 = one claim holds everything
        n = len(asc)
        out["gini"] = round(sum((2 * i - n + 1) * v for i, v in enumerate(asc)) / (n * total), 4)
        for pct in tiers:
            k = max(1, math.ceil(len(paid) * pct))
            out["tiers"].append({"top_pct": pct, "claims": k,
                                 "share_of_paid": round(sum(paid[:k]) / total, 4)})
        return out

    def procedure_discounts(self, min_claims: int = 20, top: int = 6) -> list[dict]:
        """Allowed-to-billed ratio per procedure code (a stand-in for the
        negotiated discount), lowest ratio first. Procedures with fewer than
        min_claims claims are skipped as too noisy. Denied claims are excluded
        because denied claims pay zero and most carry only a nominal
        generator-assigned allowed amount, not a payer decision. Synthetic,
        illustrative: not real contract rates."""
        agg: dict[str, list[float]] = {}
        for r in self.load_store().values():
            if r.get("status") == "denied":
                continue
            a = agg.setdefault(r["procedure_code"], [0, 0.0, 0.0])
            a[0] += 1
            a[1] += float(r["billed_amount"] or 0)
            a[2] += float(r["allowed_amount"] or 0)
        rows = [{"procedure": c, "claims": n, "billed": round(b, 2), "allowed": round(al, 2),
                 "allowed_to_billed": round(al / b, 4)}
                for c, (n, b, al) in agg.items() if n >= min_claims and b > 0]
        rows.sort(key=lambda x: (x["allowed_to_billed"], x["procedure"]))
        return rows[:top]

    def procedure_denial_screen(self, min_claims: int = 30, top: int = 5, z: float = 1.96) -> dict:
        """Procedure codes whose denial rate's Wilson interval excludes the
        overall denial rate, ordered by distance from it. Codes under
        min_claims are skipped. With many codes and 95% intervals an occasional code
        clears the bar by chance alone, and the generator draws denials at
        one rate for every code, so hits are screening leads, not findings."""
        import math

        agg: dict[str, list] = {}
        for r in self.load_store().values():
            c = agg.setdefault(r["procedure_code"] or "Unknown", [0, 0])
            c[0] += 1
            c[1] += r["status"] == "denied"
        total = sum(n for n, _ in agg.values())
        overall = sum(d for _, d in agg.values()) / total if total else 0.0
        tested, hits = 0, []
        for code, (n, d) in agg.items():
            if n < min_claims:
                continue
            tested += 1
            p = d / n
            denom = 1 + z * z / n
            centre = (p + z * z / (2 * n)) / denom
            half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / denom
            lo, hi = max(0.0, centre - half), min(1.0, centre + half)
            if not lo <= overall <= hi:
                hits.append({"procedure": code, "claims": n, "denial_rate": round(p, 4),
                             "low": round(lo, 4), "high": round(hi, 4),
                             "gap_pp": round((p - overall) * 100, 2)})
        hits.sort(key=lambda h: (-abs(h["gap_pp"]), h["procedure"]))
        return {"overall": round(overall, 4), "tested": tested, "min_claims": min_claims, "hits": hits[:top]}

    def denied_dollars_by_reason(self) -> list[dict]:
        """Billed dollars on denied claims per denial reason, largest first,
        with each reason's share of all denied billed dollars. Counts alone can
        hide that a rare reason hits expensive procedures. Synthetic,
        illustrative."""
        agg: dict[str, list[float]] = {}
        for r in self.load_store().values():
            if r.get("status") != "denied":
                continue
            a = agg.setdefault(r.get("denial_reason") or "unspecified", [0, 0.0])
            a[0] += 1
            a[1] += float(r["billed_amount"] or 0)
        total = sum(v[1] for v in agg.values())
        rows = [{"reason": k, "claims": n, "billed": round(b, 2),
                 "share": round(b / total, 4) if total else 0.0,
                 "avg_billed": round(b / n, 2)} for k, (n, b) in agg.items()]
        rows.sort(key=lambda x: (-x["billed"], x["reason"]))
        return rows

    def appeal_scenario(self, rates: tuple[float, ...] = (0.05, 0.10, 0.20, 0.30),
                        exclude_reasons: tuple[str, ...] = ()) -> dict:
        """Hypothetical sensitivity table: if a share of denied claims were
        overturned on review, how many billed dollars would that touch? Each
        rate is applied uniformly to denied billed dollars (reasons in
        `exclude_reasons` are left out and listed). A scenario for sizing a
        review queue, not a prediction: real overturn rates differ by reason
        and payer process, and billed dollars are not paid dollars. Rates must
        be between 0 and 1. Synthetic data; nothing is appealed or paid."""
        for r in rates:
            if not 0 <= r <= 1:
                raise ValueError("rates must be between 0 and 1")
        skip = set(exclude_reasons)
        known = {(r.get("denial_reason") or "unspecified") for r in self.load_store().values()
                 if r.get("status") == "denied"}
        unknown = sorted(skip - known)
        if unknown:
            raise ValueError(f"unknown denial reason(s) {unknown}; denied claims in the store use {sorted(known)}")
        claims, billed = 0, 0.0
        reasons: dict[str, list] = {}
        for row in self.load_store().values():
            reason = row.get("denial_reason") or "unspecified"
            if row.get("status") != "denied" or reason in skip:
                continue
            claims += 1
            billed += float(row["billed_amount"] or 0)
            reasons.setdefault(reason, []).append(float(row["billed_amount"] or 0))
        by_reason = [{"reason": reason, "denied_claims": len(amounts), "denied_billed": round(math.fsum(amounts), 2),
                      "share_of_billed_in_scope": round(math.fsum(amounts) / billed, 4) if billed else None,
                      "largest_claim_billed": round(max(amounts), 2)}
                     for reason, amounts in reasons.items()]
        by_reason.sort(key=lambda r: (-r["denied_billed"], r["reason"]))
        # how many claims, taken largest billed first, reach a share of the billed dollars in scope
        ordered = sorted((a for amounts in reasons.values() for a in amounts), reverse=True)
        cents = [round(a * 100) for a in ordered]        # whole cents, so the target is exact
        coverage = []
        for target in (0.5, 0.8):
            running = needed = 0
            while sum(cents) > 0 and running < target * sum(cents):
                running += cents[needed]
                needed += 1
            coverage.append({"share_of_billed": target, "claims_needed": needed if running else None,
                             "share_of_claims": round(needed / claims, 4) if running else None})
        # how old the queue is, counted from service date (the store has no denial or filing dates)
        dates, scoped = [], []
        for row in self.load_store().values():
            try:
                day = parse_service_date(row["service_date"])
            except ValueError:
                day = None
            if day is not None:
                dates.append(day)
            if row.get("status") == "denied" and (row.get("denial_reason") or "unspecified") not in skip:
                scoped.append((day, float(row["billed_amount"] or 0)))
        latest = max(dates, default=None)
        bands = [("0-30", 0, 30), ("31-90", 31, 90), ("91-180", 91, 180), ("181+", 181, None), ("no usable date", None, None)]
        aging = []
        for label, low, high in bands:
            amounts = [amount for day, amount in scoped
                       if (day is None if low is None else
                           day is not None and low <= (latest - day).days and (high is None or (latest - day).days <= high))]
            aging.append({"days_since_service": label, "denied_claims": len(amounts),
                          "denied_billed": round(math.fsum(amounts), 2)})
        return {"age_as_of_latest_service_date": latest.isoformat() if latest else None, "by_service_age": aging,
                "largest_first_coverage": coverage, "by_reason": by_reason,"denied_claims_in_scope": claims, "denied_billed_in_scope": round(billed, 2),
                "excluded_reasons": sorted(skip),
                "scenarios": [{"overturn_rate": r, "claims_touched": round(claims * r, 1),
                               "billed_touched": round(billed * r, 2)} for r in sorted(rates)]}

    def procedure_diagnosis_pairs(self, min_claims: int = 15, top: int = 8, z: float = 1.96) -> dict:
        """Denial rate for each procedure-code x diagnosis-code pair with at least `min_claims`
        claims, with a Wilson score interval. A pair is flagged when its interval excludes the
        overall denial rate. The result also reports how many pairs were tested and about how many
        would be flagged by chance alone (tested x 5%), so the flag count can be read against that
        baseline: a count near it says little. Pairs below `min_claims` are not shown. Synthetic
        data; a screening view for "do these two codes belong together", not a medical-necessity
        finding."""
        import math

        if min_claims < 1 or top < 1 or not math.isfinite(z) or z <= 0:
            raise ValueError("min_claims and top must be 1 or more and z a finite number above 0")
        cells: dict[tuple[str, str], list[int]] = {}
        total = denied = 0
        for r in self.load_store().values():
            c = cells.setdefault((r["procedure_code"] or "Unknown", r["diagnosis_code"] or "Unknown"), [0, 0])
            c[0] += 1
            c[1] += r["status"] == "denied"
            total += 1
            denied += r["status"] == "denied"
        overall = denied / total if total else 0.0
        rows = []
        for (proc, dx), (n, d) in cells.items():
            if n < min_claims:
                continue
            p = d / n
            denom = 1 + z * z / n
            centre = (p + z * z / (2 * n)) / denom
            half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / denom
            low, high = max(0.0, centre - half), min(1.0, centre + half)
            rows.append({"procedure_code": proc, "diagnosis_code": dx, "claims": n, "denied": d,
                         "denial_rate": round(p, 4), "low": round(low, 4), "high": round(high, 4),
                         "differs_from_overall": not (low <= overall <= high)})
        rows.sort(key=lambda r: (-r["claims"], r["procedure_code"], r["diagnosis_code"]))
        flagged = [r for r in rows if r["differs_from_overall"]]
        return {"overall_denial_rate": round(overall, 4), "pairs_in_store": len(cells), "pairs_tested": len(rows),
                "flagged": len(flagged), "expected_flags_by_chance": round(0.05 * len(rows), 1),
                "flagged_pairs": sorted(flagged, key=lambda r: (-abs(r["denial_rate"] - overall), r["procedure_code"]))[:top],
                "largest_pairs": rows[:top]}

    def repeat_denial_members(self, min_denials: int = 3, top: int = 5) -> list[dict]:
        """Synthetic member ids with at least min_denials denied claims, most
        denials first, with their denial rate. A starting point for an
        outreach or billing-pattern review; with random synthetic data it is
        illustrative only."""
        agg: dict[str, list[int]] = {}
        for r in self.load_store().values():
            a = agg.setdefault(r["member_id"], [0, 0])
            a[0] += 1
            a[1] += r.get("status") == "denied"
        rows = [{"member": m, "claims": n, "denied": d, "denial_rate": round(d / n, 4)}
                for m, (n, d) in agg.items() if d >= min_denials]
        rows.sort(key=lambda x: (-x["denied"], -x["denial_rate"], x["member"]))
        return rows[:top]

    def plan_denied_dollars(self) -> list[dict]:
        """Per plan: denial rate by claim count next to the share of billed
        dollars that sit on denied claims. A gap between the two means denials
        concentrate on cheaper (below) or costlier (above) claims. Synthetic
        labels only; sorted by denied billed dollars, descending."""
        plans: dict[str, dict] = {}
        for row in self.load_store().values():
            p = plans.setdefault(row["plan_type"] or "Unknown",
                                 {"claims": 0, "denied": 0, "billed": 0.0, "denied_billed": 0.0})
            b = float(row["billed_amount"] or 0)
            p["claims"] += 1
            p["billed"] += b
            if row["status"] == "denied":
                p["denied"] += 1
                p["denied_billed"] += b
        out = [{"plan": k, "claims": v["claims"],
                "denial_rate": round(v["denied"] / v["claims"], 4),
                "denied_billed": round(v["denied_billed"], 2),
                "denied_dollar_share": round(v["denied_billed"] / v["billed"], 4) if v["billed"] else 0.0}
               for k, v in plans.items()]
        return sorted(out, key=lambda r: (-r["denied_billed"], r["plan"]))

    DENIAL_CATEGORIES = {
        "not medically necessary": "clinical review",
        "missing prior authorization": "administrative process",
        "timely filing exceeded": "administrative process",
        "duplicate claim": "billing error",
        "out-of-network provider": "network / coverage",
    }

    def denial_categories(self) -> list[dict]:
        """Denied claims grouped into broad, illustrative categories (clinical
        review, administrative process, billing error, network / coverage) with
        claims, billed dollars and share of denied claims. The mapping is a
        simplified teaching taxonomy, not an industry standard; unmapped
        reasons fall under "other"."""
        agg: dict[str, list[float]] = {}
        for r in self.load_store().values():
            if r.get("status") != "denied":
                continue
            cat = self.DENIAL_CATEGORIES.get(r.get("denial_reason") or "", "other")
            a = agg.setdefault(cat, [0, 0.0])
            a[0] += 1
            a[1] += float(r["billed_amount"] or 0)
        total = sum(v[0] for v in agg.values())
        rows = [{"category": k, "claims": n, "billed": round(b, 2), "share": round(n / total, 4)}
                for k, (n, b) in agg.items()]
        return sorted(rows, key=lambda x: (-x["claims"], x["category"]))

    @staticmethod
    def chi2_sf(x: float, df: int) -> float:
        """Survival function of the chi-square distribution (upper-tail p-value)
        via the regularized incomplete gamma function: series for x < a + 1,
        continued fraction otherwise. Standard library only."""
        if x <= 0 or df <= 0:
            return 1.0
        a, xx = df / 2.0, x / 2.0
        gln = math.lgamma(a)
        if xx < a + 1:
            term = total = 1.0 / a
            n = a
            for _ in range(500):
                n += 1
                term *= xx / n
                total += term
                if abs(term) < abs(total) * 1e-14:
                    break
            return max(0.0, min(1.0, 1.0 - total * math.exp(-xx + a * math.log(xx) - gln)))
        tiny = 1e-300
        b = xx + 1 - a
        c = 1 / tiny
        d = 1 / b
        h = d
        for i in range(1, 500):
            an = -i * (i - a)
            b += 2
            d = an * d + b
            d = tiny if abs(d) < tiny else d
            c = b + an / c
            c = tiny if abs(c) < tiny else c
            d = 1 / d
            delta = d * c
            h *= delta
            if abs(delta - 1) < 1e-14:
                break
        return max(0.0, min(1.0, math.exp(-xx + a * math.log(xx) - gln) * h))

    def stop_loss_view(self, attachment: float = 10000.0, min_members: int = 10) -> dict:
        """Illustrative per-member stop-loss view: for each member, the paid
        dollars above an `attachment` point, summed over the store (a hypothetical
        excess-of-loss layer, not a product quote and no money moves). Returns
        members above the point, their share, the excess dollars, the share of
        all paid dollars that sit above the point, and the largest member excess.
        Totals span every service month in the store, so this is not an annual
        figure, and the store mixes batches of different origins. Returns
        {"members": n} only below `min_members`, or when nothing was paid.
        Synthetic data; the attachment point is a parameter, not a benchmark."""
        if not math.isfinite(attachment) or attachment < 0:
            raise ValueError("attachment must be a finite non-negative number")
        totals: dict[str, float] = {}
        for row in self.load_store().values():
            totals[row["member_id"]] = totals.get(row["member_id"], 0.0) + float(row["paid_amount"] or 0)
        n, grand = len(totals), sum(totals.values())
        if n < min_members or grand <= 0:
            return {"members": n}
        excess = [v - attachment for v in totals.values() if v > attachment]
        return {"members": n, "attachment": attachment, "members_above": len(excess),
                "share_members_above": round(len(excess) / n, 4), "excess_paid": round(sum(excess), 2),
                "share_of_paid_above": round(sum(excess) / grand, 4),
                "largest_excess": round(max(excess), 2) if excess else 0.0}

    def stop_loss_by_service_year(self, attachments: tuple[float, ...] = (10000.0, 25000.0, 50000.0),
                                  min_members: int = 10) -> dict:
        """The stop-loss view with each member's paid dollars accumulated within
        a service calendar year instead of across the whole store. Years with
        fewer than `min_members` members or nothing paid report only their
        counts. `months_with_claims` and `latest_service_date` show how much of
        each year the store holds; neither establishes a complete year. Claims
        without a usable service date are left out and counted. Illustrative,
        synthetic data; the attachment points are parameters, not benchmarks."""
        for a in attachments:
            if not math.isfinite(a) or a < 0:
                raise ValueError("attachment must be a finite non-negative number")
        years: dict[int, dict] = {}
        undated = 0
        for row in self.load_store().values():
            try:
                day = parse_service_date(row["service_date"])
            except ValueError:
                undated += 1
                continue
            y = years.setdefault(day.year, {"claims": 0, "months": set(), "latest": day, "members": {}})
            y["claims"] += 1
            y["months"].add(day.month)
            y["latest"] = max(y["latest"], day)
            y["members"][row["member_id"]] = (y["members"].get(row["member_id"], 0.0)
                                              + float(row["paid_amount"] or 0))
        out = []
        for year in sorted(years):
            y = years[year]
            totals = list(y["members"].values())
            paid = sum(totals)
            layers = []
            if len(totals) >= min_members and paid > 0:
                for a in attachments:
                    excess = [v - a for v in totals if v > a]
                    layers.append({"attachment": a, "members_above": len(excess),
                                   "excess_paid": round(sum(excess), 2),
                                   "share_of_paid_above": round(sum(excess) / paid, 4)})
            out.append({"year": year, "claims": y["claims"], "members": len(totals), "paid": round(paid, 2),
                        "months_with_claims": len(y["months"]), "latest_service_date": y["latest"].isoformat(),
                        "layers": layers})
        return {"years": out, "claims_without_usable_date": undated}

    def stop_loss_new_crossers(self, attachment: float = 50000.0) -> dict:
        """Members who are above `attachment` in the reporting service year
        only when the latest ingest batch is counted. The batch is the highest
        CLM-yymmdd-Bnn claim id prefix; other ids are never the latest batch.
        A batch can carry back-dated service, so "new" means new to this store,
        not newly incurred. Illustrative, synthetic data."""
        if not math.isfinite(attachment) or attachment <= 0:
            raise ValueError("attachment must be a finite positive number")
        dated, batches = [], {}
        for row in self.load_store().values():
            found = re.match(r"^CLM-(\d{5})-B(\d+)-", row["claim_id"])
            if found:
                batches[found.group(0)[:-1]] = (int(found.group(1)), int(found.group(2)))
            try:
                dated.append((parse_service_date(row["service_date"]), row))
            except ValueError:
                continue
        out = {"attachment": attachment, "batch": None, "year": None, "members": []}
        if not dated or not batches:
            return out
        batch = max(batches, key=batches.get)
        year = reporting_date(d for d, _ in dated).year
        before, added = {}, {}
        for day, row in dated:
            if day.year != year:
                continue
            target = added if row["claim_id"].startswith(batch + "-") else before
            target.setdefault(row["member_id"], []).append(float(row["paid_amount"] or 0))
        for member, paid in added.items():
            prior = round(math.fsum(before.get(member, [])), 2)
            now = round(math.fsum(before.get(member, []) + paid), 2)
            if prior <= attachment < now:
                out["members"].append({"member_id": member, "paid_before": prior, "paid_now": now,
                                       "batch_paid": round(math.fsum(paid), 2)})
        out["members"].sort(key=lambda m: (-m["paid_now"], m["member_id"]))
        return {**out, "batch": batch, "year": year}

    def stop_loss_by_plan(self, attachment: float = 50000.0, z: float = 1.96) -> dict:
        """Per plan type, in the reporting service year: members with a
        claim, members above `attachment`, that share with a 95% Wilson
        interval, and paid dollars above the attachment. Members with only
        denied claims count in the denominator. A member is filed under the
        plan on their latest claim. No enrollment data, so members without
        claims are not counted. Illustrative, synthetic data."""
        if not math.isfinite(attachment) or attachment <= 0:
            raise ValueError("attachment must be a finite positive number")
        dated = []
        for row in self.load_store().values():
            try:
                dated.append((parse_service_date(row["service_date"]), row))
            except ValueError:
                continue
        if not dated:
            return {"attachment": attachment, "year": None, "plans": []}
        year = reporting_date(d for d, _ in dated).year
        members: dict[str, list] = {}
        for day, row in sorted(dated, key=lambda x: (x[0], x[1]["claim_id"])):
            if day.year == year:
                m = members.setdefault(row["member_id"], [row["plan_type"], []])
                m[0] = row["plan_type"]
                m[1].append(float(row["paid_amount"] or 0))
        by_plan: dict[str, list[float]] = {}
        for plan, paid in members.values():
            by_plan.setdefault(plan, []).append(round(math.fsum(paid), 2))
        plans = []
        for plan, totals in sorted(by_plan.items()):
            n, above = len(totals), [t - attachment for t in totals if t > attachment]
            share = len(above) / n
            centre = (share + z * z / (2 * n)) / (1 + z * z / n)
            half = z * math.sqrt(share * (1 - share) / n + z * z / (4 * n * n)) / (1 + z * z / n)
            plans.append({"plan": plan, "members": n, "above": len(above), "share": share,
                          "low": max(0.0, centre - half), "high": min(1.0, centre + half),
                          "paid_above": round(math.fsum(above), 2)})
        return {"attachment": attachment, "year": year, "plans": plans}

    def stop_loss_lookback(self, attachment: float = 50000.0, watch_share: float = 0.5) -> dict:
        """Split members of the reporting service year by where their paid
        dollars stood at a cutoff service date (the last day of the month two
        before the latest one), then count who is above `attachment` by the
        latest date. Members first seen after the cutoff are in "no claim yet".
        This looks back by service date, not by what had been received at the
        time, so it is not a measured forecast. Illustrative, synthetic data."""
        if not math.isfinite(attachment) or attachment <= 0:
            raise ValueError("attachment must be a finite positive number")
        if not math.isfinite(watch_share) or not 0 < watch_share <= 1:
            raise ValueError("watch share must be above 0 and at most 1")
        dated = []
        for row in self.load_store().values():
            try:
                dated.append((parse_service_date(row["service_date"]), row))
            except ValueError:
                continue
        empty = {"attachment": attachment, "watch_share": watch_share, "cutoff": None, "latest": None, "groups": []}
        if not dated:
            return empty
        latest = reporting_date(d for d, _ in dated)
        if latest.month < 3:
            return empty
        cutoff = dt.date(latest.year, latest.month - 1, 1) - dt.timedelta(days=1)
        before, total = {}, {}
        for day, row in dated:
            if day.year != latest.year:
                continue
            paid = float(row["paid_amount"] or 0)
            total.setdefault(row["member_id"], []).append(paid)
            if day <= cutoff:
                before.setdefault(row["member_id"], []).append(paid)
        counts = {name: [0, 0] for name in ("above", "approaching", "below", "no claim yet")}
        for member, paid in total.items():
            if member not in before:
                name = "no claim yet"
            else:
                then = round(math.fsum(before[member]), 2)
                name = ("above" if then > attachment else
                        "approaching" if then >= round(attachment * watch_share, 2) else "below")
            counts[name][0] += 1
            counts[name][1] += round(math.fsum(paid), 2) > attachment
        groups = [{"at_cutoff": name, "members": n, "above_by_latest": k, "share": k / n if n else None}
                  for name, (n, k) in counts.items()]
        return {**empty, "cutoff": cutoff.isoformat(), "latest": latest.isoformat(), "groups": groups}

    def stop_loss_duplicate_exposure(self, attachment: float = 50000.0) -> dict:
        """How much of the stop-loss picture rests on claims still to be checked
        as duplicates: the reporting service year with and without later paid
        claims that follow an earlier paid claim on the same member, procedure
        and service date (from duplicate_paid_queue). Repeat services can be
        legitimate, so this is a what-if for review order, not a correction.
        Illustrative, synthetic data."""
        if not math.isfinite(attachment) or attachment <= 0:
            raise ValueError("attachment must be a finite positive number")
        dated = []
        for row in self.load_store().values():
            try:
                dated.append((parse_service_date(row["service_date"]), row))
            except ValueError:
                continue
        out = {"attachment": attachment, "year": None, "above": 0, "paid_above": 0.0, "above_without": 0,
               "paid_above_without": 0.0, "members": []}
        if not dated:
            return out
        year = reporting_date(d for d, _ in dated).year
        flagged = {c["claim_id"] for c in self.duplicate_paid_queue() if c["earlier_claim_paid"]}
        paid: dict[str, list] = {}
        for day, row in dated:
            if day.year == year:
                cell = paid.setdefault(row["member_id"], [[], []])
                cell[row["claim_id"] in flagged].append(float(row["paid_amount"] or 0))
        for member, (kept, repeats) in paid.items():
            without = round(math.fsum(kept), 2)
            total = round(math.fsum(kept + repeats), 2)
            if total > attachment:
                out["above"] += 1
                out["paid_above"] += total - attachment
                if without > attachment:
                    out["above_without"] += 1
                    out["paid_above_without"] += without - attachment
                else:
                    out["members"].append({"member_id": member, "paid": total, "paid_without": without})
        out["members"].sort(key=lambda m: (-m["paid"], m["member_id"]))
        return {**out, "year": year, "paid_above": round(out["paid_above"], 2),
                "paid_above_without": round(out["paid_above_without"], 2)}

    def stop_loss_watch(self, attachment: float = 50000.0, watch_share: float = 0.5) -> dict:
        """Members whose paid dollars in the reporting service year are at
        least `watch_share` of an attachment point: the ones already above it and
        the ones getting close. Sorted by paid, highest first. Claims without a
        usable service date are left out and counted. Illustrative, synthetic
        data: the attachment and share are parameters, not contract terms or a
        notification rule, and being close does not predict crossing."""
        if not math.isfinite(attachment) or attachment <= 0:
            raise ValueError("attachment must be a finite positive number")
        if not math.isfinite(watch_share) or not 0 < watch_share <= 1:
            raise ValueError("watch share must be above 0 and at most 1")
        dated, undated = [], 0
        for row in self.load_store().values():
            try:
                dated.append((parse_service_date(row["service_date"]), row))
            except ValueError:
                undated += 1
        base = {"attachment": attachment, "watch_share": watch_share, "claims_without_usable_date": undated}
        if not dated:
            return {**base, "year": None, "latest_service_date": None, "above": 0, "approaching": 0, "members": []}
        latest = reporting_date(d for d, _ in dated)
        members: dict[str, dict] = {}
        for day, row in dated:
            if day.year != latest.year:
                continue
            m = members.setdefault(row["member_id"], {"member_id": row["member_id"], "plan_type": row["plan_type"],
                                                      "paid": 0.0, "claims": 0, "latest_service_date": day})
            m["paid"] += float(row["paid_amount"] or 0)
            m["claims"] += 1
            if day >= m["latest_service_date"]:
                m["latest_service_date"], m["plan_type"] = day, row["plan_type"]
        watch = []
        for m in members.values():
            paid = round(m["paid"], 2)
            if paid < round(attachment * watch_share, 2):
                continue
            watch.append({**m, "paid": paid, "status": "above" if paid > attachment else "approaching",
                          "remaining_to_attachment": round(max(attachment - paid, 0.0), 2),
                          "latest_service_date": m["latest_service_date"].isoformat()})
        watch.sort(key=lambda m: (-m["paid"], m["member_id"]))
        above = sum(m["status"] == "above" for m in watch)
        return {**base, "year": latest.year, "latest_service_date": latest.isoformat(), "above": above,
                "approaching": len(watch) - above, "members_in_year": len(members), "members": watch}

    def plan_denial_independence(self) -> dict:
        """Chi-square test of independence between plan type and denied/not
        denied. Returns the statistic, degrees of freedom and p-value, or
        {"plans": n} with no statistic when fewer than two plans or no variation.
        Plan is a synthetic label drawn independently of denial status by the
        generator, so a small p-value here would signal a generator or data
        problem rather than real plan behavior."""
        cells: dict[str, list[int]] = {}
        for r in self.load_store().values():
            c = cells.setdefault(r["plan_type"] or "Unknown", [0, 0])
            c[0] += 1
            c[1] += r["status"] == "denied"
        total = sum(c[0] for c in cells.values())
        denied = sum(c[1] for c in cells.values())
        if len(cells) < 2 or denied in (0, total):
            return {"plans": len(cells)}
        stat = 0.0
        for n, d in cells.values():
            for obs, exp in ((d, n * denied / total), (n - d, n * (total - denied) / total)):
                stat += (obs - exp) ** 2 / exp
        df = len(cells) - 1
        return {"plans": len(cells), "claims": total, "chi2": round(stat, 3), "df": df,
                "p_value": round(self.chi2_sf(stat, df), 4)}

    def age_band_denial_independence(self) -> dict:
        """Chi-square test of independence between age band and denied/not
        denied, same method as plan_denial_independence. Age band is a synthetic
        label and denial status is generated independently of it, so a small
        p-value would flag a generator or data problem, not age-related
        behavior. Returns {"bands": n} with no statistic when fewer than two
        bands or no variation."""
        cells: dict[str, list[int]] = {}
        for r in self.load_store().values():
            c = cells.setdefault(r["age_band"] or "Unknown", [0, 0])
            c[0] += 1
            c[1] += r["status"] == "denied"
        total = sum(c[0] for c in cells.values())
        denied = sum(c[1] for c in cells.values())
        if len(cells) < 2 or denied in (0, total):
            return {"bands": len(cells)}
        stat = 0.0
        for n, d in cells.values():
            for obs, exp in ((d, n * denied / total), (n - d, n * (total - denied) / total)):
                stat += (obs - exp) ** 2 / exp
        df = len(cells) - 1
        return {"bands": len(cells), "claims": total, "chi2": round(stat, 3), "df": df,
                "p_value": round(self.chi2_sf(stat, df), 4)}

    def denial_reason_mix_independence(self) -> dict:
        """Chi-square test of whether the mix of denial reasons differs by plan,
        among denied claims only (plan x reason table). Returns the statistic,
        degrees of freedom, p-value, Cramer's V (effect size, 0 to 1) and the
        smallest expected cell count; `small_cells` is True when that is under 5,
        where the chi-square approximation is unreliable. Returns {"plans": n,
        "reasons": m} with no statistic when fewer than two plans or two reasons
        have denials. The generator draws reasons independently of plan, so a
        small p-value would point to a data or generator problem."""
        return self._reason_mix_test("plan_type", "plans")

    def denial_reason_mix_by_age_band(self) -> dict:
        """The same chi-square test as denial_reason_mix_independence with age
        band in place of plan: among denied claims only, does the mix of denial
        reasons differ by age band (age band x reason table)? Returns the
        statistic, degrees of freedom, p-value, Cramer's V and the smallest
        expected cell count, with `small_cells` True under 5. Returns
        {"age_bands": n, "reasons": m} only when fewer than two age bands or
        two reasons have denials. A small p-value says the mix differs in this
        store; it does not say why, and a large one is not evidence the mix is
        the same. Age band is a synthetic label."""
        return self._reason_mix_test("age_band", "age_bands")

    def denial_reason_mix_by_procedure(self) -> dict:
        """The same chi-square test with procedure code as the row: among denied
        claims only, does the mix of denial reasons differ by procedure code?
        Same output fields as denial_reason_mix_by_age_band, with the row count
        under "procedures". Check small_cells (smallest expected count under 5)
        before trusting the p-value; with many codes some cells are thin. A small
        p-value says the mix differs in this store and not why, and a large one
        is not evidence the mix is the same. Procedure codes are illustrative."""
        return self._reason_mix_test("procedure_code", "procedures")

    def _reason_mix_test(self, field: str, label: str) -> dict:
        cells: dict[tuple[str, str], int] = {}
        for r in self.load_store().values():
            if r["status"] == "denied":
                key = (r[field] or "Unknown", r["denial_reason"] or "Unknown")
                cells[key] = cells.get(key, 0) + 1
        plans = sorted({k[0] for k in cells})
        reasons = sorted({k[1] for k in cells})
        if len(plans) < 2 or len(reasons) < 2:
            return {label: len(plans), "reasons": len(reasons)}
        total = sum(cells.values())
        prow = {p: sum(v for (pp, _), v in cells.items() if pp == p) for p in plans}
        rcol = {q: sum(v for (_, qq), v in cells.items() if qq == q) for q in reasons}
        stat, min_exp = 0.0, float("inf")
        for p in plans:
            for q in reasons:
                exp = prow[p] * rcol[q] / total
                min_exp = min(min_exp, exp)
                stat += (cells.get((p, q), 0) - exp) ** 2 / exp
        df = (len(plans) - 1) * (len(reasons) - 1)
        v = math.sqrt(stat / (total * (min(len(plans), len(reasons)) - 1)))
        return {label: len(plans), "reasons": len(reasons), "denied_claims": total, "chi2": round(stat, 3),
                "df": df, "p_value": round(self.chi2_sf(stat, df), 4), "cramers_v": round(v, 4),
                "min_expected": round(min_exp, 2), "small_cells": min_exp < 5}

    def plan_per_member(self) -> list[dict]:
        """Per plan: distinct synthetic members seen, claims per member and
        paid dollars per member in the store (a rough per-member-cost view; a
        real PMPM needs enrollment months, which this synthetic data lacks).
        Highest paid per member first."""
        agg: dict[str, dict] = {}
        for r in self.load_store().values():
            a = agg.setdefault(r["plan_type"], {"members": set(), "claims": 0, "paid": 0.0})
            a["members"].add(r["member_id"])
            a["claims"] += 1
            a["paid"] += float(r["paid_amount"] or 0)
        rows = [{"plan": p, "members": len(a["members"]), "claims": a["claims"],
                 "claims_per_member": round(a["claims"] / len(a["members"]), 2),
                 "paid_per_member": round(a["paid"] / len(a["members"]), 2)}
                for p, a in agg.items()]
        rows.sort(key=lambda x: (-x["paid_per_member"], x["plan"]))
        return rows

    def paid_curve(self, points: int = 20) -> list[tuple[float, float]]:
        """Cumulative share of paid dollars vs share of claims, largest claims
        first, as (claims_fraction, paid_fraction) from (0, 0) to (1, 1).
        Empty when there is nothing paid. Synthetic data, illustrative."""
        import math

        paid = sorted((float(r["paid_amount"] or 0) for r in self.load_store().values()), reverse=True)
        total = sum(paid)
        if not paid or total <= 0 or points < 1:
            return []
        out = [(0.0, 0.0)]
        for i in range(1, points + 1):
            k = math.ceil(len(paid) * i / points)
            out.append((round(k / len(paid), 4), round(sum(paid[:k]) / total, 4)))
        return out

    def procedures_by_denial_reason(self, top_reasons: int = 3, top_procs: int = 3) -> list[dict]:
        """For the most common denial reasons, the procedure codes denied for
        that reason most often. Each entry also gives the code's share of that
        reason's denials. Ties break on code. Synthetic, illustrative."""
        reasons: dict[str, dict[str, int]] = {}
        for r in self.load_store().values():
            if r["status"] != "denied":
                continue
            by_proc = reasons.setdefault(r["denial_reason"] or "unspecified", {})
            code = r["procedure_code"] or "Unknown"
            by_proc[code] = by_proc.get(code, 0) + 1
        ranked = sorted(reasons.items(), key=lambda kv: (-sum(kv[1].values()), kv[0]))[:top_reasons]
        out = []
        for reason, by_proc in ranked:
            total = sum(by_proc.values())
            procs = sorted(by_proc.items(), key=lambda kv: (-kv[1], kv[0]))[:top_procs]
            out.append({"reason": reason, "denials": total,
                        "procedures": [{"code": c, "denials": n, "share": round(n / total, 4)}
                                       for c, n in procs]})
        return out

    def denied_dollars_pareto(self, top: int = 5) -> dict:
        """Which procedure codes hold the most denied billed dollars: the top
        `top` codes with their denied dollars, share of all denied dollars and a
        running cumulative share, plus the number of codes with any denial.
        Billed dollars on denied claims are charges, not money lost. Ties break
        by code. Returns zero totals and no rows when nothing was denied.
        Synthetic data, so the ranking reflects the generator."""
        by: dict[str, float] = {}
        for r in self.load_store().values():
            if r["status"] == "denied":
                code = r["procedure_code"] or "Unknown"
                by[code] = by.get(code, 0.0) + float(r["billed_amount"] or 0)
        total = sum(by.values())
        ranked = sorted(by.items(), key=lambda kv: (-kv[1], kv[0]))[:top]
        rows, cum = [], 0.0
        for code, d in ranked:
            cum += d
            rows.append({"code": code, "denied_billed": round(d, 2), "share": round(d / total, 4),
                         "cumulative_share": round(cum / total, 4)})
        return {"codes_with_denials": len(by), "denied_billed_total": round(total, 2), "top": rows}

    def repeat_denial_clustering(self, min_denials: int = 2) -> dict:
        """How concentrated denials are among members: members with any claim,
        members with at least one denial, members with `min_denials` or more,
        and the share of all denials those repeat members account for. Also
        compares against what independent denials would give (binomial with the
        store-wide denial rate), so clustering is not read into random noise.
        Also returns `z`, observed minus expected repeat members over the
        standard deviation of that count under independence (members treated as
        independent, one store-wide rate), or None when that variance is zero.
        The store-wide rate mixes batches with different denial rates (see
        originrates), which by itself can push repeat members above the
        independent figure, so a positive z is a prompt to look and does not
        show members differ. Synthetic data."""
        per: dict[str, list[int]] = {}
        for r in self.load_store().values():
            c = per.setdefault(r["member_id"], [0, 0])
            c[0] += 1
            c[1] += r["status"] == "denied"
        claims = sum(c[0] for c in per.values())
        denials = sum(c[1] for c in per.values())
        if not claims:
            return {"members": 0, "with_denial": 0, "repeat_members": 0, "repeat_denial_share": 0.0,
                    "expected_repeat_members": 0.0, "denial_rate": 0.0, "min_denials": min_denials}
        p = denials / claims
        repeat = [c for c in per.values() if c[1] >= min_denials]
        expected = 0.0
        variance = 0.0
        for n, _ in per.values():
            q = 1.0
            for k in range(min_denials):
                from math import comb
                q -= comb(n, k) * p ** k * (1 - p) ** (n - k)
            q = min(max(q, 0.0), 1.0)
            expected += q
            variance += q * (1 - q)
        return {"members": len(per), "with_denial": sum(1 for c in per.values() if c[1]),
                "repeat_members": len(repeat),
                "repeat_denial_share": round(sum(c[1] for c in repeat) / denials, 4) if denials else 0.0,
                "expected_repeat_members": round(expected, 1), "denial_rate": round(p, 4),
                "min_denials": min_denials,
                "z": round((len(repeat) - expected) / variance ** 0.5, 2) if variance > 0 else None}

    def procedure_summary(self, top: int = 5) -> list[dict]:
        """Top procedure codes by total paid, with claim count, average billed
        and denial rate. Illustrative synthetic metrics."""
        store = self.load_store()
        procs: dict[str, dict] = {}
        for row in store.values():
            p = procs.setdefault(row["procedure_code"] or "Unknown",
                                 {"code": row["procedure_code"] or "Unknown",
                                  "claims": 0, "denied": 0, "billed": 0.0, "paid": 0.0})
            p["claims"] += 1
            p["denied"] += row["status"] == "denied"
            p["billed"] += float(row["billed_amount"] or 0)
            p["paid"] += float(row["paid_amount"] or 0)
        out = [{"code": p["code"], "claims": p["claims"],
                "avg_billed": round(p["billed"] / p["claims"], 2),
                "paid": round(p["paid"], 2),
                "denial_rate": round(p["denied"] / p["claims"], 4)}
               for p in procs.values()]
        return sorted(out, key=lambda r: (-r["paid"], r["code"]))[:top]

    def high_utilizers(self, min_claims: int = 3, top: int = 5) -> dict:
        """Members with many claims: a standard utilization-management view.

        Returns {"members_total", "high_utilizers", "share_of_paid", "top"}
        where high utilizers have at least `min_claims` claims in the store.
        Synthetic data, illustrative threshold.
        """
        store = self.load_store()
        members: dict[str, dict] = {}
        for row in store.values():
            m = members.setdefault(row["member_id"], {"member_id": row["member_id"],
                                                      "claims": 0, "paid": 0.0})
            m["claims"] += 1
            m["paid"] += float(row["paid_amount"] or 0)
        heavy = [m for m in members.values() if m["claims"] >= min_claims]
        total_paid = sum(m["paid"] for m in members.values())
        heavy_paid = sum(m["paid"] for m in heavy)
        top_rows = sorted(heavy, key=lambda m: (-m["claims"], -m["paid"], m["member_id"]))[:top]
        return {
            "members_total": len(members),
            "high_utilizers": len(heavy),
            "share_of_paid": round(heavy_paid / total_paid, 4) if total_paid else 0.0,
            "top": [{"member_id": m["member_id"], "claims": m["claims"],
                     "paid": round(m["paid"], 2)} for m in top_rows],
        }

    def member_claim_dispersion(self) -> dict:
        """Claims per member (members with at least one claim): mean, variance
        and variance-to-mean ratio. A ratio near 1 matches random (Poisson)
        assignment; well above 1 means claims cluster on a few members. The
        generator assigns members uniformly at random, so about 1 is expected
        here, and the store has no enrollment data, so zero-claim members are
        invisible and the ratio is only indicative."""
        per: dict[str, int] = {}
        for r in self.load_store().values():
            per[r["member_id"]] = per.get(r["member_id"], 0) + 1
        n = len(per)
        if n < 2:
            return {"members": n}
        mean = sum(per.values()) / n
        var = sum((c - mean) ** 2 for c in per.values()) / (n - 1)
        return {"members": n, "mean_claims": round(mean, 3), "variance": round(var, 3),
                "ratio": round(var / mean, 3)}

    def billed_percentiles(self, min_claims: int = 20) -> list[dict]:
        """Billed amount median, 90th and 99th percentile per plan (linear
        interpolation), plans under min_claims skipped. Shows tail weight that
        averages hide. Synthetic data; generator-shaped, not real charge patterns."""
        by: dict[str, list[float]] = {}
        for r in self.load_store().values():
            by.setdefault(r["plan_type"] or "Unknown", []).append(float(r["billed_amount"] or 0))

        def pct(v: list[float], q: float) -> float:
            k = (len(v) - 1) * q
            lo = int(k)
            hi = min(lo + 1, len(v) - 1)
            return v[lo] + (v[hi] - v[lo]) * (k - lo)
        out = []
        for plan, vals in by.items():
            if len(vals) < min_claims:
                continue
            vals.sort()
            out.append({"plan": plan, "claims": len(vals), "p50": round(pct(vals, 0.5), 2),
                        "p90": round(pct(vals, 0.9), 2), "p99": round(pct(vals, 0.99), 2)})
        return sorted(out, key=lambda r: (-r["p99"], r["plan"]))

    def plan_age_matrix(self, min_claims: int = 20) -> dict:
        """Average paid per claim for each plan x age band cell (all claims,
        denied count as 0). Cells under min_claims are None so thin cells are
        not read as findings. Rows follow plan name order, columns AGE_BANDS
        order. Plan and age are synthetic labels with no benefit or clinical
        realism: differences are generator noise."""
        from .claims import AGE_BANDS

        cells: dict[tuple, list] = {}
        for r in self.load_store().values():
            c = cells.setdefault((r["plan_type"] or "Unknown", r["age_band"] or "Unknown"), [0, 0.0])
            c[0] += 1
            c[1] += float(r["paid_amount"] or 0)
        plans = sorted({p for p, _ in cells})
        bands = [b for b in AGE_BANDS if any(b == k[1] for k in cells)]
        rows = []
        for plan in plans:
            vals = []
            for b in bands:
                n, paid = cells.get((plan, b), [0, 0.0])
                vals.append(round(paid / n, 2) if n >= min_claims else None)
            rows.append({"plan": plan, "avg_paid": vals})
        return {"bands": bands, "min_claims": min_claims, "rows": rows}

    def denial_rate_matrix(self, min_claims: int = 30) -> dict:
        """Denial rate for each plan x age band cell, with the cell's claim
        count. Cells under `min_claims` get a None rate so thin cells are not
        read as findings. Also returns the overall rate and the largest gap
        between two reportable cells in percentage points (None if fewer than two
        cells qualify). With about 20 cells, some gaps appear by chance, so the
        gap is a prompt to look, not a finding. Synthetic labels: denials are
        drawn at one rate."""
        from .claims import AGE_BANDS

        cells: dict[tuple, list] = {}
        tot = [0, 0]
        for r in self.load_store().values():
            c = cells.setdefault((r["plan_type"] or "Unknown", r["age_band"] or "Unknown"), [0, 0])
            c[0] += 1
            c[1] += r["status"] == "denied"
            tot[0] += 1
            tot[1] += r["status"] == "denied"
        plans = sorted({p for p, _ in cells})
        bands = [b for b in AGE_BANDS if any(b == k[1] for k in cells)]
        rows, rates = [], []
        for plan in plans:
            vals = []
            for b in bands:
                n, d = cells.get((plan, b), [0, 0])
                rate = round(d / n, 4) if n >= min_claims else None
                if rate is not None:
                    rates.append(rate)
                vals.append({"claims": n, "denial_rate": rate})
            rows.append({"plan": plan, "cells": vals})
        return {"bands": bands, "min_claims": min_claims,
                "overall_rate": round(tot[1] / tot[0], 4) if tot[0] else 0.0,
                "max_gap_pp": round((max(rates) - min(rates)) * 100, 2) if len(rates) >= 2 else None,
                "rows": rows}

    def batch_summary(self) -> list[dict]:
        """Claims per ingest batch, read from claim ids of the form
        CLM-<day>-B<nn>-<seq>. Ids without a batch marker are grouped as
        "initial". Shows whether a repeat run added an unexpected batch.
        Sorted by day then batch number; "initial" first."""
        import re
        pat = re.compile(r"^CLM-(\d+)-B(\d+)-\d+$")
        agg: dict[tuple, dict] = {}
        for r in self.load_store().values():
            m = pat.match(r["claim_id"])
            key = (m.group(1), int(m.group(2))) if m else ("", 0)
            a = agg.setdefault(key, {"claims": 0, "denied": 0})
            a["claims"] += 1
            a["denied"] += r["status"] == "denied"
        return [{"batch": f"{d}-B{n:02d}" if d else "initial", "claims": a["claims"],
                 "denial_rate": round(a["denied"] / a["claims"], 4)}
                for (d, n), a in sorted(agg.items())]

    def batch_denial_homogeneity(self, min_claims: int = 30) -> dict:
        """Does the denial rate hold steady across ingest batches? Chi-square
        test of homogeneity over batches with at least `min_claims` claims
        (the same batch ids as batch_summary), plus the batches whose rate is
        more than 2 standard errors from the pooled rate. With many batches a
        few flags are expected by chance (about 5%), so flagged batches are a
        prompt to look at the generator or source, not a finding. Returns
        {"batches": n} with no statistic when fewer than two batches qualify or
        nothing varies. `small_cells` is True when any expected count is under 5."""
        import re
        pat = re.compile(r"^CLM-(\d+)-B(\d+)-\d+$")
        agg: dict[str, list[int]] = {}
        for r in self.load_store().values():
            m = pat.match(r["claim_id"])
            key = f"{m.group(1)}-B{int(m.group(2)):02d}" if m else "initial"
            a = agg.setdefault(key, [0, 0])
            a[0] += 1
            a[1] += r["status"] == "denied"
        use = {k: v for k, v in agg.items() if v[0] >= min_claims}
        total = sum(v[0] for v in use.values())
        denied = sum(v[1] for v in use.values())
        if len(use) < 2 or denied in (0, total):
            return {"batches": len(use)}
        p = denied / total
        stat, min_exp, flagged = 0.0, float("inf"), []
        for k in sorted(use):
            n, d = use[k]
            for obs, exp in ((d, n * p), (n - d, n * (1 - p))):
                min_exp = min(min_exp, exp)
                stat += (obs - exp) ** 2 / exp
            z = (d / n - p) / math.sqrt(p * (1 - p) / n)
            if abs(z) > 2:
                flagged.append({"batch": k, "claims": n, "denial_rate": round(d / n, 4), "z": round(z, 2)})
        df = len(use) - 1
        return {"batches": len(use), "claims": total, "pooled_rate": round(p, 4), "chi2": round(stat, 3), "df": df,
                "p_value": round(self.chi2_sf(stat, df), 4), "min_expected": round(min_exp, 2),
                "small_cells": min_exp < 5, "flagged": flagged}

    @staticmethod
    def outcome_selected(tag: str | None) -> bool:
        """True for rows whose origin tag includes the 2026-11-22 duplicate-denial
        repair. That repair only retagged claims that were already denied, so the
        tag is chosen by the outcome: such groups are denied 100% by construction.
        Rate comparisons by origin exclude them (and say how many), because
        including them would measure the repair rule, not the data."""
        t = tag or ""
        return t.startswith("regenerated-") and "2026-11-22" in t[len("regenerated-"):].split("+")

    @staticmethod
    def origin_family(tag: str | None) -> str:
        """Coarse data-origin family: "generated" (also blank legacy tags),
        "regenerated" (any regenerated-* tag, including combined tags) or "other"."""
        t = (tag or "generated").strip() or "generated"
        return "generated" if t == "generated" else "regenerated" if t.startswith("regenerated") else "other"

    def origin_mix_by_month(self, min_claims: int = 30) -> dict:
        """Per service month: claims and denial rate by origin family, so a
        monthly rate is never read without knowing which generator regime filled
        the month. `mixed` is True when the family shares across the listed
        months span more than 50 points for some family (the monthly rate then
        moves with batch mix, not only with time). Months under `min_claims`
        are omitted. Exclusion counts are disjoint: invalid dates first, then
        outcome-selected tags, then claims in months below the volume floor."""
        cells: dict[str, dict[str, list[int]]] = {}
        skipped = invalid_dates = below_volume = 0
        for r in self.load_store().values():
            try:
                m = parse_service_date(r["service_date"]).isoformat()[:7]
            except ValueError:
                invalid_dates += 1
                continue
            if self.outcome_selected(r.get("data_origin")):
                skipped += 1
                continue
            c = cells.setdefault(m, {}).setdefault(self.origin_family(r.get("data_origin")), [0, 0])
            c[0] += 1
            c[1] += r["status"] == "denied"
        rows = []
        for m in sorted(cells):
            n = sum(v[0] for v in cells[m].values())
            if n < min_claims:
                below_volume += n
                continue
            rows.append({"month": m, "claims": n,
                         "families": {f: {"claims": v[0], "share": round(v[0] / n, 4), "denial_rate": round(v[1] / v[0], 4)}
                                      for f, v in sorted(cells[m].items())}})
        fams = sorted({f for r in rows for f in r["families"]})
        mixed = any(max(r["families"].get(f, {}).get("share", 0.0) for r in rows)
                    - min(r["families"].get(f, {}).get("share", 0.0) for r in rows) > 0.5 for f in fams) if rows else False
        return {"months": rows, "mixed": mixed, "min_claims": min_claims,
                "excluded_invalid_service_date": invalid_dates, "excluded_outcome_selected": skipped,
                "excluded_below_month_volume": below_volume}

    def denial_trend_test(self, min_claims: int = 30, family: str | None = None) -> dict:
        """Is the denial rate drifting up or down across service months?
        Cochran-Armitage trend test scored by elapsed calendar month, plus
        the weighted slope in percentage points per calendar month. Invalid
        service dates and months below `min_claims` are excluded; skipped
        months keep their place on the calendar but add no observations. Two-sided p-value from the normal approximation. Returns
        {"months": n} with no statistic when fewer than three months qualify or
        nothing varies. Pass `family` ("generated", "regenerated", "other") to test
        within one origin family only. The pooled test mixes data origins that can
        have different base rates, so a pooled trend is a descriptive rate change,
        not a time effect; compare it with the per-family result
        (denial_trend_stratified). A trend test says nothing about why."""
        months: dict[dt.date, list[int]] = {}
        for r in self.load_store().values():
            try:
                m = parse_service_date(r["service_date"]).replace(day=1)
            except ValueError:
                continue
            if family is not None and (self.origin_family(r.get("data_origin")) != family
                                       or self.outcome_selected(r.get("data_origin"))):
                continue
            c = months.setdefault(m, [0, 0])
            c[0] += 1
            c[1] += r["status"] == "denied"
        use = [(m, v[0], v[1]) for m, v in sorted(months.items()) if v[0] >= min_claims]
        total = sum(n for _, n, _ in use)
        denied = sum(d for _, _, d in use)
        if len(use) < 3 or denied in (0, total):
            return {"months": len(use)}
        p = denied / total
        first = use[0][0]
        t = [12 * (month.year - first.year) + month.month - first.month for month, _, _ in use]
        tbar = sum(n * ti for (_, n, _), ti in zip(use, t)) / total
        sxx = sum(n * (ti - tbar) ** 2 for (_, n, _), ti in zip(use, t))
        stat = sum((ti - tbar) * (d - n * p) for (_, n, d), ti in zip(use, t))
        z = stat / math.sqrt(p * (1 - p) * sxx)
        return {"months": len(use), "first": first.isoformat()[:7], "last": use[-1][0].isoformat()[:7], "claims": total,
                "pooled_rate": round(p, 4), "z": round(z, 3), "p_value": round(math.erfc(abs(z) / math.sqrt(2)), 4),
                "slope_pp_per_month": round(100 * stat / sxx, 3)}

    def origin_family_rates(self, min_claims: int = 30, exact: bool = False) -> dict:
        """Denial rate per data-origin family with a 95% Wilson interval, and a
        chi-square test of whether the rate differs across families (families
        under `min_claims` claims are left out). This is the check behind the
        batch-mix caveat on monthly views: if families differ, a monthly rate
        moves with the mix of batches. Returns {"families": n} with no statistic
        when fewer than two families qualify or nothing varies. With exact=True
        the groups are the exact data_origin tags instead of the coarse families
        (blank legacy tags count as "generated"), which separates regenerations
        that the family split lumps together. Rows whose tag was assigned by
        outcome (see outcome_selected) are excluded and counted in
        `excluded_outcome_selected`."""
        agg: dict[str, list[int]] = {}
        skipped = 0
        for r in self.load_store().values():
            if self.outcome_selected(r.get("data_origin")):
                skipped += 1
                continue
            key = ((r.get("data_origin") or "generated").strip() or "generated") if exact else self.origin_family(r.get("data_origin"))
            c = agg.setdefault(key, [0, 0])
            c[0] += 1
            c[1] += r["status"] == "denied"
        use = {f: v for f, v in agg.items() if v[0] >= min_claims}
        rows = []
        for f in sorted(use):
            n, d = use[f]
            z = 1.96
            p = d / n
            centre = (p + z * z / (2 * n)) / (1 + z * z / n)
            half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
            rows.append({"family": f, "claims": n, "denial_rate": round(p, 4),
                         "ci95": [round(max(0.0, centre - half), 4), round(min(1.0, centre + half), 4)]})
        total = sum(v[0] for v in use.values())
        denied = sum(v[1] for v in use.values())
        if len(use) < 2 or denied in (0, total):
            return {"families": len(use), "rows": rows, "excluded_outcome_selected": skipped}
        p = denied / total
        stat = sum((obs - exp) ** 2 / exp for n, d in use.values()
                   for obs, exp in ((d, n * p), (n - d, n * (1 - p))))
        df = len(use) - 1
        return {"families": len(use), "rows": rows, "chi2": round(stat, 3), "df": df,
                "p_value": round(self.chi2_sf(stat, df), 4), "excluded_outcome_selected": skipped}

    def denial_trend_stratified(self, min_claims: int = 30) -> dict:
        """Pooled denial trend next to the trend within each data-origin family,
        plus the monthly origin mix. If the pooled trend is significant but the
        per-family trends are not, the movement comes from batch mix."""
        mix = self.origin_mix_by_month(min_claims)
        fams = sorted({f for r in mix["months"] for f in r["families"]})
        return {"pooled": self.denial_trend_test(min_claims),
                "by_family": {f: self.denial_trend_test(min_claims, family=f) for f in fams},
                "origin_mixed": mix["mixed"]}

    def age_band_costs(self) -> list[dict]:
        """Claims, total paid, average paid per claim and denial rate by age band, in
        natural age order. Illustrative synthetic metrics."""
        from .claims import AGE_BANDS
        store = self.load_store()
        bands: dict[str, dict] = {}
        for row in store.values():
            b = bands.setdefault(row["age_band"] or "Unknown",
                                 {"claims": 0, "paid": 0.0, "denied": 0})
            b["claims"] += 1
            b["paid"] += float(row["paid_amount"] or 0)
            b["denied"] += row["status"] == "denied"
        order = {band: i for i, band in enumerate(AGE_BANDS)}
        return [{"age_band": name, "claims": b["claims"],
                 "total_paid": round(b["paid"], 2),
                 "avg_paid": round(b["paid"] / b["claims"], 2),
                 "denial_rate": round(b["denied"] / b["claims"], 4)}
                for name, b in sorted(bands.items(), key=lambda kv: (order.get(kv[0], 99), kv[0]))]

    def denial_reasons_by_plan(self) -> dict[str, list[tuple[str, int]]]:
        """Plan type -> denial reasons with counts, most common first.

        Shows whether a plan's denials are driven by a different reason than
        the book overall (e.g. prior authorization on one plan type).
        Synthetic, illustrative.
        """
        store = self.load_store()
        by_plan: dict[str, Counter] = {}
        for row in store.values():
            if row["status"] == "denied" and row["denial_reason"]:
                by_plan.setdefault(row["plan_type"] or "Unknown", Counter())[row["denial_reason"]] += 1
        return {plan: sorted(c.items(), key=lambda kv: (-kv[1], kv[0]))
                for plan, c in sorted(by_plan.items())}

    def denials_by_age_band(self) -> list[dict]:
        """Per age band (in AGE_BANDS order, unknown bands last): claims,
        denied claims, denial rate and the leading denial reason. Age band is a
        synthetic label per member with no clinical or benefit realism, so
        differences here come from the generator's random draws."""
        from .claims import AGE_BANDS

        agg: dict[str, dict] = {}
        for r in self.load_store().values():
            a = agg.setdefault(r["age_band"] or "Unknown", {"claims": 0, "denied": 0, "reasons": Counter()})
            a["claims"] += 1
            if r["status"] == "denied":
                a["denied"] += 1
                if r["denial_reason"]:
                    a["reasons"][r["denial_reason"]] += 1
        order = {b: i for i, b in enumerate(AGE_BANDS)}
        out = []
        for band, a in sorted(agg.items(), key=lambda kv: (order.get(kv[0], 99), kv[0])):
            top = sorted(a["reasons"].items(), key=lambda kv: (-kv[1], kv[0]))
            out.append({"age_band": band, "claims": a["claims"], "denied": a["denied"],
                        "denial_rate": round(a["denied"] / a["claims"], 4),
                        "top_reason": top[0][0] if top else ""})
        return out

    def member_denial_experience(self, min_claims: int = 3) -> dict:
        """Among members with at least min_claims claims: how many had no
        denial, one, or two or more, with shares. Members with fewer claims
        are excluded (one claim cannot show a pattern). Synthetic; denials
        are random draws, so this is a generator profile, not member behavior."""
        per: dict[str, list] = {}
        for r in self.load_store().values():
            c = per.setdefault(r["member_id"], [0, 0])
            c[0] += 1
            c[1] += r["status"] == "denied"
        elig = [d for n, d in per.values() if n >= min_claims]
        total = len(elig)
        buckets = {"no denials": sum(d == 0 for d in elig), "1 denial": sum(d == 1 for d in elig),
                   "2+ denials": sum(d >= 2 for d in elig)}
        return {"members": total, "min_claims": min_claims,
                "buckets": [{"bucket": k, "members": v, "share": round(v / total, 4) if total else 0.0}
                            for k, v in buckets.items()]}

    def member_diagnosis_breadth(self) -> dict:
        """Members grouped by how many distinct diagnosis codes appear on
        their claims (1, 2, or 3+): member counts and shares, claims, denial
        rate and average paid per member per group. Distinct codes on claims
        are a breadth proxy, not a count of conditions a member has: one
        condition can generate several codes and one code can repeat across
        visits. Synthetic; denials are random draws, so group differences
        show the generator, not member risk."""
        per: dict[str, dict] = {}
        for r in self.load_store().values():
            m = per.setdefault(r["member_id"], {"dx": set(), "claims": 0, "denied": 0, "paid": 0.0})
            m["dx"].add(r["diagnosis_code"] or "Unknown")
            m["claims"] += 1
            m["denied"] += r["status"] == "denied"
            m["paid"] += float(r["paid_amount"] or 0)
        groups: dict[str, list] = {"1 code": [], "2 codes": [], "3+ codes": []}
        for m in per.values():
            key = "1 code" if len(m["dx"]) == 1 else ("2 codes" if len(m["dx"]) == 2 else "3+ codes")
            groups[key].append(m)
        total = len(per)
        out = []
        for key, ms in groups.items():
            n = len(ms)
            claims = sum(m["claims"] for m in ms)
            denied = sum(m["denied"] for m in ms)
            out.append({"breadth": key, "members": n, "member_share": round(n / total, 4) if total else 0.0,
                        "claims": claims, "denial_rate": round(denied / claims, 4) if claims else 0.0,
                        "avg_paid_per_member": round(sum(m["paid"] for m in ms) / n, 2) if n else 0.0})
        return {"members": total, "groups": out}

    def service_date_gaps(self, top: int = 5) -> dict:
        """Describe gaps between the first and last valid stored service date.

        Count all empty dates even when only the longest gaps are listed.
        The window is an observed span, not enrollment or feed completeness.
        """
        counts: Counter[dt.date] = Counter()
        invalid_dates = 0
        for row in self.load_store().values():
            try:
                day = parse_service_date(row["service_date"])
            except ValueError:
                invalid_dates += 1
            else:
                counts[day] += 1
        if not counts:
            return {"days_covered": 0, "days_with_claims": 0, "days_without_claims": 0,
                    "claims_without_valid_service_date": invalid_dates, "gaps": [], "busiest_day": None}
        dates = sorted(counts)
        first, last = dates[0], dates[-1]
        covered = (last - first).days + 1
        one = dt.timedelta(days=1)
        gaps = [{"start": (a + one).isoformat(), "end": (b - one).isoformat(), "days": (b - a).days - 1}
                for a, b in zip(dates, dates[1:]) if b - a > one]
        gaps.sort(key=lambda g: (-g["days"], g["start"]))
        busiest = max(dates, key=counts.__getitem__)  # dates are ordered, so ties go to the earliest
        return {"first": first.isoformat(), "last": last.isoformat(), "days_covered": covered,
                "days_with_claims": len(dates), "days_without_claims": covered - len(dates),
                "claims_without_valid_service_date": invalid_dates, "gaps": gaps[:max(top, 0)],
                "busiest_day": {"day": busiest.isoformat(), "claims": counts[busiest]}}

    def procedure_diagnosis_mix(self, top: int = 5, min_claims: int = 30) -> list[dict]:
        """For the top procedure codes by claim volume (those with at least
        min_claims): how their claims split across diagnosis codes - the top
        three codes with shares, the number of distinct codes seen, and the
        top code's share as a concentration measure. A coding-pattern view:
        a procedure billed under many different diagnoses reads differently
        from one billed under a single code. Illustrative synthetic codes;
        shares describe the generator, not clinical practice."""
        from collections import Counter
        claims: Counter = Counter()
        mix: dict[str, Counter] = {}
        for r in self.load_store().values():
            proc = r["procedure_code"] or "Unknown"
            claims[proc] += 1
            mix.setdefault(proc, Counter())[r["diagnosis_code"] or "Unknown"] += 1
        out = []
        for proc, n in claims.most_common():
            if n < min_claims or len(out) >= top:
                continue
            mc = mix[proc].most_common(3)
            out.append({"procedure_code": proc, "claims": n, "distinct_diagnoses": len(mix[proc]),
                        "top_share": round(mc[0][1] / n, 4) if n else 0.0,
                        "top_diagnoses": [{"diagnosis_code": d, "claims": c, "share": round(c / n, 4)} for d, c in mc]})
        return out

    def repeat_procedures(self, min_visits: int = 2, top: int = 5) -> dict:
        """Members who receive the same procedure code on at least min_visits
        DISTINCT service dates: how many members and member/procedure groups
        qualify, their claims and paid dollars, and the top groups by visit
        count. Different dates make these repeat services, not the same-day
        same-procedure groups that `potential_duplicates` screens; repeat
        services can be a normal course of care, so this is a utilization
        pattern, not a finding. Rows with an unparseable service date are
        skipped. Synthetic data."""
        import datetime as _dt
        groups: dict[tuple, dict] = {}
        for r in self.load_store().values():
            try:
                d = _dt.date.fromisoformat(r["service_date"])
            except (ValueError, TypeError):
                continue
            key = (r["member_id"], r["procedure_code"] or "Unknown")
            g = groups.setdefault(key, {"dates": set(), "claims": 0, "paid": 0.0})
            g["dates"].add(d)
            g["claims"] += 1
            g["paid"] += float(r["paid_amount"] or 0)
        qual = [(k, g) for k, g in groups.items() if len(g["dates"]) >= min_visits]
        members = {k[0] for k, _ in qual}
        top_groups = sorted(qual, key=lambda kg: (-len(kg[1]["dates"]), kg[0][0], kg[0][1]))[:max(top, 0)]
        return {"min_visits": min_visits, "members": len(members), "groups": len(qual),
                "claims": sum(g["claims"] for _, g in qual),
                "paid": round(sum(g["paid"] for _, g in qual), 2),
                "top": [{"member_id": k[0], "procedure_code": k[1], "visits": len(g["dates"]),
                         "claims": g["claims"], "paid": round(g["paid"], 2),
                         "first": min(g["dates"]).isoformat(), "last": max(g["dates"]).isoformat()}
                        for k, g in top_groups]}

    def denial_queue(self, reason: str) -> dict:
        """Denied claims with one recorded reason (case ignored), largest billed
        first, each with the earliest paid claim for the same member and
        procedure on a later service date, if the store has one. That match does
        not link the two claims or show the denial was resolved."""
        rows = list(self.load_store().values())
        wanted = reason.strip().casefold()
        reasons = sorted({r["denial_reason"] for r in rows if r["status"] == "denied" and r["denial_reason"]})

        def day(r):
            try:
                return parse_service_date(r["service_date"])
            except ValueError:
                return None

        paid: dict[tuple, list] = {}
        for r in rows:
            if r["status"] == "paid" and (d := day(r)) is not None:
                paid.setdefault((r["member_id"], r["procedure_code"]), []).append((d, r["claim_id"]))
        claims = []
        for r in rows:
            if r["status"] != "denied" or r["denial_reason"].strip().casefold() != wanted:
                continue
            d = day(r)
            later = min((p for p in paid.get((r["member_id"], r["procedure_code"]), ()) if d and p[0] > d),
                        default=None)
            claims.append({"claim_id": r["claim_id"], "member_id": r["member_id"], "plan_type": r["plan_type"],
                           "procedure_code": r["procedure_code"], "service_date": r["service_date"],
                           "billed_amount": round(float(r["billed_amount"] or 0), 2),
                           "later_paid_claim_id": later[1] if later else ""})
        claims.sort(key=lambda c: (-c["billed_amount"], c["claim_id"]))
        return {"reason": reason.strip(), "known_reasons": reasons, "count": len(claims),
                "billed_total": round(sum(c["billed_amount"] for c in claims), 2),
                "with_later_paid": sum(bool(c["later_paid_claim_id"]) for c in claims), "claims": claims}

    def year_view_note(self) -> str:
        """Empty while the year views describe the reporting service year,
        otherwise a sentence saying which year they show and why."""
        days = []
        for row in self.load_store().values():
            try:
                days.append(parse_service_date(row["service_date"]))
            except ValueError:
                continue
        if not days or (shown := reporting_date(days)).year == max(days).year:
            return ""
        newest = max(days)
        count = sum(d.year == newest.year for d in days)
        return (f"Stop-loss and out-of-pocket year views show service year {shown.year}. {newest.year} has {count:,} "
                f"claim(s) with service dates through {newest.isoformat()} and takes over once stored dates reach "
                f"April 1, {newest.year}.")

    def denied_dollars_by_reason_month(self, months: int = 6) -> dict:
        """Billed dollars on denied claims by reason for the last `months` ended
        service months that have claims. The month of the latest stored service
        date is treated as not ended and is left out. Billed is a charge, not a
        loss or an amount owed."""
        cells: dict[str, dict[str, int]] = {}
        for row in self.load_store().values():
            try:
                month = parse_service_date(row["service_date"]).strftime("%Y-%m")
            except ValueError:
                continue
            reasons = cells.setdefault(month, {})
            if row["status"] == "denied":
                name = row["denial_reason"] or "Unknown"
                reasons[name] = reasons.get(name, 0) + round(float(row["billed_amount"] or 0) * 100)
        shown = sorted(cells)[:-1][-months:]
        names = sorted({name for m in shown for name in cells[m]})
        return {"months": shown, "reasons": {n: [cells[m].get(n, 0) / 100 for m in shown] for n in names}}

    def denial_followups(self) -> dict:
        """Count denied claims followed by a paid claim for the same member
        and procedure on a strictly later stored service date. Bucket the lag
        to the nearest such date once per denial. Not a recovery measure:
        ordinary new visits can match, and this store does not link claims or
        capture all follow-up. Skip invalid dates and missing match keys.
        """
        paid_dates: dict[tuple, list] = {}
        denied = []
        skipped = 0
        latest = None
        window_days = 30
        for r in self.load_store().values():
            eligible_status = r["status"] in {"paid", "denied"}
            try:
                d = parse_service_date(r["service_date"])
            except ValueError:
                skipped += eligible_status
                continue
            if latest is None or d > latest:
                latest = d
            if not eligible_status:
                continue
            key = ((r["member_id"] or "").strip(), (r["procedure_code"] or "").strip())
            if not all(key):
                skipped += 1
                continue
            if r["status"] == "paid":
                paid_dates.setdefault(key, []).append(d)
            else:
                denied.append((key, d, r["denial_reason"] or "Unknown", r.get("plan_type") or "Unknown"))
        for key, dates in paid_dates.items():
            paid_dates[key] = sorted(set(dates))
        buckets = {"1-7": 0, "8-30": 0, "31-90": 0, "91+": 0}
        by_reason: dict[str, list] = {}
        window_by_reason: dict[str, list] = {}
        window_by_month: dict[str, list] = {}
        window_by_plan: dict[str, list] = {}
        hit_total = eligible = within_window = 0
        cumulative = {7: 0, 14: 0, window_days: 0}
        matched_paid_keys = Counter()
        denials_with_multiple_paid_dates = 0
        for key, d, reason, plan in denied:
            dates = paid_dates.get(key, ())
            i = bisect_right(dates, d)
            hit = i < len(dates)
            lag = (dates[i] - d).days if hit else None
            in_cohort = (latest - d).days >= window_days
            matched = in_cohort and lag is not None and lag <= window_days
            eligible += in_cohort
            within_window += matched
            if matched:
                matched_paid_keys[(*key, dates[i])] += 1
                # The dates are distinct, so a second row here is a second candidate date.
                denials_with_multiple_paid_dates += (i + 1 < len(dates)
                                                      and (dates[i + 1] - d).days <= window_days)
                for horizon in cumulative:
                    cumulative[horizon] += lag <= horizon
            for cohort, cohort_key in ((window_by_reason, reason), (window_by_month, d.strftime("%Y-%m")),
                                       (window_by_plan, plan)):
                counts = cohort.setdefault(cohort_key, [0, 0, 0])
                counts[0] += in_cohort
                counts[1] += not in_cohort
                counts[2] += matched
            if lag is not None:
                bucket = "1-7" if lag <= 7 else "8-30" if lag <= 30 else "31-90" if lag <= 90 else "91+"
                buckets[bucket] += 1
            hit_total += hit
            c = by_reason.setdefault(reason, [0, 0])
            c[0] += 1
            c[1] += hit
        def render_cohort(label, key, counts):
            eligible, recent, matches = counts
            return {label: key, "eligible_denials": eligible, "excluded_recent_denials": recent,
                    "with_later_paid_within_window": matches,
                    "share": round(matches / eligible, 4) if eligible else None}

        def with_interval(row, z=1.96):
            """Add a 95% Wilson interval to the match share; None without a denominator."""
            total, hits = row["eligible_denials"], row["with_later_paid_within_window"]
            row["low"] = row["high"] = None
            if total:
                p = hits / total
                denom = 1 + z * z / total
                centre = (p + z * z / (2 * total)) / denom
                half = z * math.sqrt(p * (1 - p) / total + z * z / (4 * total * total)) / denom
                row["low"], row["high"] = round(max(0.0, centre - half), 4), round(min(1.0, centre + half), 4)
            return row

        n = len(denied)
        return {"denied_claims": n, "with_later_paid": hit_total,
                "nearest_later_paid_lag_days": buckets, "skipped_paid_or_denied_rows": skipped,
                "share": round(hit_total / n, 4) if n else 0.0,
                "fixed_window": {"days": window_days,
                                 "latest_stored_service_date": latest.isoformat() if latest else None,
                                 "eligible_denials": eligible,
                                 "excluded_recent_denials": n - eligible,
                                 "with_later_paid_within_window": within_window,
                                 "share": round(within_window / eligible, 4) if eligible else None},
                "fixed_window_cumulative": [{"days": horizon, "eligible_denials": eligible,
                                             "matches": matches,
                                             "share": round(matches / eligible, 4) if eligible else None}
                                            for horizon, matches in cumulative.items()],
                "fixed_window_match_reuse": {
                    "denials_with_multiple_candidate_paid_dates": denials_with_multiple_paid_dates,
                    "distinct_paid_member_procedure_dates": len(matched_paid_keys),
                    "paid_member_procedure_dates_matching_multiple_denials": sum(n > 1 for n in matched_paid_keys.values()),
                    "denials_sharing_a_paid_member_procedure_date": sum(n for n in matched_paid_keys.values() if n > 1),
                },
                "fixed_window_by_reason": [render_cohort("reason", reason, counts)
                                           for reason, counts in sorted(window_by_reason.items(),
                                                                        key=lambda item: (-item[1][0], item[0]))],
                "fixed_window_by_service_month": [render_cohort("month", month, counts)
                                                   for month, counts in sorted(window_by_month.items())],
                "fixed_window_by_plan": [with_interval(render_cohort("plan", plan, counts))
                                         for plan, counts in sorted(window_by_plan.items())],
                "by_reason": [{"reason": k, "denied": v[0], "with_later_paid": v[1],
                               "share": round(v[1] / v[0], 4)}
                              for k, v in sorted(by_reason.items(), key=lambda kv: (-kv[1][0], kv[0])) if v[0] >= 20]}

    def first_claim_denial(self) -> dict:
        """Compare denials on a member's first stored claim with the rest.

        Use earliest valid service date and then claim ID for ties. Count tied
        first dates separately: ID order cannot establish within-day chronology.
        Also compare all claims on each member's earliest date to claims on
        strictly later dates, without assigning order inside a day.
        The non-duplicate comparison changes the numerator only. Rates are
        unavailable without a denominator. Synthetic diagnostic, not a finding.
        """
        by_member: dict[str, list] = {}
        skipped = 0
        for r in self.load_store().values():
            try:
                d = parse_service_date(r["service_date"])
            except ValueError:
                skipped += 1
                continue
            member = (r["member_id"] or "").strip()
            if not member:
                skipped += 1
                continue
            by_member.setdefault(member, []).append(
                (d, r["claim_id"], r["status"] == "denied", r["denial_reason"] == "duplicate claim"))
        ordered = [sorted(rows) for rows in by_member.values()]
        same_day = [sum(row[0] == rows[0][0] for row in rows) - 1 for rows in ordered]

        def compare(skip_duplicates: bool) -> tuple:
            fn = fd = ln = ld = 0
            for rows in ordered:
                flags = [bool(x[2] and not (skip_duplicates and x[3])) for x in rows]
                fn += 1
                fd += flags[0]
                ln += len(rows) - 1
                ld += sum(flags[1:])
            out = {"first_denied": fd, "later_denied": ld,
                   "first_rate": round(fd / fn, 4) if fn else None,
                   "later_rate": round(ld / ln, 4) if ln else None, "p_value": None}
            if fn and ln and 0 < fd + ld < fn + ln:
                pool = (fd + ld) / (fn + ln)
                z = (fd / fn - ld / ln) / math.sqrt(pool * (1 - pool) * (1 / fn + 1 / ln))
                out["p_value"] = round(math.erfc(abs(z) / math.sqrt(2)), 4)
            return out, fn, ln

        all_, fn, ln = compare(False)
        excl, _, _ = compare(True)
        first_dates, later_dates = [0, 0, 0], [0, 0, 0]
        for rows in ordered:
            for day, _, denied, duplicate in rows:
                counts = first_dates if day == rows[0][0] else later_dates
                counts[0] += 1
                counts[1] += denied
                counts[2] += denied and not duplicate

        def date_group(counts):
            total, denied, excluding = counts
            return {"claims": total, "denied": denied,
                    "denial_rate": round(denied / total, 4) if total else None,
                    "denied_excluding_duplicate_claim_denials": excluding,
                    "denial_rate_excluding_duplicate_claim_denials": round(excluding / total, 4) if total else None}

        return {"first_claims": fn, "later_claims": ln,
                "by_service_date": {"earliest_date": date_group(first_dates),
                                    "strictly_later_dates": date_group(later_dates)},
                "members_with_first_date_ties": sum(n > 0 for n in same_day),
                "later_claims_on_first_date": sum(same_day), "skipped_rows": skipped,
                "all_denials": all_, "excluding_duplicate_claim_denials": excl}

    def same_day_claims(self) -> dict:
        """Member-days (one member, one service date) with two or more claims
        against member-days with one: counts, the share of claims that sit on
        multi-claim days, and the denial rate on each side with a two-sided
        two-proportion z-test p-value. A second block leaves out denials with
        the reason "duplicate claim" from the numerator only. The denominator
        and original member-day groups are fixed. Empty groups have no rate.
        Rows with an unparseable service date or blank member are skipped
        (skipped_rows). Same-day claims can be legitimate (several services in
        one visit), so a gap is a prompt to look, not a finding. Synthetic
        data."""
        days: dict[tuple, list] = {}
        skipped = 0
        for r in self.load_store().values():
            m = (r["member_id"] or "").strip()
            try:
                d = parse_service_date(r["service_date"])
            except ValueError:
                skipped += 1
                continue
            if not m:
                skipped += 1
                continue
            days.setdefault((m, d), []).append((r["status"] == "denied", r["denial_reason"] == "duplicate claim"))

        def compare(skip_dups: bool) -> dict:
            sn = sd = mn = md = 0
            for rows in days.values():
                flags = [bool(x[0] and not (skip_dups and x[1])) for x in rows]
                if len(rows) == 1:
                    sn += 1
                    sd += flags[0]
                else:
                    mn += len(rows)
                    md += sum(flags)
            out = {"single_claims": sn, "multi_claims": mn, "single_denied": sd, "multi_denied": md,
                   "single_rate": round(sd / sn, 4) if sn else None,
                   "multi_rate": round(md / mn, 4) if mn else None, "p_value": None}
            if sn and mn and 0 < sd + md < sn + mn:
                pool = (sd + md) / (sn + mn)
                z = (sd / sn - md / mn) / math.sqrt(pool * (1 - pool) * (1 / sn + 1 / mn))
                out["p_value"] = round(math.erfc(abs(z) / math.sqrt(2)), 4)
            return out

        multi_days = [v for v in days.values() if len(v) > 1]
        total = sum(len(v) for v in days.values())
        multi_claims = sum(len(v) for v in multi_days)
        return {"member_days": len(days), "multi_claim_days": len(multi_days),
                "claims": total, "claims_on_multi_claim_days": multi_claims,
                "multi_claim_share_of_claims": round(multi_claims / total, 4) if total else 0.0,
                "max_claims_one_day": max((len(v) for v in days.values()), default=0),
                "all_denials": compare(False), "excluding_duplicate_claim_denials": compare(True),
                "skipped_rows": skipped}

    def zero_discount_claims(self, min_claims: int = 30) -> dict:
        """Share of non-denied claims where the allowed amount equals the billed
        amount (no contractual discount) and where paid equals allowed (no
        member cost share), overall and per plan (plans under min_claims are
        skipped). Amounts are compared to the cent. Real contracts often
        discount most claims, so a high share can point at fee-schedule or feed
        gaps, but it can also be a normal capitated or self-pay line; this is a
        review prompt, not a finding. Claims with a blank or non-numeric amount
        are skipped. Synthetic data."""
        def cents(v):
            try:
                return round(float(v) * 100)
            except (TypeError, ValueError):
                return None
        tot = {"claims": 0, "no_discount": 0, "no_cost_share": 0}
        by: dict[str, dict] = {}
        for r in self.load_store().values():
            if r["status"] == "denied":
                continue
            b, al, pd_ = cents(r["billed_amount"]), cents(r["allowed_amount"]), cents(r["paid_amount"])
            if None in (b, al, pd_):
                continue
            for t in (tot, by.setdefault(r["plan_type"] or "Unknown", {"claims": 0, "no_discount": 0, "no_cost_share": 0})):
                t["claims"] += 1
                t["no_discount"] += al == b
                t["no_cost_share"] += pd_ == al
        def row(t):
            n = t["claims"]
            return {**t, "no_discount_share": round(t["no_discount"] / n, 4) if n else 0.0,
                    "no_cost_share_share": round(t["no_cost_share"] / n, 4) if n else 0.0}
        return {"overall": row(tot),
                "plans": [{"plan": k, **row(v)} for k, v in sorted(by.items()) if v["claims"] >= min_claims]}

    def round_amount_claims(self, min_claims: int = 30) -> dict:
        """Share of claims (all statuses) whose billed amount is a whole-dollar
        figure, overall and per plan (plans under min_claims skipped). With
        amounts held to cents, about 1% of random values land on whole
        dollars, so a much higher share can point at manual entry, estimates
        or a rounding step in a feed; a review prompt, not a finding. Rows
        with a blank or non-numeric billed amount are skipped. Synthetic data."""
        tot = {"claims": 0, "whole_dollar": 0}
        by: dict[str, dict] = {}
        for r in self.load_store().values():
            try:
                c = round(float(r["billed_amount"]) * 100)
            except (TypeError, ValueError):
                continue
            for t in (tot, by.setdefault(r["plan_type"] or "Unknown", {"claims": 0, "whole_dollar": 0})):
                t["claims"] += 1
                t["whole_dollar"] += c % 100 == 0
        def row(t):
            n = t["claims"]
            return {**t, "share": round(t["whole_dollar"] / n, 4) if n else 0.0}
        return {"overall": row(tot),
                "plans": [{"plan": k, **row(v)} for k, v in sorted(by.items()) if v["claims"] >= min_claims]}

    def member_attribute_conflicts(self) -> dict:
        """Members whose claims carry more than one plan type or more than one
        age band. A member normally has one of each over a short window, so
        conflicts point at an ID collision, a plan change or a feed that
        assigns attributes per claim; a review prompt, not a finding. Blank
        values are ignored. Synthetic data."""
        plans: dict[str, set] = {}
        ages: dict[str, set] = {}
        for r in self.load_store().values():
            m = r["member_id"]
            if not m:
                continue
            ps = plans.setdefault(m, set())
            as_ = ages.setdefault(m, set())
            if r["plan_type"]:
                ps.add(r["plan_type"])
            if r["age_band"]:
                as_.add(r["age_band"])
        n = len(plans)
        multi_plan = sum(len(v) > 1 for v in plans.values())
        multi_age = sum(len(v) > 1 for v in ages.values())
        either = sum(len(plans[m]) > 1 or len(ages[m]) > 1 for m in plans)
        def sh(x):
            return round(x / n, 4) if n else 0.0
        return {"members": n, "multi_plan": multi_plan, "multi_plan_share": sh(multi_plan),
                "multi_age_band": multi_age, "multi_age_band_share": sh(multi_age),
                "either": either, "either_share": sh(either)}

    def denial_by_billed_quartile(self, min_claims: int = 30) -> dict:
        """Denial rate by billed-amount quartile, using cut points from all claims
        with a numeric billed amount (nearest-rank 25th, 50th and 75th
        percentiles). Claims at a cut point fall in the lower quartile.
        Quartiles under min_claims claims get no rate. Descriptive: billed
        amount is tied to procedure mix, so a gap here is a prompt to look at
        procedures, not evidence that size drives denials. Rows with a blank or
        non-numeric billed amount are skipped. Synthetic data."""
        import math
        pts = []
        for r in self.load_store().values():
            try:
                b = float(r["billed_amount"])
            except (TypeError, ValueError):
                continue
            if math.isfinite(b):
                pts.append((b, r["status"] == "denied"))
        n = len(pts)
        if n == 0:
            return {"claims": 0, "cut_points": [], "quartiles": []}
        vals = sorted(b for b, _ in pts)
        cuts = [vals[max(0, math.ceil(q * n) - 1)] for q in (0.25, 0.5, 0.75)]
        agg = [[0, 0] for _ in range(4)]
        for b, den in pts:
            i = sum(b > c for c in cuts)
            agg[i][0] += 1
            agg[i][1] += den
        names = ["Q1 (lowest)", "Q2", "Q3", "Q4 (highest)"]
        return {"claims": n, "cut_points": cuts,
                "quartiles": [{"quartile": names[i], "claims": c, "denied": d,
                               "denial_rate": round(d / c, 4) if c >= min_claims else None}
                              for i, (c, d) in enumerate(agg)]}

    def claim_sequence_gaps(self, top: int = 5) -> dict:
        """Per batch, how many claim numbers inside the batch's own range are
        absent from the store. Claim IDs shaped CLM-<run>-<sequence> or
        CLM-<run>-B<nn>-<sequence> are grouped by run (and batch number); the range runs from the lowest to the highest
        sequence seen. A gap can mean a row was rejected at ingest or removed,
        or a feed dropped records, so treat it as a completeness prompt, not
        proof of loss. A batch's missing tail beyond its highest sequence is
        invisible here. IDs that do not match the shape are counted
        separately. Synthetic data."""
        import re
        rx = re.compile(r"^CLM-(\d+)(?:-(B\d+))?-(\d+)$")
        seqs: dict[str, set] = {}
        other = 0
        for cid in self.load_store():
            m = rx.match(cid)
            if not m:
                other += 1
                continue
            seqs.setdefault(m.group(1) + ("-" + m.group(2) if m.group(2) else ""), set()).add(int(m.group(3)))
        rows = []
        for b, v in seqs.items():
            span = max(v) - min(v) + 1
            rows.append({"batch": b, "claims": len(v), "range": span, "missing": span - len(v),
                         "missing_share": round((span - len(v)) / span, 4)})
        rows.sort(key=lambda r: (-r["missing"], r["batch"]))
        tot_range = sum(r["range"] for r in rows)
        tot_missing = sum(r["missing"] for r in rows)
        return {"batches": len(rows), "unmatched_ids": other, "range_total": tot_range, "missing_total": tot_missing,
                "missing_share": round(tot_missing / tot_range, 4) if tot_range else 0.0, "worst": rows[:top]}

    def diagnosis_letter_summary(self, min_claims: int = 30) -> dict:
        """Claims grouped by the first letter of the diagnosis code (an
        ICD-10-style code starts with a letter that roughly marks a chapter,
        for example I for circulatory and E for endocrine). Per letter: claims,
        denial rate, and average paid among non-denied claims. Letters under
        min_claims claims are left out (counted in skipped_letters). The codes
        in this repo are illustrative, a letter is a coarse grouping and not a
        clinical category, and a rate gap is a prompt to look, not a finding.
        Blank diagnosis codes are counted separately. Synthetic data."""
        agg: dict[str, list] = {}
        blank = 0
        for r in self.load_store().values():
            dx = (r["diagnosis_code"] or "").strip().upper()
            if not dx:
                blank += 1
                continue
            a = agg.setdefault(dx[0], [0, 0, 0, 0.0])
            a[0] += 1
            if r["status"] == "denied":
                a[1] += 1
            else:
                try:
                    a[2] += 1
                    a[3] += float(r["paid_amount"])
                except (TypeError, ValueError):
                    a[2] -= 1
        rows = [{"letter": k, "claims": a[0], "denial_rate": round(a[1] / a[0], 4),
                 "avg_paid_non_denied": round(a[3] / a[2], 2) if a[2] else None}
                for k, a in agg.items() if a[0] >= min_claims]
        rows.sort(key=lambda r: (-r["claims"], r["letter"]))
        return {"letters": rows, "skipped_letters": sum(a[0] < min_claims for a in agg.values()), "blank_codes": blank}

    def code_concentration(self, top: int = 5) -> dict:
        """How concentrated claims and billed dollars are across procedure
        codes: distinct codes, the top codes by claim count with their share of
        claims and of billed dollars, and the Herfindahl index of claim shares
        (1/codes for an even spread, 1.0 for a single code). A very high index
        in a real feed can mean a coding default or a narrow book of business;
        here it mostly reflects the generator's short code list, so it is a
        template, not a finding. Blank codes are counted separately and
        blank or non-numeric billed amounts add nothing to dollar shares.
        Synthetic data."""
        counts: dict[str, int] = {}
        dollars: dict[str, float] = {}
        blank = 0
        for r in self.load_store().values():
            c = (r["procedure_code"] or "").strip()
            if not c:
                blank += 1
                continue
            counts[c] = counts.get(c, 0) + 1
            try:
                dollars[c] = dollars.get(c, 0.0) + float(r["billed_amount"])
            except (TypeError, ValueError):
                pass
        n = sum(counts.values())
        td = sum(dollars.values())
        rows = sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))[:top]
        return {"claims": n, "codes": len(counts), "blank_codes": blank,
                "herfindahl": round(sum((v / n) ** 2 for v in counts.values()), 4) if n else 0.0,
                "top": [{"code": c, "claims": v, "claim_share": round(v / n, 4),
                         "billed_share": round(dollars.get(c, 0.0) / td, 4) if td else 0.0} for c, v in rows]}

    def member_service_spans(self) -> dict:
        """Per member, days between first and last service date in the store:
        bucketed distribution (single day, 1-30, 31-90, 91-180, 181+), median
        and max. Every span is censored by the store window: a member's first
        claim here may not be their first claim ever, and the newest members
        have had little time to span, so short spans dominate by construction.
        Single-day members are split by one claim vs multiple claims that day.
        Claims with invalid service dates or blank member IDs are counted separately."""
        import statistics
        first: dict[str, dt.date] = {}
        last: dict[str, dt.date] = {}
        volume: Counter = Counter()
        skipped_rows = 0
        for r in self.load_store().values():
            try:
                d = parse_service_date(r["service_date"])
            except ValueError:
                skipped_rows += 1
                continue
            m = (r["member_id"] or "").strip()
            if not m:
                skipped_rows += 1
                continue
            volume[m] += 1
            if m not in first or d < first[m]:
                first[m] = d
            if m not in last or d > last[m]:
                last[m] = d
        spans = [(last[m] - first[m]).days for m in first]
        single_claim = sum(n == 1 for n in volume.values())
        single_day_counts = {"single_claim": single_claim,
                             "multiple_same_day_claims": spans.count(0) - single_claim}
        coverage = {"skipped_rows": skipped_rows, "single_day": single_day_counts}
        if not spans:
            return {"members": 0, "buckets": [], **coverage}
        bands = [("single day", lambda s: s == 0), ("1-30 days", lambda s: 1 <= s <= 30),
                 ("31-90 days", lambda s: 31 <= s <= 90), ("91-180 days", lambda s: 91 <= s <= 180),
                 ("181+ days", lambda s: s >= 181)]
        total = len(spans)
        return {"members": total, **coverage, "median_span_days": statistics.median(spans), "max_span_days": max(spans),
                "buckets": [{"span": name, "members": sum(1 for s in spans if pred(s)),
                             "share": round(sum(1 for s in spans if pred(s)) / total, 4)}
                            for name, pred in bands]}

    def billed_outliers(self, min_claims: int = 30, top: int = 5) -> list[dict]:
        """Claims whose billed amount sits furthest above their procedure's
        median, as a ratio to that median (procedures under min_claims claims
        skipped). A payment-integrity review queue, not a finding. The generator
        draws billed amounts uniformly inside a per-procedure range, so ratios
        stay bounded and no true outliers are expected; the view is a template
        for real data."""
        import statistics
        by_proc: dict[str, list[dict]] = {}
        for r in self.load_store().values():
            by_proc.setdefault(r["procedure_code"], []).append(r)
        out = []
        for code, rows in by_proc.items():
            if len(rows) < min_claims:
                continue
            med = statistics.median(float(r["billed_amount"]) for r in rows)
            if med <= 0:
                continue
            for r in rows:
                out.append({"claim_id": r["claim_id"], "procedure": code, "billed": float(r["billed_amount"]),
                            "procedure_median": round(med, 2), "ratio": round(float(r["billed_amount"]) / med, 2)})
        return sorted(out, key=lambda x: (-x["ratio"], x["claim_id"]))[:top]

    def potential_duplicates(self) -> list[dict]:
        """Groups of claims with the same member, procedure and service date.

        A classic payment-integrity screen: same service billed more than
        once under different claim ids. Informational (a review queue, not a
        quality failure) - repeat services can be legitimate. Synthetic data.
        """
        groups: dict[tuple, list[dict]] = {}
        for row in self.load_store().values():
            key = (row["member_id"], row["procedure_code"], row["service_date"])
            groups.setdefault(key, []).append(row)
        out = []
        for (member, code, day), rows in groups.items():
            if len(rows) > 1:
                out.append({"member_id": member, "procedure_code": code,
                            "service_date": day,
                            "claim_ids": sorted(r["claim_id"] for r in rows),
                            "paid": round(sum(float(r["paid_amount"] or 0) for r in rows), 2)})
        return sorted(out, key=lambda g: (-g["paid"], g["member_id"], g["service_date"]))

    def duplicate_review_queue(self) -> list[dict]:
        """One row per member/procedure/date key that has a "duplicate claim"
        denial and no paid amount on any claim. Highest duplicate-denied billed
        dollars first. Same screen as the report counts in duplicate_leakage;
        a list to check, not a finding that a denial was wrong."""
        groups: dict[tuple, list[dict]] = {}
        for row in self.load_store().values():
            groups.setdefault((row["member_id"], row["procedure_code"], row["service_date"]), []).append(row)
        out = []
        for (member, procedure, date), rows in groups.items():
            dup = [r for r in rows if r["status"] == "denied" and r["denial_reason"] == "duplicate claim"]
            if not dup or any(float(r["paid_amount"] or 0) > 0 for r in rows):
                continue
            out.append({"member_id": member, "procedure_code": procedure, "service_date": date,
                        "duplicate_denied_billed": round(math.fsum(float(r["billed_amount"] or 0) for r in dup), 2),
                        "claims": [{"claim_id": r["claim_id"], "status": r["status"],
                                    "denial_reason": r["denial_reason"],
                                    "billed_amount": round(float(r["billed_amount"] or 0), 2)}
                                   for r in sorted(rows, key=lambda r: r["claim_id"])]})
        return sorted(out, key=lambda g: (-g["duplicate_denied_billed"], g["member_id"], g["procedure_code"],
                                          g["service_date"]))

    @staticmethod
    def _billed_match(claim: dict, earlier: list[dict]) -> str:
        if not earlier:
            return ""
        same = [e for e in earlier if round(float(e["billed_amount"] or 0), 2) == round(float(claim["billed_amount"] or 0), 2)]
        if not same:
            return "different billed"
        if any(e.get("diagnosis_code") == claim.get("diagnosis_code") for e in same):
            return "same billed and diagnosis"
        return "same billed only"

    def duplicate_paid_queue(self) -> list[dict]:
        """One row per later claim that paid on a repeated member/procedure/date
        key: the claims counted as leaked_claims in duplicate_leakage, listed
        with the group's first claim (lowest claim_id) beside each.
        earlier_claim_paid says whether any lower claim_id on the key has a
        paid amount; when False this is the key's first payment here, not a
        second one. billed_match compares the claim with the earlier paid claims:
        "same billed and diagnosis", "same billed only", "different billed", or
        "" when no earlier claim paid. A matching billed amount is a stronger
        reason to look first, not proof. Largest paid first. A list to check, not a confirmed overpayment."""
        groups: dict[tuple, list[dict]] = {}
        for row in self.load_store().values():
            groups.setdefault((row["member_id"], row["procedure_code"], row["service_date"]), []).append(row)
        out = []
        for (member, procedure, date), rows in groups.items():
            first, *later = sorted(rows, key=lambda r: r["claim_id"])
            earlier = [first] if float(first["paid_amount"] or 0) > 0 else []
            for r in later:
                paid = float(r["paid_amount"] or 0)
                before = list(earlier)
                if paid > 0:
                    earlier.append(r)
                if paid <= 0 or (r["status"] == "denied" and r["denial_reason"] == "duplicate claim"):
                    continue
                out.append({"member_id": member, "procedure_code": procedure, "service_date": date,
                            "claim_id": r["claim_id"], "status": r["status"],
                            "paid_amount": round(float(r["paid_amount"]), 2),
                            "first_claim_id": first["claim_id"], "first_status": first["status"],
                            "first_paid_amount": round(float(first["paid_amount"] or 0), 2),
                            "earlier_claim_paid": bool(before), "billed_match": self._billed_match(r, before)})
        return sorted(out, key=lambda c: (-c["paid_amount"], c["claim_id"]))

    def duplicate_leakage(self) -> dict:
        """Payment-integrity view of same member/procedure/date groups. In each
        group the first claim by claim_id is treated as the original; later
        claims that still paid are potential leakage (dollars to review), and
        later claims denied as "duplicate claim" are catches. Also counts
        leaked_by_procedure splits the later paid claims and dollars by procedure
        code (largest dollars first). Also counts
        claims denied as "duplicate claim" that have no matching sibling at all
        (denials the data cannot support). Separately counts duplicate denials
        in groups where no stored claim has any paid amount, so there is no
        paid original to point to, whatever claim_id order says. A review queue, not proof: repeat
        services can be legitimate, and this synthetic data is random."""
        groups: dict[tuple, list[dict]] = {}
        for row in self.load_store().values():
            groups.setdefault((row["member_id"], row["procedure_code"], row["service_date"]), []).append(row)
        out = {"groups": 0, "later_claims": 0, "caught": 0, "leaked_claims": 0, "leaked_paid": 0.0,
               "unsupported_duplicate_denials": 0,
               "duplicate_denials_nothing_paid": 0, "nothing_paid_groups": 0, "nothing_paid_billed": 0.0, "nothing_paid_by_other_claim": {}}
        by_proc: dict[str, list] = {}
        for rows in groups.values():
            rows.sort(key=lambda r: r["claim_id"])
            dup_denied = [r for r in rows if r["status"] == "denied" and r["denial_reason"] == "duplicate claim"]
            if dup_denied and not any(float(r["paid_amount"] or 0) > 0 for r in rows):
                out["nothing_paid_groups"] += 1
                others = [r for r in rows if r not in dup_denied]
                reasons = sorted({r["denial_reason"] or "denied, no reason" for r in others if r["status"] == "denied"})
                if not others:
                    label = "no other claim"
                elif any(r["status"] != "denied" for r in others):
                    label = "includes a claim that was not denied"
                else:
                    label = " + ".join(reasons)
                out["nothing_paid_by_other_claim"][label] = out["nothing_paid_by_other_claim"].get(label, 0) + 1
                out["duplicate_denials_nothing_paid"] += len(dup_denied)
                out["nothing_paid_billed"] += math.fsum(float(r["billed_amount"] or 0) for r in dup_denied)
            if len(rows) == 1:
                r = rows[0]
                out["unsupported_duplicate_denials"] += (
                    r["status"] == "denied" and r["denial_reason"] == "duplicate claim")
                continue
            out["groups"] += 1
            for r in rows[1:]:
                out["later_claims"] += 1
                if r["status"] == "denied" and r["denial_reason"] == "duplicate claim":
                    out["caught"] += 1
                elif float(r["paid_amount"] or 0) > 0:
                    out["leaked_claims"] += 1
                    out["leaked_paid"] += float(r["paid_amount"])
                    by_proc.setdefault(r["procedure_code"], []).append(float(r["paid_amount"]))
        out["leaked_paid"] = round(out["leaked_paid"], 2)
        queue = self.duplicate_paid_queue()
        firsts = [c["paid_amount"] for c in queue if not c["earlier_claim_paid"]]
        out["leaked_without_earlier_paid"] = {"claims": len(firsts), "paid": round(math.fsum(firsts), 2)}
        matches: dict[str, list] = {}
        for c in queue:
            if c["billed_match"]:
                matches.setdefault(c["billed_match"], []).append(c["paid_amount"])
        out["leaked_by_billed_match"] = [
            {"match": label, "claims": len(matches[label]), "paid": round(math.fsum(matches[label]), 2)}
            for label in ("same billed and diagnosis", "same billed only", "different billed") if label in matches]
        out["leaked_by_procedure"] = sorted(
            ({"procedure": code, "claims": len(paid), "paid": round(math.fsum(paid), 2)}
             for code, paid in by_proc.items()), key=lambda p: (-p["paid"], p["procedure"]))
        out["nothing_paid_billed"] = round(out["nothing_paid_billed"], 2)
        return out

    def monthly_trend(self) -> list[dict]:
        """Compare each month only with its immediately preceding calendar month.

        Missing months are not assumed to have zero claims. The first month
        and months after a gap have no comparable base. Synthetic data.
        """
        def pct(cur, old):
            return round((cur - old) / old, 4) if old else None

        def index(label):
            year, month = map(int, label.split("-"))
            return year * 12 + month

        out = []
        prev = None
        for m in self.monthly_financials():
            if m["month"] == INVALID_SERVICE_MONTH:
                continue
            adjacent = prev is not None and index(m["month"]) - index(prev["month"]) == 1
            out.append({
                "month": m["month"],
                "claims_change": pct(m["claims"], prev["claims"]) if adjacent else None,
                "paid_change": pct(m["paid"], prev["paid"]) if adjacent else None,
                "denial_rate_pp": round((m["denied"] / m["claims"] - prev["denied"] / prev["claims"]) * 100, 2)
                if adjacent else None,
            })
            prev = m
        return out
