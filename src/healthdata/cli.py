"""Small query CLI over the synthetic claims store.

  python scripts/query.py claim CLM-61117-B01-000003
  python scripts/query.py member MBR-0076
  python scripts/query.py plan PPO
  python scripts/query.py procedure 99213
  python scripts/query.py diagnosis I10
  python scripts/query.py batches      # claims per ingest batch
  python scripts/query.py roundcheck   # verify exact claim IDs for the batch named in the log
  python scripts/query.py summary      # store totals at a glance
  python scripts/query.py months       # claims per service month
  python scripts/query.py bands        # claim-size bands (billed amount)
  python scripts/query.py origins      # claims per data-origin tag (generated, regenerated, repaired)
  python scripts/query.py reconcile    # views vs store (exit 2 if one disagrees)
  python scripts/query.py gates        # run every quality gate (exit 2 if any fails)
  python scripts/query.py stats        # billed percentiles and plan/age-band independence tests
  python scripts/query.py costshare    # allowed, paid and member share by plan and age band (non-denied claims)
  python scripts/query.py waterfall    # billed -> allowed -> paid dollar waterfall
  python scripts/query.py stopwatch [--attachment 50000] [--share 0.5] [--csv]   # members above or approaching an attachment in the reporting service year
  python scripts/query.py oopscreen [--limits 3000,6000,9000]   # member cost share per service year against hypothetical out-of-pocket limits
  python scripts/query.py oopshift [--limits ...] [--attachments 25000,50000]   # stop-loss counts if the plan absorbed cost share above an out-of-pocket limit (synthetic what-if)
  python scripts/query.py oopplans [--limit 6000]   # members above a hypothetical out-of-pocket limit by plan type (synthetic)
  python scripts/query.py oopmonths [--limit 6000]   # members newly above a hypothetical out-of-pocket limit per service month (synthetic)
  python scripts/query.py oopwatch [--limit 6000] [--share 0.8] [--csv]   # members close to, not above, a hypothetical out-of-pocket limit (synthetic)
  python scripts/query.py serviceyears [--csv]   # totals per service calendar year, marking years later batches can still add to
  python scripts/query.py denialaging [--as-of YYYY-MM-DD] [--csv]   # denied claims by reason and days since service (no denial date is stored)
  python scripts/query.py edfrequent [--min 3] [--days 365] [--csv]   # members with repeat 99285 emergency visit dates in a rolling window (synthetic)
  python scripts/query.py stoploss [--attachment 10000]   # illustrative excess-of-loss view
  python scripts/query.py appealscenario [--rates 0.05,0.1] [--exclude REASON]   # hypothetical review-queue sizing
  python scripts/query.py profile      # column profile: blanks, distinct values, numeric range
  python scripts/query.py memberconc   # top-decile member share of paid dollars and Gini
  python scripts/query.py weekday      # claims, denials and denial rate by service weekday
  python scripts/query.py ratespread   # allowed-amount spread across plans, per procedure
  python scripts/query.py dxintervals  # denial rate with 95% interval per diagnosis code
  python scripts/query.py pairs        # procedure x diagnosis pairs: denial rate with 95% interval, flags vs the chance baseline
  python scripts/query.py pam          # paid per active member by service month (not true PMPM)
  python scripts/query.py reasonmix     # does the denial-reason mix differ by plan? (chi-square, Cramer V)
  python scripts/query.py batchdrift    # is the denial rate steady across ingest batches? (chi-square)
  python scripts/query.py trendtest     # is the denial rate drifting across service months? (Cochran-Armitage)
  python scripts/query.py originrates [--exact]  # (--exact: per exact origin tag)  # denial rate by data-origin family with 95% intervals and a difference test
  python scripts/query.py originmix     # per service month: claims and denial rate by data-origin family
  python scripts/query.py repeatdenials # members with repeat denials vs independent expectation
  python scripts/query.py pareto       # procedure codes holding the most denied billed dollars
  python scripts/query.py denialmatrix # denial rate by plan x age band (thin cells hidden)
  python scripts/query.py utilization  # claims per member: buckets, median, top-decile claim share
  python scripts/query.py dxbreadth    # members by distinct-diagnosis-code breadth: shares, denial rate, paid per member
  python scripts/query.py memberspan   # per-member first-to-last service date span: bucketed distribution (censored by the store window)
  python scripts/query.py codemix      # diagnosis mix per top procedure code: top codes, shares, concentration
  python scripts/query.py repeatvisits # members with the same procedure on distinct service dates (repeat services, not same-day duplicates)
  python scripts/query.py denialfollowup # denied claims with a later paid claim for the same member and procedure, by nearest lag
  python scripts/query.py firstclaim    # denial rate on a member's first claim in the store vs later claims, with a z-test
  python scripts/query.py codeconc        # procedure code concentration: top codes and the Herfindahl index
  python scripts/query.py costspread      # spread (p10, p50, p90, mean) of per-claim member cost share by plan
  python scripts/query.py dxletter        # claims, denial rate and average paid by first letter of the diagnosis code
  python scripts/query.py claimconc       # share of paid dollars held by the top 1%, 5% and 10% of paid claims
  python scripts/query.py arrivals        # per service month: active, new (first seen in the store) and returning members
  python scripts/query.py sameday         # member-days with 2+ claims: share of claims and denial rate vs single-claim days, with a z-test
  python scripts/query.py ageintervals    # denial rate per age band with a 95% Wilson interval and a flag vs the overall rate
  python scripts/query.py reasonage       # does the denial-reason mix differ by age band? chi-square + Cramer V
  python scripts/query.py reasonproc      # does the denial-reason mix differ by procedure code? chi-square + Cramer V
  python scripts/query.py costproc        # network discount, member cost share and average allowed per procedure code (non-denied claims)
  python scripts/query.py planintervals   # denial rate per plan with a 95% Wilson interval and a flag vs the overall rate
  python scripts/query.py procintervals   # denial rate per procedure code (30+ claims) with a 95% Wilson interval and a flag vs the overall rate
  python scripts/query.py seqgaps         # claim numbers missing inside each batch's range
  python scripts/query.py billedquartile  # denial rate by billed-amount quartile
  python scripts/query.py memberconflicts # members with more than one plan type or age band
  python scripts/query.py roundamount   # share of claims with whole-dollar billed amounts, overall and by plan
  python scripts/query.py zerodiscount  # non-denied claims with allowed = billed, and paid = allowed, overall and by plan
  python scripts/query.py gaps         # days with no claims between first and last service date
  python scripts/query.py denialqueue [--reason TEXT] [--limit N] [--csv]   # denied claims for one reason, largest billed first (limit 0 = all)
  python scripts/query.py dupqueue     # unpaid service keys with a duplicate-claim denial, claim IDs included (--csv for a spreadsheet)
  python scripts/query.py duppaid      # later claims that paid on a repeated member/procedure/date, with the first claim (--csv)
  python scripts/query.py denials      # denial categories and denied dollars by plan

Read-only. All data is synthetic.
"""
from __future__ import annotations

