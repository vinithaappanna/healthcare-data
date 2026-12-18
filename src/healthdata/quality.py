"""Data-quality checks over the claims store. Each returns a list of issue
strings; empty means pass. Daily runs fail loudly on any issue."""
from __future__ import annotations

import datetime as dt
import math
import re
from pathlib import Path

from .claims import AGE_BANDS, PLAN_TYPES, PROCEDURES, DIAGNOSES
from .pipeline import InvalidStoredClaims, has_fractional_cent, parse_service_date, read_stored_rows
from .rounds import ROUND_TZ

_RANGES = {code: rng for code, _d, rng in PROCEDURES}
_DX = {code for code, _d in DIAGNOSES}


def check_amount_consistency(rows: list[dict]) -> list[str]:
    """Check cent precision and require paid <= allowed <= billed."""
    issues = []
    for row in rows:
        try:
            billed = float(row["billed_amount"])
            allowed = float(row["allowed_amount"] or 0)
            paid = float(row["paid_amount"] or 0)
        except (TypeError, ValueError):
            issues.append(f"{row['claim_id']}: non-numeric amounts")
            continue
        if not all(math.isfinite(x) for x in (billed, allowed, paid)):
            issues.append(f"{row['claim_id']}: non-finite amounts")      # nan/inf slip past every comparison below
            continue
        for field in ("billed_amount", "allowed_amount", "paid_amount"):
            if has_fractional_cent(row[field]):
                issues.append(f"{row['claim_id']}: {field} has a fractional cent")
        if paid > allowed:
            issues.append(f"{row['claim_id']}: paid {paid} exceeds allowed {allowed}")
        if allowed > billed:
            issues.append(f"{row['claim_id']}: allowed {allowed} exceeds billed {billed}")
    return issues


def check_denial_reasons(rows: list[dict]) -> list[str]:
    """Check each denial without letting a bad amount hide later findings."""
    issues = []
    for row in rows:
        if row["status"] != "denied":
            continue
        if not (row.get("denial_reason") or "").strip():
            issues.append(f"{row['claim_id']}: denied without a reason")
        try:
            paid = float(row["paid_amount"] or 0)
        except (TypeError, ValueError):
            continue  # the amount consistency gate reports this row
        if math.isfinite(paid) and paid != 0.0:
            issues.append(f"{row['claim_id']}: denied claim has a payment")
    return issues


def check_duplicate_members_per_claim(rows: list[dict]) -> list[str]:
    """claim_id is the grain: one row per claim."""
    seen = set()
    issues = []
    for row in rows:
        if row["claim_id"] in seen:
            issues.append(f"duplicate claim_id {row['claim_id']}")
        seen.add(row["claim_id"])
    return issues


def check_billed_in_procedure_range(rows: list[dict], slack: float = 1.01) -> list[str]:
    """Billed amount should sit inside the illustrative range for its procedure
    code, and the code itself must be a known one (illustrative reference list)."""
    issues = []
    for row in rows:
        rng = _RANGES.get(row.get("procedure_code"))
        if rng is None:
            issues.append(f"{row['claim_id']}: unknown procedure code {row.get('procedure_code')!r}")
            continue
        try:
            billed = float(row["billed_amount"])
        except (TypeError, ValueError):
            continue  # reported by the amount-consistency check
        if not rng[0] / slack <= billed <= rng[1] * slack:
            issues.append(f"{row['claim_id']}: billed {billed} outside {rng} for {row['procedure_code']}")
    return issues


def check_known_diagnosis(rows: list[dict]) -> list[str]:
    return [f"{r['claim_id']}: unknown diagnosis code {r.get('diagnosis_code')!r}"
            for r in rows if r.get("diagnosis_code") not in _DX]


def check_service_dates(rows: list[dict], today: dt.date | None = None,
                        max_age_days: int = 730) -> list[str]:
    """Service dates must use YYYY-MM-DD, not be in the future, and not be
    older than `max_age_days` (a stale date usually means a bad extract)."""
    today = today or dt.datetime.now(ROUND_TZ).date()
    issues = []
    for r in rows:
        raw = r.get("service_date") or ""
        try:
            day = parse_service_date(raw)
        except ValueError:
            issues.append(f"{r['claim_id']}: unparseable service_date {raw!r}")
            continue
        if day > today:
            issues.append(f"{r['claim_id']}: service_date {day} is in the future")
        elif (today - day).days > max_age_days:
            issues.append(f"{r['claim_id']}: service_date {day} is over {max_age_days} days old")
    return issues


