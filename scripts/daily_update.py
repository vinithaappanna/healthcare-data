#!/usr/bin/env python3
"""Update round: generate a fresh batch of synthetic claims, ingest them
(idempotently), run quality checks, and regenerate the report. Exits
non-zero if any quality check fails - a bad batch is loud, not silent."""
from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from healthdata import report
from healthdata.cli import denial_aging
from healthdata.claims import SERVICE_SPREAD_DAYS, ClaimGenerator, next_batch_index
from healthdata.pipeline import InvalidStoredClaims, Pipeline, parse_service_date
from healthdata.quality import load_rows, run_checks
from healthdata.rounds import BATCH_SIZE, ROUND_LOG_NAME, ROUND_TZ, day_prefix, parse_round_timestamp, write_round_log

ROOT = Path(__file__).resolve().parents[1]
STORE = ROOT / "data" / "claims.csv"
REPORTS = ROOT / "reports"
MIN_HOURS_BETWEEN_BATCHES = 4.0     # rounds run every 5 hours; a second batch inside 4 hours is almost surely a repeat run


def as_utc(stamp: dt.datetime) -> dt.datetime:
    """Legacy offset-free round timestamps are New York wall time."""
    return (stamp if stamp.tzinfo is not None else stamp.replace(tzinfo=ROUND_TZ)).astimezone(dt.timezone.utc)


def recent_batch_age_hours(log_path: Path, now: dt.datetime) -> float | None:
    """Return elapsed hours, or None only if there is no round log yet."""
    try:
        stamp = json.loads(log_path.read_text(encoding="utf-8"))["last_batch_at"]
        last = parse_round_timestamp(stamp)
    except FileNotFoundError:
        return None
    except (OSError, ValueError, KeyError, TypeError) as exc:
        raise ValueError("round log is unreadable or lacks a valid last_batch_at timestamp") from exc
    return (as_utc(now) - as_utc(last)).total_seconds() / 3600