import argparse
from datetime import date
import csv
import json
import sys
from pathlib import Path

from .claims import DENIAL_REASONS
from .pipeline import Pipeline
from .report import still_filling_through


def lookup_claim(pipe: Pipeline, claim_id: str) -> dict | None:
    """Case-insensitive, like the plan and code lookups (it used to be exact-match only)."""
    store = pipe.load_store()
    key = claim_id.strip()
    if key in store:
        return store[key]
    return next((r for k, r in store.items() if k.lower() == key.lower()), None)


def member_summary(pipe: Pipeline, member_id: str) -> dict | None:
    rows = [r for r in pipe.load_store().values() if r["member_id"].lower() == member_id.strip().lower()]
    if not rows:
        return None
    return {
        "member_id": rows[0]["member_id"],
        "claims": len(rows),
        "denied": sum(r["status"] == "denied" for r in rows),
        "billed": round(sum(float(r["billed_amount"] or 0) for r in rows), 2),
        "paid": round(sum(float(r["paid_amount"] or 0) for r in rows), 2),
        "claim_ids": sorted(r["claim_id"] for r in rows),
    }


def plan_summary(pipe: Pipeline, plan: str) -> dict | None:
    for row in pipe.plan_performance():
        if row["plan"].lower() == plan.lower():
            return row
    return None


def _code_summary(pipe: Pipeline, field: str, code: str) -> dict | None:
    rows = [r for r in pipe.load_store().values() if (r[field] or "").lower() == code.lower()]
    if not rows:
        return None
    paid_rows = [r for r in rows if r["status"] != "denied"]
    reasons: dict[str, int] = {}
    for r in rows:
        if r["status"] == "denied":
            reasons[r["denial_reason"] or "unspecified"] = reasons.get(r["denial_reason"] or "unspecified", 0) + 1
    return {
        field: rows[0][field],
        "claims": len(rows),
        "denial_rate": round(sum(r["status"] == "denied" for r in rows) / len(rows), 4),
        "avg_billed": round(sum(float(r["billed_amount"] or 0) for r in rows) / len(rows), 2),
        "avg_paid_non_denied": round(sum(float(r["paid_amount"] or 0) for r in paid_rows) / len(paid_rows), 2)
        if paid_rows else 0.0,
        "denial_reasons": dict(sorted(reasons.items(), key=lambda kv: (-kv[1], kv[0]))),
    }


def procedure_summary(pipe: Pipeline, code: str) -> dict | None:
    """Per procedure code: volume, denial rate, average billed/paid and denial reasons."""
    return _code_summary(pipe, "procedure_code", code)


def diagnosis_summary(pipe: Pipeline, code: str) -> dict | None:
    """Same view keyed by diagnosis code. Illustrative codes, not authoritative."""
    return _code_summary(pipe, "diagnosis_code", code)


BATCH_MIX_NOTE = ("Service months are filled unevenly by ingest batches from different data origins (see `origins`, "
                  "`originmix`), and origins can have different base rates, so a monthly rate is descriptive and "
                  "does not show a time effect. Historical rows are preserved, not regenerated.")


def frequent_ed_members(rows, minimum: int = 3, days: int = 365) -> list[dict]:
    """Members with at least `minimum` distinct emergency-visit service dates
    (procedure 99285) inside any `days`-long window, most visits first. Every
    claim status counts, because a denied claim can still be a visit, and two
    claims on one date count once. A care-outreach screen on synthetic data,
    not a clinical or utilization-review finding."""
    visits: dict[str, set] = {}
    for r in rows:
        if r["procedure_code"] == "99285":
            visits.setdefault(r["member_id"], set()).add(date.fromisoformat(r["service_date"]))
    found = []
    for member, dates in visits.items():
        ordered = sorted(dates)
        best, start, end, left = 0, None, None, 0
        for right, day in enumerate(ordered):
            while (day - ordered[left]).days >= days:
                left += 1
            if right - left + 1 >= best:      # ties keep the most recent window
                best, start, end = right - left + 1, ordered[left], day
        if best >= minimum:
            found.append({"member_id": member, "visit_dates_in_window": best, "window_first": start.isoformat(),
                          "window_last": end.isoformat(), "visit_dates_in_store": len(ordered)})
    return sorted(found, key=lambda f: (-f["visit_dates_in_window"], f["member_id"]))