def check_member_consistency(rows: list[dict]) -> list[str]:
    """One member must keep one plan type and one age band across claims.
    Conflicts make per-member and per-plan views meaningless."""
    seen: dict[str, tuple] = {}
    issues = []
    for r in rows:
        key = (r.get("plan_type"), r.get("age_band"))
        first = seen.setdefault(r.get("member_id"), key)
        if first != key:
            issues.append(f"{r['claim_id']}: member {r.get('member_id')} has conflicting "
                          f"plan/age band {key} vs {first}")
    return issues


def check_age_plausibility(rows: list[dict]) -> list[str]:
    """Illustrative rule: some codes are not generated for some age bands
    (e.g. total knee replacement for 0-17). Not clinical guidance."""
    from .claims import age_plausible

    return [f"{r['claim_id']}: {r.get('procedure_code')}/{r.get('diagnosis_code')} implausible for age band {r.get('age_band')}"
            for r in rows
            if not age_plausible(r.get("age_band"), r.get("procedure_code"), r.get("diagnosis_code"))]


def check_status_payment_consistency(rows: list[dict]) -> list[str]:
    """The other side of check_denial_reasons: a claim that is not denied
    carries no denial reason and has a payment above zero (paid and adjusted
    claims are paid claims here). Catches a status flipped without its amounts
    or reason, which the denied-side checks cannot see. Rows with non-numeric
    paid amounts are left to the amount-consistency check."""
    issues = []
    for row in rows:
        if row.get("status") == "denied":
            continue
        if row.get("denial_reason"):
            issues.append(f"{row['claim_id']}: {row.get('status')} claim carries a denial reason")
        try:
            paid = float(row.get("paid_amount") or 0)
        except (TypeError, ValueError):
            continue
        if math.isfinite(paid) and paid <= 0:
            issues.append(f"{row['claim_id']}: {row.get('status')} claim has no payment")
    return issues


def check_duplicate_denials_supported(rows: list[dict]) -> list[str]:
    """A claim denied as "duplicate claim" needs an earlier claim (lower
    claim_id) with the same member, procedure and service date; otherwise the
    denial reason has nothing to refer to."""
    first: dict[tuple, str] = {}
    for r in rows:
        key = (r.get("member_id"), r.get("procedure_code"), r.get("service_date"))
        if key not in first or r["claim_id"] < first[key]:
            first[key] = r["claim_id"]
    return [f"{r['claim_id']}: denied as duplicate but no earlier matching claim"
            for r in rows
            if r.get("status") == "denied" and r.get("denial_reason") == "duplicate claim"
            and first[(r.get("member_id"), r.get("procedure_code"), r.get("service_date"))] == r["claim_id"]]


def check_month_concentration(rows: list[dict], max_share: float = 0.5, min_rows: int = 200) -> list[str]:
    """No single service month may hold more than max_share of the claims
    (stores under min_rows are skipped). A heavily skewed month distribution
    means the generator is stamping claims with one date, which makes every
    monthly comparison reflect the generator, not utilization."""
    if len(rows) < min_rows:
        return []
    from collections import Counter

    months = Counter((r.get("service_date") or "")[:7] for r in rows)
    month, n = months.most_common(1)[0]
    share = n / len(rows)
    return [f"service month {month} holds {share:.0%} of claims (limit {max_share:.0%})"] if share > max_share else []


KNOWN_STATUSES = {"paid", "denied", "adjusted"}


def check_status_vocabulary(rows: list[dict]) -> list[str]:
    """Status must be paid, denied or adjusted; a denial reason belongs only on
    denied claims; amounts must not be negative; claim ids must be unique (ignoring case and spaces) and not blank or padded with spaces
    (a blank id used to pass)."""
    issues = []
    seen: set[str] = set()
    for row in rows:
        cid = row.get("claim_id", "?")
        if not cid or cid != cid.strip():
            issues.append(f"{cid or '(blank)'!r}: claim id is blank or has surrounding spaces")
        norm = (cid or "").strip().upper()
        if norm in seen:
            issues.append(f"{cid}: duplicate claim id")
        seen.add(norm)
        if row.get("status") not in KNOWN_STATUSES:
            issues.append(f"{cid}: unknown status {row.get('status')!r}")
        elif row["status"] != "denied" and row.get("denial_reason"):
            issues.append(f"{cid}: denial reason on a {row['status']} claim")
        for field in ("billed_amount", "allowed_amount", "paid_amount"):
            try:
                if float(row.get(field) or 0) < 0:
                    issues.append(f"{cid}: negative {field}")
            except (TypeError, ValueError):
                pass        # non-numeric values are reported by the amount check
    return issues