def main(root: Path | None = None, report_only: bool = False, min_hours: float = 0.0,
         now: dt.datetime | None = None) -> int:
    """Run one round. `root` redirects data/ and reports/ (used by tests).
    report_only regenerates the report and charts from the existing store: no
    new batch, no store writes, so repeat runs are safe. min_hours is the batch
    guard: if the round log says a batch was added less than min_hours ago, the
    round falls back to report-only instead of adding a second batch (the CLI
    default is MIN_HOURS_BETWEEN_BATCHES; pass --force to override)."""
    STORE = (root / "data" / "claims.csv") if root else globals()["STORE"]
    REPORTS = (root / "reports") if root else globals()["REPORTS"]
    STORE.parent.mkdir(parents=True, exist_ok=True)
    # Multiple rounds a day must each add a fresh batch, so the seed mixes
    # the day with a batch sequence number taken from the store. Same day +
    # same store state reproduces the same batch; a new round never
    # regenerates claim ids the dedupe grain would swallow.
    now = as_utc(now or dt.datetime.now(dt.timezone.utc))
    today = now.astimezone(ROUND_TZ).date()
    day_seed = int(today.strftime("%Y%m%d"))
    prefix = day_prefix(today)

    pipe = Pipeline(STORE)
    log_path = STORE.parent / ROUND_LOG_NAME
    try:
        age = None if report_only else recent_batch_age_hours(log_path, now)
    except ValueError as exc:
        print(f"QUALITY ISSUE: {exc}. Fix the round log before adding claims. "
              "Use --report-only to rebuild reports without adding a batch.")
        return 1
    if not report_only and age is not None and age < 0:
        print("QUALITY ISSUE: the last logged batch is in the future relative to this run. "
              "Check the clock and round log before adding claims. Use --report-only to rebuild reports without adding a batch.")
        return 1
    if not report_only and min_hours and age is not None and age < min_hours:
        print(f"GUARD: a batch was added {age:.1f} h ago (< {min_hours:g} h); running report-only. "
              "Use --force to add another batch.")
        report_only = True
    try:
        existing = pipe.load_store()
    except InvalidStoredClaims as exc:
        print(f"QUALITY ISSUE: {exc}")
        return 1
    batch_issues = []
    if report_only:
        if not STORE.exists():
            print("no store to report on; run a full round first")
            return 1
        stats = {"total": len(existing)}
        print(f"report-only: no batch added; store holds {stats['total']}")
    else:
        batch_no = next_batch_index(existing.keys(), prefix)
        batch = ClaimGenerator(day_seed * 1000 + batch_no, batch=batch_no,
                               id_prefix=prefix).claims(BATCH_SIZE, service_date=today,
                                                          spread_days=SERVICE_SPREAD_DAYS)

        stats = pipe.ingest(batch, expected_new=BATCH_SIZE)
        if stats["added"] != BATCH_SIZE:
            batch_issues.append(f"accepted {stats['accepted']} of {BATCH_SIZE} expected claims "
                                f"({len(stats['rejected'])} rejected, {stats['duplicates']} duplicate ids); "
                                "batch not written")
            print(f"QUALITY ISSUE: batch completeness: {batch_issues[0]}")
        else:
            batch_id = f"{prefix}-B{batch_no:02d}"
            try:
                write_round_log(log_path, now, batch_id)
            except OSError as exc:
                print(f"QUALITY ISSUE: batch {batch_id} is in the store, but the round log could not be updated: {exc}")
                print("Report unchanged. Check the store and round log before retrying.")
                return 1
            fixed = pipe.harmonize_members()
            if fixed:
                print(f"repaired {fixed} older synthetic rows (member profile / age plausibility)")
            print(f"ingested {stats['added']} new claims from batch B{batch_no:02d} "
                  f"(0 rejected, 0 duplicate ids skipped); store holds {stats['total']}")
        for rej in stats["rejected"]:
            print(f"REJECTED {rej['claim_id']}: {', '.join(rej['problems'])}")

    try:
        rows = load_rows(STORE)
    except InvalidStoredClaims as exc:
        print(f"QUALITY ISSUE: {exc}")
        return 1
    if rows is None:
        print(f"QUALITY ISSUE: store not found: {STORE}")
        return 1
    gates = run_checks(rows, as_of=today)
    reconciliation = pipe.reconcile()
    if batch_issues:
        gates = [("batch completeness", batch_issues)] + gates
    issues = [f"{name}: {issue}" for name, findings in gates for issue in findings]
    issues.extend(f"reconciliation: {r['check']} view {r['view']} != store {r['store']}"
                  for r in reconciliation if not r["ok"])
    for issue in issues:
        if not issue.startswith("batch completeness: "):
            print(f"QUALITY ISSUE: {issue}")

    REPORTS.mkdir(exist_ok=True)
    monthly = pipe.monthly_financials()
    latest_service_date = None
    for row in rows:
        try:
            day = parse_service_date(row["service_date"])
        except ValueError:
            continue  # already diagnosed by the service-date quality gate
        if latest_service_date is None or day > latest_service_date:
            latest_service_date = day
    reasons = pipe.denial_reasons()
    mix = pipe.plan_mix()
    (REPORTS / "claims_report.md").write_text(
        report.render_markdown(monthly, reasons, mix, stats["total"],
                               snapshot_date=today, latest_service_date=latest_service_date,
                               plan_perf=pipe.plan_performance(),
                               cost_sharing=pipe.plan_cost_sharing(),
                               waterfall=pipe.dollar_waterfall(),
                               percentiles=pipe.billed_percentiles(),
                               billed_out=pipe.billed_outliers(),
                               dispersion=pipe.member_claim_dispersion(),
                               independence=pipe.plan_denial_independence(),
                               age_independence=pipe.age_band_denial_independence(),
                               status_ratios=pipe.status_payment_ratios(),
                               denial_cats=pipe.denial_categories(),
                               plan_denied_dollars=pipe.plan_denied_dollars(),
                               outliers=pipe.denial_rate_outliers(),
                               concentration=pipe.paid_concentration(),
                               stop_loss_years=pipe.stop_loss_by_service_year(),
                               oop_screen=pipe.out_of_pocket_screen(),
                               oop_plans=pipe.out_of_pocket_by_plan(),
                               oop_months=pipe.out_of_pocket_crossing_months(),
                               oop_watch=pipe.out_of_pocket_watch(),
                               oop_shift=pipe.out_of_pocket_stop_loss_shift(),
                               reason_shift=pipe.denial_reason_shift(),
                               stop_loss_drivers=pipe.stop_loss_drivers(),
                               paid_bridge=pipe.paid_change_bridge(),
                               stop_loss_watches=[pipe.stop_loss_watch(a) for a in (25000.0, 50000.0)],
                               stop_loss_plans=[pipe.stop_loss_by_plan(a) for a in (25000.0, 50000.0)],
                               stop_loss_lookbacks=[pipe.stop_loss_lookback(a) for a in (25000.0, 50000.0)],
                               stop_loss_duplicates=[pipe.stop_loss_duplicate_exposure(a) for a in (25000.0, 50000.0)],
                               stop_loss_crossers=[pipe.stop_loss_new_crossers(a) for a in (25000.0, 50000.0)],
                               discounts=pipe.procedure_discounts(),
                               diagnoses=pipe.diagnosis_summary(),
                               month_dist=pipe.month_distribution(),
                               origin_mix=pipe.origin_mix_by_month(),
                               age_denials=pipe.denials_by_age_band(),
                               member_denials=pipe.member_denial_experience(),
                               plan_intervals=pipe.plan_denial_intervals(),
                               plan_age=pipe.plan_age_matrix(),
                               denial_matrix=pipe.denial_rate_matrix(),
                               proc_screen=pipe.procedure_denial_screen(),
                               proc_intervals=pipe.procedure_denial_intervals(),
                               reason_mix_proc=pipe.denial_reason_mix_by_procedure(),
                               proc_costs=pipe.procedure_cost_sharing(),
                               dx_intervals=pipe.diagnosis_denial_intervals(),
                               dx_overall_rate=pipe.store_summary()["denial_rate"],
                               dx_proc_pairs=pipe.diagnosis_procedure_pairs(),
                               reasons_by_month=pipe.denial_reasons_by_month(),
                               year_view_note=pipe.year_view_note(),
                               statuses=pipe.status_breakdown(),
                               member_dist=pipe.member_claim_distribution(),
                               dup_leakage=pipe.duplicate_leakage(),
                               size_bands=pipe.claim_size_bands(),
                               reconciliation=reconciliation,
                               origins=pipe.origin_counts(),
                               per_member=pipe.plan_per_member(),
                               repeat_denials=pipe.repeat_denial_members(),
                               denial_followup=pipe.denial_followups(),
                               denied_dollars=pipe.denied_dollars_by_reason(),
                               denial_procs=pipe.procedures_by_denial_reason(),
                               gates=[(n, len(i)) for n, i in gates],
                               procedures=pipe.procedure_summary(),
                               utilization=pipe.high_utilizers(),
                               age_bands=pipe.age_band_costs(),
                               reasons_by_plan=pipe.denial_reasons_by_plan(),
                               duplicates=pipe.potential_duplicates(),
                               trend=[t for t in pipe.monthly_trend()
                                      if t["month"] < today.strftime("%Y-%m")]),
        encoding="utf-8",
    )
    if report.plot_monthly_financials(monthly, REPORTS / "monthly_financials.png",
                                      snapshot_date=today, latest_service_date=latest_service_date):
        print("wrote financials chart")
    # A share this small keeps every member with at least a cent paid.
    if report.plot_member_paid_distribution(pipe.stop_loss_watch(50000.0, 1e-7),
                                            REPORTS / "member_paid_distribution.png"):
        print("wrote member paid chart")
    if report.plot_cost_share_distribution(pipe.member_cost_shares(), REPORTS / "cost_share_distribution.png"):
        print("wrote cost share chart")
    if report.plot_paid_concentration(pipe.paid_curve(), REPORTS / "paid_concentration.png"):
        print("wrote concentration chart")
    if report.plot_plan_denial_rates(pipe.plan_performance(), REPORTS / "plan_denial_rates.png"):
        print("wrote plan denial chart")
    if report.plot_size_bands(pipe.claim_size_bands(), REPORTS / "size_bands.png"):
        print("wrote size band chart")
    if report.plot_age_band_costs(pipe.age_band_costs(), REPORTS / "age_band_costs.png"):
        print("wrote age band chart")
    if report.plot_dollar_waterfall(pipe.dollar_waterfall(), REPORTS / "dollar_waterfall.png"):
        print("wrote dollar waterfall chart")
    if report.plot_monthly_denial_rate(monthly, REPORTS / "monthly_denial_rate.png",
                                       snapshot_date=today, latest_service_date=latest_service_date):
        print("wrote monthly denial rate chart")
    if report.plot_paid_change_bridge(pipe.paid_change_bridge(), REPORTS / "paid_change_bridge.png", as_of=today):
        print("wrote paid change chart")
    if report.plot_procedure_denial_intervals(pipe.procedure_denial_intervals(),
                                              REPORTS / "procedure_denial_intervals.png"):
        print("wrote procedure interval chart")
    if report.plot_denial_matrix(pipe.denial_rate_matrix(), REPORTS / "denial_matrix.png"):
        print("wrote denial matrix chart")
    if report.plot_denied_dollars_by_month(pipe.denied_dollars_by_reason_month(),
                                           REPORTS / "denied_dollars_by_month.png", as_of=today):
        print("wrote denied dollars by month chart")
    if report.plot_denial_categories(pipe.denial_categories(), REPORTS / "denial_categories.png"):
        print("wrote denial category chart")
    if report.plot_denial_aging(denial_aging(rows, today), REPORTS / "denial_aging.png", today):
        print("wrote denial aging chart")
    if report.plot_denial_reasons(reasons, REPORTS / "denial_reasons.png"):
        print("wrote denial chart")
    print("wrote reports/claims_report.md")
    return 1 if issues else 0


def cli(args: list[str], root: Path | None = None, now: dt.datetime | None = None) -> int:
    """Parse arguments before touching the store or reports."""
    parser = argparse.ArgumentParser(description="Update the synthetic claims store and report.",
                                     allow_abbrev=False)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--report-only", action="store_true", help="Rebuild reports without adding a batch.")
    mode.add_argument("--force", action="store_true", help="Add a batch even within the repeat-guard window.")
    options = parser.parse_args(args)
    return main(root=root, report_only=options.report_only, now=now,
                min_hours=0.0 if options.force else MIN_HOURS_BETWEEN_BATCHES)


if __name__ == "__main__":
    sys.exit(cli(sys.argv[1:]))