def service_year_summary(rows, as_of: date) -> list[dict]:
    """Totals per service calendar year. `can_still_gain_claims` is true while a
    later batch could still add a service date in that year, so such a year must
    not be compared with a closed one. Months with claims do not show a year is
    complete. Denial rate is denied claims over all claims."""
    years: dict[int, list[tuple[date, dict]]] = {}
    for r in rows:
        day = date.fromisoformat(r["service_date"])
        years.setdefault(day.year, []).append((day, r))
    out = []
    for year, group in sorted(years.items()):
        money = {k: round(sum(float(r[f"{k}_amount"] or 0) for _, r in group), 2) for k in ("billed", "allowed", "paid")}
        denied = sum(r["status"] == "denied" for _, r in group)
        out.append({"service_year": year, "claims": len(group), "members": len({r["member_id"] for _, r in group}),
                    **money, "denied_claims": denied, "denial_rate": round(denied / len(group), 4),
                    "months_with_claims": len({d.month for d, _ in group}),
                    "first_service_date": min(d for d, _ in group).isoformat(),
                    "latest_service_date": max(d for d, _ in group).isoformat(),
                    "can_still_gain_claims": still_filling_through(f"{year}-12", as_of) is not None})
    return out


AGING_BUCKETS = (("0-30", 30), ("31-60", 60), ("61-90", 90), ("91-180", 180), ("over 180", None))


def denial_aging(rows, as_of: date) -> list[dict]:
    """Denied claims grouped by denial reason and by days from service date to
    `as_of`. The data has no decision or notice date, so this is age since
    service, not age since denial, and it does not give any appeal deadline.
    Billed dollars are charges, not amounts recoverable. Claims dated after
    `as_of` are left out."""
    cells: dict[str, dict] = {}
    for r in rows:
        if r["status"] != "denied":
            continue
        age = (as_of - date.fromisoformat(r["service_date"])).days
        if age < 0:
            continue
        label = next(name for name, top in AGING_BUCKETS if top is None or age <= top)
        cell = cells.setdefault(r["denial_reason"], {name: [0, 0.0] for name, _ in AGING_BUCKETS})[label]
        cell[0] += 1
        cell[1] += float(r["billed_amount"] or 0)
    return [{"denial_reason": reason, "age_days": name, "claims": n, "billed": round(billed, 2)}
            for reason, buckets in sorted(cells.items()) for name, (n, billed) in buckets.items()]