def check_plan_and_age_vocabulary(rows: list[dict]) -> list[str]:
    """plan_type and age_band must come from the known vocabularies, and member_id must not
    be blank or whitespace. Before this gate an unknown plan such as "XYZ", an age band such
    as "200-300" or a whitespace member id passed every check and showed up as its own group
    in the plan and age tables."""
    issues = []
    for row in rows:
        cid = row.get("claim_id", "?")
        if row.get("plan_type") not in PLAN_TYPES:
            issues.append(f"{cid}: unknown plan_type {row.get('plan_type')!r}")
        if row.get("age_band") not in AGE_BANDS:
            issues.append(f"{cid}: unknown age_band {row.get('age_band')!r}")
        if not (row.get("member_id") or "").strip():
            issues.append(f"{cid}: blank member_id")
    return issues


ORIGIN_PATTERN = re.compile(r"^(generated|regenerated-\d{4}-\d{2}-\d{2}(\+\d{4}-\d{2}-\d{2})*)$")


def check_data_origin(rows: list[dict]) -> list[str]:
    """Provenance integrity: every row carries a data_origin tag that is either
    "generated" or "regenerated-YYYY-MM-DD" (composites joined with "+", dates
    valid and in ascending order). An empty or malformed tag would break the
    provenance counts silently."""
    issues = []
    for r in rows:
        tag = r.get("data_origin")
        if tag is None or tag == "":
            issues.append(f"{r.get('claim_id', '?')}: missing data_origin")
        elif not ORIGIN_PATTERN.match(tag):
            issues.append(f"{r.get('claim_id', '?')}: malformed data_origin {tag!r}")
        elif tag.startswith("regenerated-"):
            days = tag[len("regenerated-"):].split("+")
            try:
                parsed = [dt.date.fromisoformat(d) for d in days]
            except ValueError:
                issues.append(f"{r.get('claim_id', '?')}: invalid date in data_origin {tag!r}")
                continue
            if parsed != sorted(set(parsed)):
                issues.append(f"{r.get('claim_id', '?')}: data_origin dates not ascending and unique {tag!r}")
    return issues


REPAIR_TAG_DAY = "2026-11-22"   # the duplicate-denial repair, applied only to rows already denied as duplicates


def check_repair_provenance(rows: list[dict]) -> list[str]:
    """Provenance invariant for the 2026-11-22 repair: it only touched claims that
    were denied (unsupported "duplicate claim" denials, whose reason was
    reassigned while the status stayed denied), so every row carrying that tag
    must have status denied. A tagged row that is not denied means history was
    edited or retagged outside the repair, and the origin-rate comparisons that
    exclude the tag (originrates, originmix) would be wrong without anyone noticing."""
    issues = []
    for r in rows:
        tag = r.get("data_origin") or ""
        if tag.startswith("regenerated-") and REPAIR_TAG_DAY in tag[len("regenerated-"):].split("+"):
            if r.get("status") != "denied":
                issues.append(f"{r.get('claim_id', '?')}: carries the {REPAIR_TAG_DAY} repair tag but status is {r.get('status')!r}, not denied")
    return issues


CHECKS = [
    ("amount consistency", check_amount_consistency),
    ("denial reasons", check_denial_reasons),
    ("status and payment consistency", check_status_payment_consistency),
    ("one member per claim", check_duplicate_members_per_claim),
    ("billed within procedure range", check_billed_in_procedure_range),
    ("known diagnosis codes", check_known_diagnosis),
    ("service dates", check_service_dates),
    ("member consistency", check_member_consistency),
    ("age plausibility", check_age_plausibility),
    ("duplicate denials supported", check_duplicate_denials_supported),
    ("service month concentration", check_month_concentration),
    ("status vocabulary and ids", check_status_vocabulary),
    ("plan and age vocabulary", check_plan_and_age_vocabulary),
    ("data origin tags", check_data_origin),
    ("repair tag provenance", check_repair_provenance),
]


def load_rows(store_path) -> list[dict] | None:
    try:
        return read_stored_rows(Path(store_path))
    except FileNotFoundError:
        return None


def run_checks(rows: list[dict], *, as_of: dt.date | None = None) -> list[tuple[str, list[str]]]:
    """Every check with its own issues, in a stable order. A check that raises
    is reported as an issue of its own rather than hiding the others. The service
    date check can use the round's New York snapshot date rather than the clock."""
    out = []
    for name, check in CHECKS:
        try:
            issues = check(rows, today=as_of) if check is check_service_dates else check(rows)
            out.append((name, issues))
        except Exception as exc:
            out.append((name, [f"check crashed: {type(exc).__name__}: {exc}"]))
    return out


def run_all(store_path) -> list[str]:
    """Run every check against the claims CSV. Returns all issues found."""
    try:
        rows = load_rows(store_path)
    except InvalidStoredClaims as exc:
        return [str(exc)]
    if rows is None:
        return [f"store not found: {store_path}"]
    return [issue for _name, issues in run_checks(rows) for issue in issues]