def main(argv: list[str] | None = None, store: Path | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = parser.add_subparsers(dest="cmd", required=True)
    for name in ("claim", "member", "plan", "procedure", "diagnosis"):
        sub.add_parser(name).add_argument("key")
    ap_ = sub.add_parser("appealscenario"); ap_.add_argument("--rates", default="0.05,0.1,0.2,0.3"); ap_.add_argument("--exclude", action="append", default=[])
    sub.add_parser("stoploss").add_argument("--attachment", type=float, default=10000.0)
    sw = sub.add_parser("stopwatch"); sw.add_argument("--attachment", type=float, default=50000.0); sw.add_argument("--share", type=float, default=0.5); sw.add_argument("--csv", action="store_true")
    ed = sub.add_parser("edfrequent"); ed.add_argument("--min", type=int, default=3); ed.add_argument("--days", type=int, default=365); ed.add_argument("--csv", action="store_true")
    sy = sub.add_parser("serviceyears"); sy.add_argument("--csv", action="store_true")
    da = sub.add_parser("denialaging"); da.add_argument("--as-of", type=date.fromisoformat); da.add_argument("--csv", action="store_true")
    sub.add_parser("originrates").add_argument("--exact", action="store_true")
    sub.add_parser("roundcheck")
    sub.add_parser("dupqueue").add_argument("--csv", action="store_true")
    dq = sub.add_parser("denialqueue"); dq.add_argument("--reason", default="missing prior authorization"); dq.add_argument("--limit", type=int, default=20); dq.add_argument("--csv", action="store_true")
    sub.add_parser("duppaid").add_argument("--csv", action="store_true")
    op = sub.add_parser("oopscreen"); op.add_argument("--limits", default="3000,6000,9000")
    os_ = sub.add_parser("oopshift"); os_.add_argument("--limits", default="3000,6000,9000"); os_.add_argument("--attachments", default="25000,50000")
    sub.add_parser("oopmonths").add_argument("--limit", type=float, default=6000.0)
    ow = sub.add_parser("oopwatch"); ow.add_argument("--limit", type=float, default=6000.0); ow.add_argument("--share", type=float, default=0.8); ow.add_argument("--csv", action="store_true")
    sub.add_parser("oopplans").add_argument("--limit", type=float, default=6000.0)
    for name in ("reconcile", "origins", "bands", "summary", "months", "gates", "denials", "profile", "batches", "batchdrift", "trendtest", "originmix", "waterfall", "stats", "costshare", "memberconc", "weekday", "ratespread", "dxintervals", "pairs", "pam", "pareto", "reasonmix", "repeatdenials", "denialmatrix", "gaps", "utilization", "dxbreadth", "memberspan", "codemix", "repeatvisits", "denialfollowup", "firstclaim", "zerodiscount", "roundamount", "memberconflicts", "billedquartile", "seqgaps", "dxletter", "costspread", "codeconc", "claimconc", "arrivals", "sameday", "ageintervals", "reasonage", "reasonproc", "costproc", "planintervals", "procintervals"):
        sub.add_parser(name)        # whole-store views: no key
    args = parser.parse_args(argv)
    pipe = Pipeline(store or Path(__file__).resolve().parents[2] / "data" / "claims.csv")
    if args.cmd == "roundcheck":
        from .rounds import audit_logged_batch

        result = audit_logged_batch(pipe.store_path)
        print(json.dumps(result, indent=2))
        return 0 if result["ok"] else 2
    if args.cmd == "gates":
        from .quality import load_rows, run_checks

        from .pipeline import InvalidStoredClaims

        try:
            rows = load_rows(pipe.store_path)
        except InvalidStoredClaims as exc:
            print(json.dumps({"error": str(exc)}))
            return 2
        if rows is None:
            print(json.dumps({"error": f"store not found: {pipe.store_path}"}))
            return 2
        results = run_checks(rows)
        print(json.dumps([{"check": n, "issues": len(i), "ok": not i, "examples": i[:3]} for n, i in results], indent=2))
        return 0 if all(not i for _n, i in results) else 2      # 2: a gate failed, same as reconcile
    if args.cmd == "stats":
        print(json.dumps({"billed_percentiles": pipe.billed_percentiles(),
                          "plan_denial_independence": pipe.plan_denial_independence(),
                          "age_band_denial_independence": pipe.age_band_denial_independence(),
                          "note": "synthetic data; labels are drawn independently of denial status by design, but the store holds "
                                  "regenerated and repaired batches (see originrates), so report what the p-values show "
                                  "rather than what was intended. A large p-value is not evidence of fairness"}, indent=2))
        return 0
    if args.cmd == "costshare":
        print(json.dumps({"by_plan": pipe.plan_cost_sharing(),
                          "by_age_band": pipe.cost_sharing_by_age_band(),
                          "note": "synthetic data, non-denied claims only; benefit design is not modeled, "
                                  "so gaps describe this dataset and say nothing about real groups"}, indent=2))
        return 0
    if args.cmd == "utilization":
        print(json.dumps({**pipe.utilization_distribution(),
                          "note": "synthetic data; counts only members with at least one claim (no enrollment table), "
                                  "so members with no claims are not in the denominator"}, indent=2))
        return 0
    if args.cmd == "dxbreadth":
        print(json.dumps({**pipe.member_diagnosis_breadth(),
                          "note": "distinct codes on a member's claims are a breadth proxy, not conditions the "
                                  "member has; synthetic data, group differences show the generator, not member risk"}, indent=2))
        return 0
    if args.cmd == "memberspan":
        print(json.dumps({**pipe.member_service_spans(),
                          "note": "spans are censored by the store window: first and last claims here are not "
                                  "necessarily a member's first or last ever. A span of zero can mean several claims on one service date. "
                                  "This synthetic view does not measure continuous care or enrollment."}, indent=2))
        return 0
    if args.cmd == "codemix":
        print(json.dumps({"procedures": pipe.procedure_diagnosis_mix(),
                          "note": "illustrative synthetic codes; shares describe the generator, not clinical "
                                  "practice. A coding-pattern view, not a finding"}, indent=2))
        return 0
    if args.cmd == "repeatvisits":
        print(json.dumps({**pipe.repeat_procedures(),
                          "note": "distinct service dates, so these are repeat services, not the same-day "
                                  "duplicate screen; repeat services can be a normal course of care. "
                                  "Utilization pattern, not a finding. Synthetic data"}, indent=2))
        return 0
    if args.cmd == "denialfollowup":
        print(json.dumps({**pipe.denial_followups(),
                          "note": "The lag is to the nearest strictly later paid service date for the same member and procedure. "
                                  "The 30-day view excludes denials less than 30 days before the latest stored service date. "
                                  "The cumulative 7-, 14-, and 30-day rows use that same 30-day eligible cohort. "
                                  "This cutoff does not establish complete data or member enrollment. "
                                  "A match can be a new visit; no observed match can reflect limited follow-up. These claims are "
                                  "not linked, so this is not a recovery rate. The all-date reason view omits reasons under 20 denials; "
                                  "the fixed-window views show denominators by reason and by the denied claim's service month. "
                                  "Month mix and coverage vary, so the rows are descriptive, not evidence of a trend. Synthetic data"}, indent=2))
        return 0
    if args.cmd == "firstclaim":
        print(json.dumps({**pipe.first_claim_denial(),
                          "note": "First means earliest service date in this store, then claim ID for ties. ID order does not establish "
                                  "which claim happened first within a day. The by_service_date view groups all claims on the member's "
                                  "earliest stored date together and is descriptive only. Duplicate-claim adjustment removes denials from "
                                  "the numerator only. The claim-level z-test treats claims as independent; repeat claims by member can make "
                                  "the p-value misleading. Synthetic diagnostic, not a finding about members."}, indent=2))
        return 0
    if args.cmd == "codeconc":
        print(json.dumps({**pipe.code_concentration(),
                          "note": "concentration of claims and billed dollars across procedure codes; mostly reflects the "
                                  "generator's short code list, a template for real feeds, not a finding. Synthetic data"}, indent=2))
        return 0
    if args.cmd == "costspread":
        print(json.dumps({**pipe.cost_share_spread(),
                          "note": "per-claim member cost share on non-denied claims, nearest-rank percentiles; illustrative "
                                  "synthetic metric, not real benefit design"}, indent=2))
        return 0
    if args.cmd == "dxletter":
        print(json.dumps({**pipe.diagnosis_letter_summary(),
                          "note": "grouped by the first letter of an illustrative diagnosis code; a letter is a coarse grouping, "
                                  "not a clinical category, and a gap is a prompt to look, not a finding. Synthetic data"}, indent=2))
        return 0
    if args.cmd == "seqgaps":
        print(json.dumps({**pipe.claim_sequence_gaps(),
                          "note": "claim numbers missing inside each batch's own range; a rejected or removed row also leaves "
                                  "a gap, so this is a completeness prompt, not proof of loss. Synthetic data"}, indent=2))
        return 0
    if args.cmd == "billedquartile":
        print(json.dumps({**pipe.denial_by_billed_quartile(),
                          "note": "descriptive; billed amount follows procedure mix, so a gap is a prompt to look at "
                                  "procedures, not evidence that claim size drives denials. Synthetic data"}, indent=2))
        return 0
    if args.cmd == "memberconflicts":
        print(json.dumps({**pipe.member_attribute_conflicts(),
                          "note": "members with more than one plan type or age band across their claims; a review prompt "
                                  "(ID collision, plan change or per-claim attributes), not a finding. Synthetic data"}, indent=2))
        return 0
    if args.cmd == "roundamount":
        print(json.dumps({**pipe.round_amount_claims(),
                          "note": "billed amounts that are whole dollars; about 1% is expected by chance at cent precision, "
                                  "a much higher share is a review prompt, not a finding. Synthetic data"}, indent=2))
        return 0
    if args.cmd == "zerodiscount":
        print(json.dumps({**pipe.zero_discount_claims(),
                          "note": "non-denied claims only, amounts compared to the cent. A high share can point at fee-schedule "
                                  "or feed gaps or be a normal line of business; a review prompt, not a finding. Synthetic data"}, indent=2))
        return 0
    if args.cmd == "gaps":
        print(json.dumps({**pipe.service_date_gaps(),
                          "note": "Synthetic data; the span is between first and last valid stored service dates, "
                                  "not enrollment or proof of completeness. Only the longest gaps are listed; "
                                  "the empty-date total includes shorter gaps."}, indent=2))
        return 0
    if args.cmd == "denialmatrix":
        print(json.dumps({**pipe.denial_rate_matrix(),
                          "note": "synthetic data, one denial rate for all cells; with many cells some gaps "
                                  "appear by chance, so the gap is a prompt to look, not a finding"}, indent=2))
        return 0
    if args.cmd == "pareto":
        print(json.dumps({**pipe.denied_dollars_pareto(),
                          "note": "synthetic data; billed dollars on denied claims are charges, not money lost"}, indent=2))
        return 0
    if args.cmd == "reasonmix":
        print(json.dumps({**pipe.denial_reason_mix_independence(),
                          "note": "synthetic data; denial reasons are drawn independently of plan by design; the p-value "
                                  "describes this store, which holds regenerated batches. A small one would point to a data or "
                                  "generator problem, and a large one is not evidence of fairness. Check small_cells before trusting the p-value"}, indent=2))
        return 0
    if args.cmd == "reasonage":
        print(json.dumps({**pipe.denial_reason_mix_by_age_band(),
                          "note": "synthetic data; chi-square over denied claims only (age band x reason). A small p-value says the mix differs "
                                  "in this store and not why; a large one is not evidence the mix is the same. Claims are treated as independent "
                                  "though members hold many. Check small_cells before trusting the p-value. Age band is a synthetic label"}, indent=2))
        return 0
    if args.cmd == "reasonproc":
        print(json.dumps({**pipe.denial_reason_mix_by_procedure(),
                          "note": "synthetic data; chi-square over denied claims only (procedure code x reason). A small p-value says the mix differs "
                                  "in this store and not why; a large one is not evidence the mix is the same. Claims are treated as independent "
                                  "though members hold many. Check small_cells before trusting the p-value. Procedure codes are illustrative"}, indent=2))
        return 0
    if args.cmd == "costproc":
        print(json.dumps({**pipe.procedure_cost_sharing(),
                          "note": "synthetic data, non-denied claims only; dollar-weighted shares. Benefit design is not modeled, so gaps show how "
                                  "this generator prices each illustrative code and say nothing about real services or members. Codes under the minimum are counted, not listed"}, indent=2))
        return 0
    if args.cmd == "batchdrift":
        print(json.dumps({**pipe.batch_denial_homogeneity(),
                          "note": "synthetic data; batches are meant to come from the same generator, but the store holds regenerated and repaired "
                                  "batches (see originrates), so the result describes this store. "
                                  "About 1 in 20 batches may be flagged by chance; a flag is a prompt to look, not a finding"}, indent=2))
        return 0
    if args.cmd == "trendtest":
        print(json.dumps({**pipe.denial_trend_stratified(), "note": BATCH_MIX_NOTE + " The slope uses elapsed calendar months; omitted months preserve spacing. "
                          "Claims with invalid service dates are excluded. Compare pooled with by_family: a weaker "
                          "within-family trend may be consistent with batch mix, but does not prove why rates changed."}, indent=2))
        return 0
    if args.cmd == "originrates":
        print(json.dumps({**pipe.origin_family_rates(exact=args.exact), "note": BATCH_MIX_NOTE + " A small p-value here means the families "
                          "differ in base rate, which is why pooled monthly rates are not read as time effects."}, indent=2))
        return 0
    if args.cmd == "originmix":
        print(json.dumps({**pipe.origin_mix_by_month(), "note": BATCH_MIX_NOTE + " Exclusions are counted once: "
                          "invalid service dates first, then tags assigned by denial outcome, then months below the volume floor."}, indent=2))
        return 0
    if args.cmd == "repeatdenials":
        print(json.dumps({**pipe.repeat_denial_clustering(),
                          "note": "synthetic data; compares repeat members with an independence benchmark at the store-wide rate. "
                                  "The store mixes batches with different denial rates (see originrates), which alone can raise "
                                  "repeat members above the benchmark, so a positive z is a prompt to look and not evidence "
                                  "that members differ"}, indent=2))
        return 0
    if args.cmd == "pam":
        print(json.dumps({"months": pipe.paid_per_active_member_by_month(),
                          "note": "synthetic data; no enrollment table, so this is paid per member with a claim, "
                                  "not true PMPM. Claims with invalid service dates are excluded, and recent months "
                                  "may be incomplete. " + BATCH_MIX_NOTE}, indent=2))
        return 0
    if args.cmd == "dxintervals":
        print(json.dumps({"diagnoses": pipe.diagnosis_denial_intervals(),
                          "note": "synthetic data, one denial rate for all codes; with many codes about 5% flag by "
                                  "chance, so a flag is a prompt to look, not a finding"}, indent=2))
        return 0
    if args.cmd == "pairs":
        print(json.dumps({**pipe.procedure_diagnosis_pairs(),
                          "note": "synthetic data; pairs below 15 claims are hidden; compare 'flagged' with "
                                  "'expected_flags_by_chance' before reading anything into a single pair; not a "
                                  "medical-necessity finding"}, indent=2))
        return 0
    if args.cmd == "ratespread":
        print(json.dumps({"procedures": pipe.allowed_variation_by_procedure(),
                          "note": "synthetic data; no plan-specific contract rates are modeled, so spreads reflect "
                                  "sampling noise, not negotiated prices"}, indent=2))
        return 0
    if args.cmd == "weekday":
        print(json.dumps({"by_weekday": pipe.denials_by_weekday(),
                          "note": "synthetic data; the generator has no weekday effect, so gaps are noise "
                                  "unless large for the volume"}, indent=2))
        return 0
    if args.cmd == "appealscenario":
        try:
            out = pipe.appeal_scenario(tuple(float(x) for x in args.rates.split(",")), tuple(args.exclude))
        except ValueError as e:
            print(json.dumps({"error": str(e)}))
            return 2
        print(json.dumps({**out, "note": "hypothetical sizing of a review queue on synthetic data: the overturn rates are "
                          "assumptions, not predictions; billed dollars are not paid dollars; nothing is appealed or paid"}, indent=2))
        return 0
    if args.cmd == "stopwatch":
        try:
            out = pipe.stop_loss_watch(args.attachment, args.share)
        except ValueError as e:
            print(json.dumps({"error": str(e)}))
            return 2
        if args.csv:
            import csv as _csv
            fields = ["member_id", "plan_type", "status", "paid", "remaining_to_attachment", "claims", "latest_service_date"]
            writer = _csv.DictWriter(sys.stdout, fieldnames=fields, lineterminator="\n")
            writer.writeheader()
            writer.writerows(out["members"])
            return 0
        print(json.dumps({**out, "note": "synthetic members; paid dollars in the reporting service year only; "
                          "illustrative parameters, not contract terms, and no prediction of who will cross"}, indent=2))
        return 0
    if args.cmd == "oopwatch":
        try:
            out = pipe.out_of_pocket_watch(args.limit, args.share)
        except ValueError as e:
            print(json.dumps({"error": str(e)}))
            return 2
        if args.csv:
            import csv as _csv
            writer = _csv.DictWriter(sys.stdout, fieldnames=["member_id", "cost_share", "remaining_to_limit"], lineterminator="\n")
            writer.writeheader()
            writer.writerows(out["members"])
            return 0
        print(json.dumps({**out, "note": "synthetic members and a hypothetical limit; being close does not predict crossing"}, indent=2))
        return 0
    if args.cmd in ("oopscreen", "oopshift", "oopplans", "oopmonths"):
        def amounts(text):
            return tuple(float(x) for x in text.split(","))
        try:
            if args.cmd == "oopscreen":
                out = pipe.out_of_pocket_screen(amounts(args.limits))
                note = ("synthetic data: member cost share per service year against hypothetical limits; "
                        "not plan terms, and no limit is applied by the generator")
            elif args.cmd == "oopshift":
                out = pipe.out_of_pocket_stop_loss_shift(amounts(args.limits), amounts(args.attachments))
                note = ("synthetic what-if: cost share above a hypothetical limit added to paid before the attachment; "
                        "not plan or contract terms")
            elif args.cmd == "oopmonths":
                out = pipe.out_of_pocket_crossing_months(args.limit)
                note = ("synthetic data in service-date order: early months are sparse backfill and the latest month "
                        "may be partial, so this is not a seasonal pattern or a forecast")
            else:
                out = pipe.out_of_pocket_by_plan(args.limit)
                note = "synthetic data with no plan design: differences between plan types are not benefit effects"
        except ValueError as e:
            print(json.dumps({"error": str(e)}))
            return 2
        print(json.dumps({**out, "note": note}, indent=2))
        return 0
    if args.cmd == "stoploss":
        try:
            out = pipe.stop_loss_view(args.attachment)
            out["by_service_year"] = pipe.stop_loss_by_service_year((args.attachment,))
        except ValueError as e:
            print(json.dumps({"error": str(e)}))
            return 2
        print(json.dumps({**out, "note": "illustrative excess-of-loss view on synthetic data: paid dollars above the attachment "
                          "point per member across all service months in the store (not annual), batches of different origins "
                          "are mixed, and the attachment point is a parameter, not a benchmark or a quote"}, indent=2))
        return 0
    if args.cmd == "claimconc":
        print(json.dumps({**pipe.claim_paid_concentration(),
                          "note": "Synthetic only: positive paid dollars on non-denied claims. Each tier rounds down to whole claims "
                                  "(minimum one) and gives the actual fraction and payment cutoff. Swapping equal-paid "
                                  "claims at the cutoff does not change the dollar share."}, indent=2))
        return 0
    if args.cmd == "arrivals":
        print(json.dumps({**pipe.member_arrivals_by_month(),
                          "note": "New means first seen in this store, not newly enrolled. The first month is all new by construction. "
                                  "Returning members either had a stored claim the previous calendar month or returned after a gap. "
                                  "A gap means no stored claim, not a lapse in care or coverage. This synthetic view is shaped by "
                                  "the generator's member pools and service dates; it is not enrollment or churn."}, indent=2))
        return 0
    if args.cmd == "sameday":
        print(json.dumps({**pipe.same_day_claims(),
                          "note": "A member-day is one member on one valid service date. The non-duplicate view removes "
                                  "duplicate-claim denials from the numerator only, keeping the same claims in the denominator. "
                                  "Several claims on one day can be legitimate. The two-proportion z-test treats claims as "
                                  "independent; repeat claims by member can make its p-value misleading. Synthetic diagnostic only."}, indent=2))
        return 0
    if args.cmd == "ageintervals":
        print(json.dumps({"bands": pipe.age_band_denial_intervals(),
                          "note": "95% Wilson intervals treat claims as independent, but members hold many claims, so they are narrower "
                                  "than they should be; a flag is a prompt to look, not a finding, and about 1 band in 20 can flag by chance. "
                                  "Age band is a synthetic label. Pair with reasonmix and denialmatrix"}, indent=2))
        return 0
    if args.cmd == "planintervals":
        print(json.dumps({"plans": pipe.plan_denial_intervals(),
                          "note": "95% Wilson intervals treat claims as independent, but members hold many claims, so they are narrower than "
                                  "they should be; a flag is a prompt to look, not a finding, and about 1 plan in 20 can flag by chance. "
                                  "Overlap with the overall rate describes this store and is not evidence of fairness. Plan labels are synthetic"}, indent=2))
        return 0
    if args.cmd == "procintervals":
        print(json.dumps({**pipe.procedure_denial_intervals(),
                          "note": "95% Wilson intervals treat claims as independent, but members hold many claims, so they are narrower than "
                                  "they should be. With many codes, some flags can appear by chance, so a flag is a prompt to look, not a finding. "
                                  "Codes under the minimum are counted, not listed. Synthetic codes and rates"}, indent=2))
        return 0
    if args.cmd == "memberconc":
        print(json.dumps({**pipe.member_paid_concentration(),
                          "note": "synthetic data; paid dollars across members in this dataset, "
                                  "not a statement about any real population"}, indent=2))
        return 0
    if args.cmd == "serviceyears":
        years = service_year_summary(pipe.load_store().values(), date.today())
        if args.csv:
            writer = csv.writer(sys.stdout, lineterminator="\n")
            fields = ["service_year", "claims", "members", "billed", "allowed", "paid", "denied_claims", "denial_rate",
                      "months_with_claims", "first_service_date", "latest_service_date", "can_still_gain_claims"]
            writer.writerow(fields)
            writer.writerows([y[f] for f in fields] for y in years)
            return 0
        print(json.dumps({"years": years, "note": "synthetic data. A year that can still gain claims, or holds only a few "
                          "months, is not comparable with a full one"}, indent=2))
        return 0
    if args.cmd == "denialaging":
        as_of = args.as_of or date.today()
        cells = denial_aging(pipe.load_store().values(), as_of)
        if args.csv:
            writer = csv.writer(sys.stdout, lineterminator="\n")
            fields = ["denial_reason", "age_days", "claims", "billed"]
            writer.writerow(fields)
            writer.writerows([c[f] for f in fields] for c in cells)
            return 0
        print(json.dumps({"as_of": as_of.isoformat(), "cells": cells,
                          "note": "synthetic data. Age is days since the service date because no denial date is stored, so "
                                  "it is not time left to appeal. Billed dollars are charges, not recoverable amounts"}, indent=2))
        return 0
    if args.cmd == "edfrequent":
        if args.min < 1 or args.days < 1:
            print("--min and --days must be positive", file=sys.stderr)
            return 2
        members = frequent_ed_members(pipe.load_store().values(), args.min, args.days)
        if args.csv:
            writer = csv.writer(sys.stdout, lineterminator="\n")
            fields = ["member_id", "visit_dates_in_window", "window_first", "window_last", "visit_dates_in_store"]
            writer.writerow(fields)
            writer.writerows([m[f] for f in fields] for m in members)
            return 0
        print(json.dumps({"members": members, "count": len(members), "minimum": args.min, "window_days": args.days,
                          "note": "synthetic data. Only code 99285 is counted and the data has no other emergency levels or "
                                  "place of service. Codes were generated at random, so a member on this list does not "
                                  "show a real care pattern"}, indent=2))
        return 0
    if args.cmd == "dupqueue":
        groups = pipe.duplicate_review_queue()
        if args.csv:
            # one row per claim and no repeated group totals, so billed_amount can be summed safely
            writer = csv.writer(sys.stdout, lineterminator="\n")
            writer.writerow(["group_rank", "member_id", "procedure_code", "service_date",
                             "claim_id", "status", "denial_reason", "billed_amount"])
            for rank, g in enumerate(groups, 1):
                writer.writerows([rank, g["member_id"], g["procedure_code"], g["service_date"], c["claim_id"],
                                  c["status"], c["denial_reason"], f"{c['billed_amount']:.2f}"] for c in g["claims"])
            return 0
        print(json.dumps({"groups": groups, "count": len(groups),
                          "note": "synthetic data; no claim on these member/procedure/date keys has a paid amount. An original "
                                  "may sit outside this store and claims are not linked, so this is a list to check, not proof "
                                  "a denial was wrong. Billed is not an amount owed"}, indent=2))
        return 0
    if args.cmd == "denialqueue":
        if args.limit < 0:
            print("--limit must be 0 (all) or a positive number", file=sys.stderr)
            return 2
        out = pipe.denial_queue(args.reason)
        known = list(dict.fromkeys([*DENIAL_REASONS, *out["known_reasons"]]))
        if out["reason"].casefold() not in {r.casefold() for r in known}:
            print(f"unknown denial reason {args.reason!r}; choose from: {', '.join(known)}",
                  file=sys.stderr)
            return 2
        shown = out["claims"][:args.limit] if args.limit else out["claims"]
        if args.csv:
            writer = csv.DictWriter(sys.stdout, fieldnames=["claim_id", "member_id", "plan_type", "procedure_code",
                                                            "service_date", "billed_amount", "later_paid_claim_id"],
                                    lineterminator="\n")
            writer.writeheader()
            writer.writerows({**c, "billed_amount": f"{c['billed_amount']:.2f}"} for c in shown)
            return 0
        print(json.dumps({**out, "claims": shown, "shown": len(shown),
                          "note": "synthetic data; a worklist sorted by billed amount, not an appeal recommendation. Billed is not "
                                  "an amount owed. A later paid claim for the same member and procedure is not linked to the "
                                  "denial and may be a new visit. Totals cover all matching claims, not only those shown"}, indent=2))
        return 0
    if args.cmd == "duppaid":
        claims = pipe.duplicate_paid_queue()
        if args.csv:
            fields = ["member_id", "procedure_code", "service_date", "claim_id", "status", "paid_amount",
                      "first_claim_id", "first_status", "first_paid_amount", "earlier_claim_paid", "billed_match"]
            writer = csv.writer(sys.stdout, lineterminator="\n")
            writer.writerow(fields)
            writer.writerows([f"{c[f]:.2f}" if f.endswith("paid_amount") else c[f] for f in fields] for c in claims)
            return 0
        print(json.dumps({"claims": claims, "count": len(claims),
                          "paid_to_review": round(sum(c["paid_amount"] for c in claims), 2),
                          "note": "synthetic data; repeat services can be legitimate, so this is a list to check, not "
                                  "confirmed overpayments. First means lowest claim ID, not confirmed payment order. "
                                  "first_paid_amount repeats across rows of one group, so do not sum it. earlier_claim_paid "
                                  "false means no lower claim ID on the key paid, so it is not a second payment here. billed_match compares with earlier paid claims on the key; "
                                  "a match is a reason to look first, not proof"}, indent=2))
        return 0
    if args.cmd == "waterfall":
        print(json.dumps(pipe.dollar_waterfall(), indent=2))
        return 0
    if args.cmd == "batches":
        print(json.dumps(pipe.batch_summary(), indent=2))
        return 0
    if args.cmd == "profile":
        print(json.dumps(pipe.profile(), indent=2))
        return 0
    if args.cmd == "denials":
        print(json.dumps({"by_category": pipe.denial_categories(),
                          "by_plan": pipe.plan_denied_dollars(),
                          "note": "synthetic data; category mapping is an illustrative taxonomy"}, indent=2))
        return 0
    if args.cmd == "months":
        print(json.dumps(pipe.month_distribution(), indent=2))
        return 0
    if args.cmd == "summary":
        print(json.dumps(pipe.store_summary(), indent=2))
        return 0
    if args.cmd in ("reconcile", "origins", "bands"):
        if args.cmd == "reconcile":
            rows = pipe.reconcile()
            print(json.dumps(rows, indent=2))
            return 0 if all(r["ok"] for r in rows) else 2     # 2: a view does not match the store
        print(json.dumps(pipe.origin_counts() if args.cmd == "origins" else pipe.claim_size_bands(), indent=2))
        return 0
    handler = {"claim": lookup_claim, "member": member_summary, "plan": plan_summary,
               "procedure": procedure_summary, "diagnosis": diagnosis_summary}[args.cmd]
    result = handler(pipe, args.key.strip())     # lookups ignore stray spaces and case
    if result is None:
        print(f"no {args.cmd} found for {args.key!r}")
        return 1
    print(json.dumps(result, indent=2))
    return 0
