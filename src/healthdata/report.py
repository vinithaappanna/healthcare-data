"""Render the markdown report and charts from pipeline marts."""
from __future__ import annotations

import calendar
import datetime as dt
import textwrap
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

from .claims import SERVICE_SPREAD_DAYS
from .pipeline import INVALID_SERVICE_MONTH


MONTH_NOTE = ("Monthly counts here are shaped by the synthetic generator (daily batches spread service "
              "dates over the trailing 90 days; months before that are a sparse backfill), not evidence "
              "of utilization trends. Months are also filled by batches from different data origins with "
              "different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).")



def still_filling_through(month: str, as_of: dt.date | None) -> dt.date | None:
    """The last batch date that can still add claims to a service month, when
    that date has not passed on `as_of`; otherwise None. A batch spreads service
    dates over the SERVICE_SPREAD_DAYS ending on its own date."""
    if as_of is None or month == INVALID_SERVICE_MONTH:
        return None
    year, number = int(month[:4]), int(month[5:7])
    last = dt.date(year, number, calendar.monthrange(year, number)[1]) + dt.timedelta(days=SERVICE_SPREAD_DAYS - 1)
    return last if as_of <= last else None


def partial_month_note(month: str, snapshot_date: dt.date | None,
                       latest_service_date: dt.date | None) -> str:
    """Label an open month, one whose records end before month-end, or one later
    batches can still add to.

    A service date marks a record in the store, not proof of coverage.
    """
    if snapshot_date is not None and month == snapshot_date.strftime("%Y-%m"):
        note = f"{month} is month to date"
    elif (latest_service_date is not None and month == latest_service_date.strftime("%Y-%m")
          and latest_service_date.day < calendar.monthrange(latest_service_date.year, latest_service_date.month)[1]):
        note = f"{month} records stop before month-end"
    elif through := still_filling_through(month, snapshot_date):
        note = f"{month} can still gain claims from later batches through {through.isoformat()}"
    else:
        return ""
    if latest_service_date is not None and month == latest_service_date.strftime("%Y-%m"):
        note += f" (latest stored service date: {latest_service_date.isoformat()})"
    return note


STAR = "\\*"          # an escaped asterisk in a markdown table cell


def unfinished_tail(months: list[str], snapshot_date: dt.date | None,
                    latest_service_date: dt.date | None) -> tuple[list[str], str]:
    """The run of months at the end of `months` that are not settled, and one
    note covering them. Marking only the last month would drop the label from a
    month that is still filling as soon as a newer month gets its first claim."""
    tail: list[str] = []
    for month in reversed(months):
        if not partial_month_note(month, snapshot_date, latest_service_date):
            break
        tail.insert(0, month)
    if not tail:
        return [], ""
    note = partial_month_note(tail[-1], snapshot_date, latest_service_date)
    if len(tail) > 1:
        earlier = tail[0] if len(tail) == 2 else f"{tail[0]} to {tail[-2]}"
        note = f"{earlier} can still gain claims from later batches; {note}"
    return tail, note


def render_markdown(monthly: list[dict], denial_reasons: list[tuple[str, int]],
                    plan_mix: list[tuple[str, int]], total_claims: int,
                    generated_at: dt.datetime | None = None,
                    plan_perf: list[dict] | None = None,
                    procedures: list[dict] | None = None,
                    utilization: dict | None = None,
                    age_bands: list[dict] | None = None,
                    reasons_by_plan: dict | None = None,
                    duplicates: list[dict] | None = None,
                    trend: list[dict] | None = None,
                    cost_sharing: list[dict] | None = None,
                    waterfall: dict | None = None,
                    percentiles: list[dict] | None = None,
                    billed_out: list[dict] | None = None,
                    dispersion: dict | None = None,
                    independence: dict | None = None,
                    age_independence: dict | None = None,
                    status_ratios: list[dict] | None = None,
                    denial_cats: list[dict] | None = None,
                    plan_denied_dollars: list[dict] | None = None,
                    outliers: list[dict] | None = None,
                    concentration: dict | None = None,
                    stop_loss_years: dict | None = None,
                    stop_loss_watches: list[dict] | None = None,
                    reason_shift: dict | None = None,
                    year_view_note: str = "",
                    paid_bridge: dict | None = None,
                    stop_loss_drivers: dict | None = None,
                    stop_loss_crossers: list[dict] | None = None,
                    stop_loss_plans: list[dict] | None = None,
                    stop_loss_lookbacks: list[dict] | None = None,
                    stop_loss_duplicates: list[dict] | None = None,
                    gates: list[tuple[str, int]] | None = None,
                    denial_procs: list[dict] | None = None,
                    discounts: list[dict] | None = None,
                    denied_dollars: list[dict] | None = None,
                    repeat_denials: list[dict] | None = None,
                    per_member: list[dict] | None = None,
                    origins: dict | None = None,
                    reconciliation: list[dict] | None = None,
                    size_bands: list[dict] | None = None,
                    dup_leakage: dict | None = None,
                    member_dist: list[dict] | None = None,
                    statuses: list[dict] | None = None,
                    diagnoses: list[dict] | None = None,
                    dx_proc_pairs: list[dict] | None = None,
                    reasons_by_month: list[dict] | None = None,
                    month_dist: list[dict] | None = None,
                    origin_mix: dict | None = None,
                    age_denials: list[dict] | None = None,
                    member_denials: dict | None = None,
                    plan_intervals: list[dict] | None = None,
                    plan_age: dict | None = None,
                    denial_matrix: dict | None = None,
                    proc_screen: dict | None = None,
                    proc_intervals: dict | None = None,
                    reason_mix_proc: dict | None = None,
                    proc_costs: dict | None = None,
                    dx_intervals: list[dict] | None = None,
                    dx_overall_rate: float | None = None,
                    snapshot_date: dt.date | None = None,
                    latest_service_date: dt.date | None = None,
                    denial_followup: dict | None = None,
                    oop_screen: dict | None = None,
                    oop_shift: dict | None = None,
                    oop_plans: dict | None = None,
                    oop_months: dict | None = None,
                    oop_watch: dict | None = None) -> str:
    generated_at = generated_at or dt.datetime.now(dt.timezone.utc)
    total_paid = sum(m["paid"] for m in monthly)
    total_billed = sum(m["billed"] for m in monthly)
    # The pipeline supplies exact counts. For older callers passing only a
    # rounded rate, avoid truncating products just below a whole count.
    denied = sum(m["denied"] if "denied" in m else round(m["denial_rate"] * m["claims"])
                 for m in monthly)
    dated = [m for m in monthly if m["month"] != INVALID_SERVICE_MONTH]
    invalid = sum(m["claims"] for m in monthly if m["month"] == INVALID_SERVICE_MONTH)
    tail, coverage = unfinished_tail([m["month"] for m in dated], snapshot_date, latest_service_date)
    lines = [
        "# Healthcare Data - claims pipeline report",
        "",
        f"Generated {generated_at:%Y-%m-%d %H:%M} UTC. "
        "All data is synthetic - no real member, patient or plan information.",
        "",
        f"**{total_claims} claims** in store. "
        f"Billed ${total_billed:,.0f}, paid ${total_paid:,.0f}, "
        f"denied {denied} overall.",
        "",
        *([year_view_note, ""] if year_view_note else []),
        "## Monthly financials",
        "",
        MONTH_NOTE + (f" {coverage}. Do not compare "
                      + ("those totals" if len(tail) > 1 else "that total") + " with a full month."
                      + (" Marked \\* below." if coverage else "") if coverage else ""),
        "",
        "| Month | Claims | Billed | Allowed | Paid | Denial rate |",
        "| --- | ---: | ---: | ---: | ---: | ---: |",
    ]
    for m in monthly:
        lines.append(
            f"| {m['month']}{STAR if m['month'] in tail else ''} | {m['claims']} | ${m['billed']:,.0f} | "
            f"${m['allowed']:,.0f} | ${m['paid']:,.0f} | {m['denial_rate']:.1%} |"
        )
    if invalid:
        lines += ["", f"Claims with invalid service dates ({invalid:,}) are included in the totals above "
                  "but excluded from the monthly chart and trend."]
    if month_dist:
        lines += ["", "## Service-date distribution", "",
                  "Share of stored claims per service month. Generator-shaped: new batches spread dates over "
                  "90 days and older single-date batches were redistributed, so months before the spread are thin "
                  "backfill. A quality gate caps any month at 50%. The date count shows calendar dates with at least "
                  "one stored claim, not extract completeness or enrollment. Claims with invalid service dates "
                  "are counted separately and included in the share denominator.", "",
                  "| Month | Claims | Share | Dates with claims / calendar days |", "| --- | ---: | ---: | ---: |"]
        for m in month_dist:
            star = " (largest)" if m["largest"] else ""
            span = f"{m['dates_with_claims']} / {m['calendar_days']}" if m.get("calendar_days") else "n/a"
            lines.append(f"| {m['month']}{star} | {m['claims']} | {m['share']:.1%} | {span} |")
    if origin_mix and (origin_mix.get("months") or any(origin_mix.get(k) for k in (
            "excluded_invalid_service_date", "excluded_outcome_selected", "excluded_below_month_volume"))):
        lines += ["", "## Service months by data origin", "",
                  f"Claims and denial rate per month split by data-origin family (months under {origin_mix.get('min_claims', 30)} claims omitted). "
                  "Origins differ in base rate, so a change in a monthly rate can come from the mix of batches "
                  "rather than from time. " + ("The mix shifts a lot across these months. " if origin_mix.get("mixed") else "")
                  + "Historical rows are preserved as ingested.", "",
                  f"Excluded claims: {origin_mix.get('excluded_invalid_service_date', 0):,} with invalid service dates, "
                  f"{origin_mix.get('excluded_outcome_selected', 0):,} tagged based on denial outcome, and "
                  f"{origin_mix.get('excluded_below_month_volume', 0):,} in months below the volume floor.", "",
                  "| Month | Origin family | Claims | Share of month | Denial rate |", "| --- | --- | ---: | ---: | ---: |"]
        for m in origin_mix.get("months", []):
            for fam, v in m["families"].items():
                lines.append(f"| {m['month']} | {fam} | {v['claims']} | {v['share']:.1%} | {v['denial_rate']:.1%} |")
    if diagnoses:
        lines += ["", "## Top diagnoses by paid amount", "",
                  "Illustrative code list, not authoritative coding; synthetic data.", "",
                  "| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |",
                  "| --- | --- | ---: | ---: | ---: | ---: |"]
        for d in diagnoses:
            lines.append(f"| {d['code']} | {d['description']} | {d['claims']} | "
                         f"${d['avg_billed']:,.0f} | ${d['paid']:,.0f} | {d['denial_rate']:.1%} |")
    if dx_intervals:
        flagged = sum(1 for r in dx_intervals if r["differs_from_overall"])
        benchmark = (f"overall denial rate ({dx_overall_rate:.1%})"
                     if dx_overall_rate is not None else "overall denial rate")
        lines += ["", "## Diagnosis denial rates with intervals", "",
                  f"{len(dx_intervals)} diagnosis codes with 30+ claims, 95% Wilson intervals against the "
                  f"{benchmark}. {flagged} code(s) have an interval that excludes the overall rate. "
                  "The intervals treat claims from the same member as independent, and the screen does not "
                  "adjust for checking multiple codes. Flags are prompts to look, not findings. "
                  "Codes are illustrative. Up to 10 codes shown, ordered by claim count.", "",
                  "| Diagnosis | Claims | Denial rate | 95% interval | Differs from overall |",
                  "| --- | ---: | ---: | --- | --- |"]
        for r in dx_intervals[:10]:
            lines.append(f"| {r['code']} | {r['claims']} | {r['denial_rate']:.1%} | "
                         f"{r['low']:.1%} to {r['high']:.1%} | "
                         f"{'yes' if r['differs_from_overall'] else 'no'} |")
    if dx_proc_pairs:
        lines += ["", "## Most common diagnosis/procedure pairs", "",
                  "Pairs come from independent synthetic draws: this shows the generator's mix, "
                  "not clinical practice. Illustrative codes.", "",
                  "| Diagnosis | Procedure | Claims | Denial rate | Paid |",
                  "| --- | --- | ---: | ---: | ---: |"]
        for d in dx_proc_pairs:
            lines.append(f"| {d['diagnosis']} | {d['procedure']} | {d['claims']} | "
                         f"{d['denial_rate']:.1%} | ${d['paid']:,.0f} |")
    if statuses:
        lines += ["", "## Claim status breakdown", "",
                  "| Status | Claims | Share | Billed | Paid |", "| --- | ---: | ---: | ---: | ---: |"]
        for st in statuses:
            lines.append(f"| {st['status']} | {st['claims']} | {st['share']:.1%} | "
                         f"${st['billed']:,.0f} | ${st['paid']:,.0f} |")
    if reasons_by_month:
        lines += ["", "## Leading denial reason by month", "",
                  "![Denied billed dollars by month](denied_dollars_by_month.png)", "",
                  "Counts include denied claims with a recorded reason and a valid service date. Months with fewer than 10 "
                  "such records are omitted. The synthetic generator shapes service-month volumes; older backfill is sparse.", "",
                  "| Month | Denials | Leading reason | Share of denials |",
                  "| --- | ---: | --- | ---: |"]
        for m in reasons_by_month:
            lines.append(f"| {m['month']} | {m['denials']} | {m['top_reason']} | {m['top_share']:.1%} |")
    lines += ["", "## Denial reasons", ""]
    for reason, count in denial_reasons:
        lines.append(f"- {reason} ({count})")
    lines += ["", "## Plan mix", ""]
    for plan, count in plan_mix:
        lines.append(f"- {plan}: {count}")
    if plan_perf:
        lines += ["", "## Plan performance", "",
                  "| Plan | Claims | Denial rate | Paid / billed |",
                  "| --- | ---: | ---: | ---: |"]
        for r in plan_perf:
            lines.append(f"| {r['plan']} | {r['claims']} | {r['denial_rate']:.1%} | "
                         f"{r['paid_to_billed']:.1%} |")
        lines += ["", "![Denial rate by plan type](plan_denial_rates.png)"]
    if cost_sharing:
        lines += ["", "## Cost sharing by plan (non-denied claims)", "",
                  "Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. "
                  "Illustrative synthetic rules, not real benefit design.", "",
                  "| Plan | Claims | Network discount | Member cost share |",
                  "| --- | ---: | ---: | ---: |"]
        for r in cost_sharing:
            lines.append(f"| {r['plan']} | {r['claims']} | {r['network_discount']:.1%} | "
                         f"{r['member_cost_share']:.1%} |")
    if waterfall and waterfall.get("billed"):
        w = waterfall
        lines += ["", "## Where billed dollars go", "",
                  "Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, "
                  "member share and plan paid. Synthetic data; illustrative rules, not real benefit design.", "",
                  "| Component | Dollars | Share of billed |", "| --- | ---: | ---: |"]
        for label, key in (("Denied billed", "denied_billed"), ("Network discount", "network_discount"),
                           ("Member share", "member_share"), ("Plan paid", "plan_paid")):
            lines.append(f"| {label} | ${w[key]:,.2f} | {w['shares'][key]:.1%} |")
        lines.append(f"| Total billed | ${w['billed']:,.2f} | 100.0% |")
        lines.append(f"\nUnreconciled difference: ${w['unreconciled']:,.2f}.")
        lines += ["", "![Where billed dollars go](dollar_waterfall.png)"]
    if percentiles:
        lines += ["", "## Billed amount percentiles by plan", "",
                  "Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). "
                  "Synthetic, generator-shaped amounts, not real charge patterns.", "",
                  "| Plan | Claims | Median | P90 | P99 |", "| --- | ---: | ---: | ---: | ---: |"]
        for r in percentiles:
            lines.append(f"| {r['plan']} | {r['claims']} | ${r['p50']:,.2f} | ${r['p90']:,.2f} | ${r['p99']:,.2f} |")
    if independence and "chi2" in independence:
        i = independence
        lines += ["", "## Plan vs denial: independence test", "",
                  f"Chi-square test of plan type against denied/not denied over {i['claims']} claims: "
                  f"chi2 = {i['chi2']}, df = {i['df']}, p = {i['p_value']}. Plan is a synthetic label drawn independently of "
                  "denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the "
                  "result describes this store, not only the design. A large p-value is not evidence of fairness or equal "
                  "treatment, and a small one would point to a data or generator problem, not real plan behavior."]
    if age_independence and "chi2" in age_independence:
        a = age_independence
        lines += ["", "## Age band vs denial: independence test", "",
                  f"Chi-square test of age band against denied/not denied over {a['claims']} claims: "
                  f"chi2 = {a['chi2']}, df = {a['df']}, p = {a['p_value']}. Age band is a synthetic label and denial status "
                  "is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin "
                  "rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness "
                  "or equal treatment, and a small one would point to a data or generator problem."]
    if dispersion and "ratio" in dispersion:
        d = dispersion
        lines += ["", "## Claims per member: dispersion", "",
                  f"Across {d['members']} members with claims: mean {d['mean_claims']}, variance {d['variance']}, "
                  f"variance-to-mean ratio {d['ratio']}. A ratio near 1 matches random assignment; well above 1 would mean claims cluster "
                  "on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim "
                  "members are invisible and this is indicative only."]
    if billed_out:
        lines += ["", "## Highest billed amounts relative to procedure median", "",
                  "Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). "
                  "The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.", "",
                  "| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |", "| --- | --- | ---: | ---: | ---: |"]
        for r in billed_out:
            lines.append(f"| {r['claim_id']} | {r['procedure']} | {r['billed']:,.2f} | {r['procedure_median']:,.2f} | {r['ratio']}x |")
    if plan_denied_dollars:
        lines += ["", "## Denied dollars by plan", "",
                  "Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. "
                  "A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.", "",
                  "| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |",
                  "| --- | ---: | ---: | ---: | ---: |"]
        for r in plan_denied_dollars:
            lines.append(f"| {r['plan']} | {r['claims']} | {r['denial_rate']:.1%} | "
                         f"{r['denied_billed']:,.2f} | {r['denied_dollar_share']:.1%} |")
    if denial_cats:
        lines += ["", "## Denials by broad category", "",
                  "Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). "
                  "Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.", "",
                  "| Category | Denied claims | Share | Billed ($) |", "| --- | ---: | ---: | ---: |"]
        for r in denial_cats:
            lines.append(f"| {r['category']} | {r['claims']} | {r['share']:.1%} | {r['billed']:,.2f} |")
        lines += ["", "![Denials by broad category](denial_categories.png)"]
    if status_ratios:
        lines += ["", "## Payment ratios by claim status", "",
                  "Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. "
                  "In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so "
                  "it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.", "",
                  "| Status | Claims | Priced | Paid/allowed | Allowed/billed |", "| --- | ---: | ---: | ---: | ---: |"]
        for r in status_ratios:
            lines.append(f"| {r['status']} | {r['claims']} | {r['priced']} | {r['paid_to_allowed']:.1%} | {r['allowed_to_billed']:.1%} |")
    if outliers is not None:
        lines += ["", "## Denial-rate outliers (plan x month)", "",
                  "Cells whose denial rate is at least 2 binomial standard errors from the rate across all claims with valid "
                  "service dates. Cells under 20 claims contribute to that overall rate but are not screened. "
                  "The screen treats claims as independent and does not adjust for testing many cells. "
                  "Flags are prompts to investigate, not findings. " + MONTH_NOTE]
        if outliers:
            lines += ["", "| Plan | Month | Claims | Denial rate | Overall | z |",
                      "| --- | --- | ---: | ---: | ---: | ---: |"]
            for o in outliers:
                lines.append(f"| {o['plan']} | {o['month']} | {o['claims']} | {o['denial_rate']:.1%} | "
                             f"{o['overall_rate']:.1%} | {o['z']:+.2f} |")
        else:
            lines += ["", "No plan/month cells outside the screen."]
    if denied_dollars:
        lines += ["", "## Denied dollars by reason", "",
                  "Billed amount on denied claims. A reason with few claims can still "
                  "carry a large share when it lands on expensive procedures. Synthetic, illustrative.", "",
                  "| Reason | Claims | Billed | Share | Avg billed |",
                  "| --- | ---: | ---: | ---: | ---: |"]
        for d in denied_dollars:
            lines.append(f"| {d['reason']} | {d['claims']} | ${d['billed']:,.0f} | "
                         f"{d['share']:.1%} | ${d['avg_billed']:,.0f} |")
    if dup_leakage and (dup_leakage["groups"] or dup_leakage["unsupported_duplicate_denials"]):
        d = dup_leakage
        lines += ["", "## Duplicate-claim leakage screen", "",
                  "In each same member/procedure/date group the first claim is the original. "
                  "A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are "
                  "chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, "
                  "most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.", "",
                  f"- Groups with repeats: {d['groups']} ({d['later_claims']} later claims)",
                  f"- Later claims denied as duplicate: {d['caught']}",
                  f"- Later claims still paid: {d['leaked_claims']} (${d['leaked_paid']:,.0f} to review)",
                  f"- Claims denied as duplicate with no matching original: {d['unsupported_duplicate_denials']}"]
        none = d.get("leaked_without_earlier_paid")
        if none and d["leaked_claims"]:
            lines.append(f"- Of the later paid claims, {d['leaked_claims'] - none['claims']} "
                         f"(${d['leaked_paid'] - none['paid']:,.0f}) follow an earlier paid claim in the group; "
                         f"{none['claims']} (${none['paid']:,.0f}) have no earlier paid claim, so they are not a second "
                         "payment in this store")
        if "duplicate_denials_nothing_paid" in d:
            lines += [f"- Duplicate denials where no claim on that member/procedure/date has any paid amount: "
                      f"{d['duplicate_denials_nothing_paid']} claims in {d['nothing_paid_groups']} groups "
                      f"(${d['nothing_paid_billed']:,.0f} billed)", "",
                      "The last line includes single-claim groups counted above, so do not add them. It is a prompt to check "
                      "the denial, not evidence it was wrong: an original could sit outside this store. Billed is not an amount owed."]
            if d.get("nothing_paid_by_other_claim"):
                lines += ["", "What else is on those service keys (one row per group):", "",
                          "| Other claims in the group | Groups |", "| --- | ---: |"]
                lines += [f"| {label} | {n} |" for label, n in
                          sorted(d["nothing_paid_by_other_claim"].items(), key=lambda kv: (-kv[1], kv[0]))]
                lines += ["", "An earlier denial for another reason may explain a repeat being marked duplicate. "
                          "These claims are not linked, and claim order here does not show which came first."]
        if d.get("leaked_by_billed_match"):
            lines += ["", "Which to look at first: later paid claims that follow an earlier paid claim, by whether the "
                      "billed amount matches one of those earlier claims. A match is a stronger reason to check, not "
                      "proof. A different amount does not clear a claim. The synthetic generator copies billed and "
                      "diagnosis into its deliberate repeats, so this split is not a real-world duplicate rate.", "",
                      "| Compared with earlier paid claims | Later paid claims | Paid to review |",
                      "| --- | ---: | ---: |"]
            lines += [f"| {m['match']} | {m['claims']} | ${m['paid']:,.0f} |" for m in d["leaked_by_billed_match"]]
        if d.get("leaked_by_procedure"):
            lines += ["", "Where the later paid dollars sit, by procedure. Later means a higher claim ID in the same "
                      "group. Paid is what to review, not a confirmed overpayment. Claim list: "
                      "`python scripts/query.py duppaid --csv`.", "",
                      "| Procedure | Later paid claims | Paid to review | Share of paid to review |",
                      "| --- | ---: | ---: | ---: |"]
            lines += [f"| {p['procedure']} | {p['claims']} | ${p['paid']:,.0f} | "
                      f"{(p['paid'] / d['leaked_paid'] if d['leaked_paid'] else 0):.1%} |"
                      for p in d["leaked_by_procedure"]]
    if member_dist and any(b["members"] for b in member_dist):
        lines += ["", "## Members by number of claims", "",
                  "How many claims each synthetic member has, and where paid dollars sit. "
                  "Members with no claims are not visible (no enrollment data). Illustrative.", "",
                  "| Claims per member | Members | % of members | Paid | % of paid |",
                  "| --- | ---: | ---: | ---: | ---: |"]
        for b in member_dist:
            lines.append(f"| {b['bucket']} | {b['members']} | {b['member_share']:.1%} | "
                         f"${b['paid']:,.0f} | {b['paid_share']:.1%} |")
    if size_bands and any(b["claims"] for b in size_bands):
        lines += ["", "## Claims by billed-amount band", "",
                  "Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.", "",
                  "![Claims vs paid by billed band](size_bands.png)", "",
                  "| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |",
                  "| --- | ---: | ---: | ---: | ---: | ---: |"]
        for b in size_bands:
            lines.append(f"| {b['band']} | {b['claims']} | {b['claim_share']:.1%} | ${b['paid']:,.0f} | "
                         f"{b['paid_share']:.1%} | {b['denial_rate']:.1%} |")
    if reconciliation:
        bad = [r for r in reconciliation if not r["ok"]]
        lines += ["", "## Aggregate reconciliation", "",
                  ("Every view accounts for the whole store." if not bad else
                   f"**{len(bad)} view(s) do not match the store.**"), "",
                  "| Check | View | Store | Match |", "| --- | ---: | ---: | :---: |"]
        for r in reconciliation:
            lines.append(f"| {r['check']} | {r['view']:,} | {r['store']:,} | {'yes' if r['ok'] else '**NO**'} |")
    if origins and any(k != "generated" for k in origins):
        lines += ["", "## Data provenance", "",
                  "`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are "
                  "older synthetic history that was repaired in place (one plan and age band per member, "
                  "no age-implausible procedure or diagnosis, and \"duplicate claim\" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the "
                  "current rules. Tagged counts are conservative, not an exact count of changed rows: the whole "
                  "B05 batch is tagged even if a few of its rows already matched. Plan and age band are "
                  "labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks "
                  "service dates redistributed over the trailing 90 days (only service_date moved; see "
                  "docs/service-date-redistribution.md). All of it is synthetic.", "",
                  "| Origin | Claims |", "| --- | ---: |"]
        for k, n in origins.items():
            lines.append(f"| {k} | {n} |")
    if per_member:
        lines += ["", "## Cost per member by plan", "",
                  "Distinct synthetic members, claims and paid dollars per member in the store. "
                  "Not a true PMPM: there is no enrollment data. Illustrative only.", "",
                  "| Plan | Members | Claims | Claims / member | Paid / member |",
                  "| --- | ---: | ---: | ---: | ---: |"]
        for d in per_member:
            lines.append(f"| {d['plan']} | {d['members']} | {d['claims']} | "
                         f"{d['claims_per_member']:.2f} | ${d['paid_per_member']:,.0f} |")
    if repeat_denials:
        lines += ["", "## Members with repeated denials", "",
                  "Synthetic member ids with the most denied claims. Illustrative only: "
                  "the data is random, so this shows the report shape, not a real pattern.", "",
                  "| Member | Claims | Denied | Denial rate |", "| --- | ---: | ---: | ---: |"]
        for d in repeat_denials:
            lines.append(f"| {d['member']} | {d['claims']} | {d['denied']} | {d['denial_rate']:.1%} |")
    if denial_followup and denial_followup["fixed_window"]["latest_stored_service_date"]:
        window = denial_followup["fixed_window"]
        days = window["days"]
        lines += ["", f"## Later paid services after a denial: {days}-day view", "",
                  f"Latest stored service date: {window['latest_stored_service_date']}. The table excludes denials "
                  f"less than {days} calendar days before that date. A match is a paid claim for the same member and "
                  f"procedure on a strictly later service date within {days} days.", "",
                  "Claims are not linked; an observed match could be a new visit, not a resubmission or recovery. "
                  "The cutoff does not establish coverage or enrollment. Synthetic data only.", "",
                  "| Denial reason | Eligible denials | Recent denials excluded | Denials with later paid match | Share of eligible |",
                  "| --- | ---: | ---: | ---: | ---: |"]
        def append_followup_row(label, row):
            share = f"{row['share']:.2%}" if row['share'] is not None else "n/a"
            lines.append(f"| {label} | {row['eligible_denials']:,} | {row['excluded_recent_denials']:,} | "
                         f"{row['with_later_paid_within_window']:,} | {share} |")

        for row in denial_followup["fixed_window_by_reason"]:
            reason = row["reason"].replace("|", "\\|").replace("\n", " ").replace("\r", " ")
            append_followup_row(reason, row)
        append_followup_row("All reasons", window)
        if (reuse := denial_followup.get("fixed_window_match_reuse")) is not None:
            lines += ["", f"The {window['with_later_paid_within_window']:,} matched denials point to "
                      f"{reuse['distinct_paid_member_procedure_dates']:,} distinct nearest paid member/procedure/date keys. "
                      f"{reuse['paid_member_procedure_dates_matching_multiple_denials']:,} of those keys match more than "
                      f"one denial, covering {reuse['denials_sharing_a_paid_member_procedure_date']:,} denials. "
                      "A key is a grouping of service records, not a claim link or a count of visits."]
            if "denials_with_multiple_candidate_paid_dates" in reuse:
                lines += ["", f"{reuse['denials_with_multiple_candidate_paid_dates']:,} matched denials had more than "
                          f"one distinct candidate paid date within {days} days. The nearest date is used for timing; "
                          "that choice does not identify which paid claim, if any, relates to the denial."]
        if plans := denial_followup.get("fixed_window_by_plan"):
            lines += ["", "### By plan of the denied claim", "",
                      "Same eligible denials, split by the plan on the denied claim. The later match may carry a "
                      "different plan. Reason and month mix can differ between plans, so do not read a gap as a plan effect. "
                      "The 95% Wilson interval treats denials as independent, but members can have several, so it is likely "
                      "narrower than it should be. Overlapping intervals do not show that plans are the same.", "",
                      "| Plan | Eligible denials | Recent denials excluded | Denials with later paid match | Share of eligible | 95% interval |",
                      "| --- | ---: | ---: | ---: | ---: | ---: |"]
            for row in plans:
                append_followup_row(row["plan"], row)
                span = f"{row['low']:.1%} to {row['high']:.1%}" if row.get("low") is not None else "n/a"
                lines[-1] += f" {span} |"
        if horizons := denial_followup.get("fixed_window_cumulative"):
            lines += ["", "### Cumulative matches on the same eligible denials", "",
                      f"All rows use the same {days}-day eligible cohort. The shorter windows do not add recent "
                      "denials. A match at day 7 also counts at day 14 and day 30, so do not add the rows.", "",
                      "| Days after denied service | Eligible denials | Denials with later paid match | Share of eligible |",
                      "| ---: | ---: | ---: | ---: |"]
            for row in horizons:
                share = f"{row['share']:.2%}" if row['share'] is not None else "n/a"
                lines.append(f"| {row['days']} | {row['eligible_denials']:,} | {row['matches']:,} | {share} |")
        if months := denial_followup.get("fixed_window_by_service_month"):
            lines += ["", "### By service month of the denied claim", "",
                      "A later match can fall in a different month. Recent exclusions show how much of each "
                      "cohort is too close to the latest stored date for this comparison. n/a means no eligible "
                      "denials, not no matches. Earlier backfill is sparse, and cohorts may differ in mix. "
                      "Do not read these rates as a trend.", "",
                      "| Denied service month | Eligible denials | Recent denials excluded | Denials with later paid match | Share of eligible |",
                      "| --- | ---: | ---: | ---: | ---: |"]
            for row in months:
                append_followup_row(row["month"], row)
    if discounts:
        lines += ["", "## Allowed-to-billed ratio by procedure", "",
                  "Lowest ratios first (non-denied claims, procedures with enough volume). "
                  "A lower ratio means a bigger gap between billed charges and the allowed amount. "
                  "Synthetic and illustrative, not real contract rates.", "",
                  "| Procedure | Claims | Billed | Allowed | Allowed / billed |",
                  "| --- | ---: | ---: | ---: | ---: |"]
        for d in discounts:
            lines.append(f"| {d['procedure']} | {d['claims']} | ${d['billed']:,.0f} | "
                         f"${d['allowed']:,.0f} | {d['allowed_to_billed']:.1%} |")
    if concentration and concentration.get("tiers"):
        lines += ["", "## Paid-amount concentration", "",
                  f"Share of total paid ({concentration['claims']} claims) held by the largest claims. "
                  "Synthetic data, illustrative.", "",
                  "![Paid concentration curve](paid_concentration.png)", "",
                  "| Top claims | Count | Share of paid |", "| --- | ---: | ---: |"]
        for t in concentration["tiers"]:
            lines.append(f"| top {t['top_pct']:.0%} | {t['claims']} | {t['share_of_paid']:.1%} |")
        if concentration.get("gini") is not None:
            lines += ["", f"Gini coefficient of paid per claim: **{concentration['gini']:.3f}** "
                      "(0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0)."]
    if stop_loss_years and any(y["layers"] for y in stop_loss_years["years"]):
        lines += ["", "## Stop-loss sensitivity by service year", "",
                  "Paid dollars above a per-member attachment point, adding up each member's claims within one "
                  "service calendar year. Illustrative synthetic data: not a quote, contract terms or a forecast. "
                  "A year's months with claims and latest service date do not show the year is complete.", "",
                  "| Service year | Months with claims | Latest service date | Members | Attachment | Members above | "
                  "Paid above | Share of year's paid |",
                  "| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |"]
        for y in stop_loss_years["years"]:
            head = f"| {y['year']} | {y['months_with_claims']} | {y['latest_service_date']} | {y['members']} |"
            if not y["layers"]:
                lines.append(f"{head} not shown (too few members or nothing paid) | | | |")
            for layer in y["layers"]:
                lines.append(f"{head} ${layer['attachment']:,.0f} | {layer['members_above']} | "
                             f"${layer['excess_paid']:,.0f} | {layer['share_of_paid_above']:.1%} |")
        if stop_loss_years["claims_without_usable_date"]:
            lines += ["", f"{stop_loss_years['claims_without_usable_date']} claims without a usable service date are left out."]
    if stop_loss_watches and any(w["year"] for w in stop_loss_watches):
        first = next(w for w in stop_loss_watches if w["year"])
        lines += ["", "## Stop-loss watch list", "",
                  "![Paid per member with attachment lines](member_paid_distribution.png)", "",
                  f"Members by paid dollars in service year {first['year']}, latest stored service date "
                  f"{first['latest_service_date']}. Approaching means at least {first['watch_share']:.0%} of the attachment "
                  "but not above it. Illustrative synthetic data: not contract terms, and it does not predict who will "
                  "cross. Member list: `python scripts/query.py stopwatch --csv`.", "",
                  "| Attachment | Members above | Members approaching |", "| --- | ---: | ---: |"]
        for w in stop_loss_watches:
            if w["year"]:
                lines.append(f"| ${w['attachment']:,.0f} | {w['above']} | {w['approaching']} |")
    if oop_screen and oop_screen["years"]:
        lines += ["", "## Out-of-pocket limit screen", "", "![Cost share per member with limit lines](cost_share_distribution.png)", "",
                  "Each member's cost share (allowed minus paid on non-denied claims) added up within a service year and "
                  "compared with hypothetical annual limits. The synthetic generator applies no deductible or limit, so a "
                  "member above one is not an adjudication error. Denied claims are left out. A year may be only partly "
                  "covered. Not plan terms. Command: `python scripts/query.py oopscreen`.", "",
                  "| Service year | Members | Limit | Members above | Cost share above limit | Largest member cost share |",
                  "| --- | ---: | ---: | ---: | ---: | ---: |"]
        for y in oop_screen["years"]:
            for layer in y["layers"]:
                lines.append(f"| {y['year']} | {y['members']} | ${layer['limit']:,.0f} | {layer['members_above']} | "
                             f"${layer['cost_share_above']:,.0f} | ${y['largest_member_cost_share']:,.0f} |")
        if oop_screen["claims_without_usable_date"]:
            lines += ["", f"{oop_screen['claims_without_usable_date']} non-denied claims without a usable service date are left out."]
    if oop_plans and oop_plans["plans"]:
        lines += ["", "### Members above the limit by plan", "",
                  f"Service year {oop_plans['year']}, hypothetical ${oop_plans['limit']:,.0f} limit, with a 95% interval. "
                  "The generator applies no plan design, so differences between plan types here are not benefit "
                  "effects, and overlapping intervals are weak evidence of any difference. No enrollment data.", "",
                  "| Plan | Members with a non-denied claim | Above limit | Share above (95% interval) |",
                  "| --- | ---: | ---: | ---: |"]
        lines += [f"| {r['plan']} | {r['members']} | {r['above']} | {r['share']:.1%} ({r['low']:.1%} to {r['high']:.1%}) |"
                  for r in oop_plans["plans"]]
    if oop_watch and oop_watch["year"]:
        lines += ["", "### Members close to the limit", "",
                  f"Service year {oop_watch['year']}: {len(oop_watch['members'])} members have cost share of at least "
                  f"{oop_watch['watch_share']:.0%} of a hypothetical ${oop_watch['limit']:,.0f} limit and are not above "
                  "it. Being close does not predict crossing. Member list: `python scripts/query.py oopwatch --csv`."]
    if oop_months and oop_months["months"]:
        lines += ["", "### When members went above the limit", "",
                  f"Service year {oop_months['year']}, hypothetical ${oop_months['limit']:,.0f} limit, cost share added "
                  f"in service-date order through {oop_months['latest_service_date']}. Early months are sparse backfill "
                  "and the latest month may be partial, so the monthly counts are not a seasonal pattern or a forecast.",
                  "", "| Service month | Newly above | Above by month end |", "| --- | ---: | ---: |"]
        lines += [f"| {r['month']} | {r['newly_above']} | {r['above_by_month_end']} |" for r in oop_months["months"]]
    if oop_shift and oop_shift["rows"]:
        lines += ["", "## Out-of-pocket limit and stop-loss together", "",
                  f"Service year {oop_shift['year']}. What if the plan had absorbed cost share above a hypothetical "
                  "out-of-pocket limit? That amount is added to each member's paid dollars, then compared with the "
                  "stop-loss attachments. It assumes every such dollar counts toward the attachment, which a real "
                  "contract may not. Synthetic data; not plan or contract terms.", "",
                  "| Limit | Attachment | Members above: as paid | Members above: with limit | Dollars above: as paid | "
                  "Dollars above: with limit |", "| ---: | ---: | ---: | ---: | ---: | ---: |"]
        lines += [f"| ${r['limit']:,.0f} | ${r['attachment']:,.0f} | {r['members_before']} | {r['members_after']} | "
                  f"${r['excess_before']:,.0f} | ${r['excess_after']:,.0f} |" for r in oop_shift["rows"]]
    plan_views = [v for v in (stop_loss_plans or []) if v["plans"]]
    if plan_views:
        lines += ["", "## Members above an attachment by plan", "",
                  f"Service year {plan_views[0]['year']}. Share of members with a claim whose paid dollars are above "
                  "the attachment, with a 95% interval. Overlapping intervals are weak evidence of a real difference "
                  "between plans. There is no enrollment data, so this is not a rate per enrolled member. Synthetic "
                  "data; illustrative attachments.", "",
                  "| Attachment | Plan | Members with claims | Above | Share above (95% interval) | Paid above |",
                  "| --- | --- | ---: | ---: | ---: | ---: |"]
        for v in plan_views:
            lines += [f"| ${v['attachment']:,.0f} | {r['plan']} | {r['members']} | {r['above']} | {r['share']:.1%} "
                      f"({r['low']:.1%} to {r['high']:.1%}) | ${r['paid_above']:,.0f} |" for r in v["plans"]]
    lookbacks = [v for v in (stop_loss_lookbacks or []) if v["cutoff"]]
    if lookbacks:
        first = lookbacks[0]
        lines += ["", "## Who ended up above the attachment", "",
                  f"Members grouped by paid dollars for service through {first['cutoff']}, then checked for service "
                  f"through {first['latest']}. Approaching means at least {first['watch_share']:.0%} of the attachment "
                  "but not above it. This looks back by service date: claims for early dates were also added later, so "
                  "it is not what a watch list would have shown then, and the shares are not a forecast. Synthetic "
                  "data.", "",
                  "| Attachment | Position at cutoff | Members | Above by latest date | Share |",
                  "| --- | --- | ---: | ---: | ---: |"]
        for v in lookbacks:
            lines += [f"| ${v['attachment']:,.0f} | {g['at_cutoff']} | {g['members']} | {g['above_by_latest']} | "
                      f"{'n/a' if g['share'] is None else format(g['share'], '.1%')} |" for g in v["groups"]]
    what_ifs = [v for v in (stop_loss_duplicates or []) if v["year"]]
    if what_ifs:
        lines += ["", "## Stop-loss what-if: later paid repeats", "",
                  f"Service year {what_ifs[0]['year']}, with and without later paid claims that follow an earlier paid "
                  "claim on the same member, procedure and service date. Check these before counting the dollars toward "
                  "an attachment. Repeat services can be legitimate, so the second column is not a corrected figure. "
                  "Synthetic data; illustrative attachments.", "",
                  "| Attachment | Members above | Above without repeats | Paid above | Paid above without repeats |",
                  "| --- | ---: | ---: | ---: | ---: |"]
        lines += [f"| ${v['attachment']:,.0f} | {v['above']} | {v['above_without']} | ${v['paid_above']:,.0f} | "
                  f"${v['paid_above_without']:,.0f} |" for v in what_ifs]
        for v in what_ifs:
            if v["members"]:
                ids = ", ".join(m["member_id"] for m in v["members"][:10])
                more = len(v["members"]) - 10
                lines += ["", f"Above ${v['attachment']:,.0f} only with those claims: {ids}"
                          + (f" and {more} more" if more > 0 else "") + "."]
    crossers = [c for c in (stop_loss_crossers or []) if c["batch"]]
    if crossers:
        lines += ["", "## New above an attachment with the latest batch", "",
                  f"Members who are above the attachment in service year {crossers[0]['year']} only once batch "
                  f"{crossers[0]['batch']} is counted. A batch can carry back-dated service, so new means new to this "
                  "store, not newly incurred. Synthetic data; illustrative attachments, not a notification rule.", "",
                  "| Attachment | Member | Paid before batch | Added by batch | Paid now |",
                  "| --- | --- | ---: | ---: | ---: |"]
        for c in crossers:
            lines += [f"| ${c['attachment']:,.0f} | {m['member_id']} | ${m['paid_before']:,.0f} | "
                      f"${m['batch_paid']:,.0f} | ${m['paid_now']:,.0f} |" for m in c["members"]]
            if not c["members"]:
                lines.append(f"| ${c['attachment']:,.0f} | none | - | - | - |")
    if stop_loss_drivers and stop_loss_drivers["procedures"]:
        d = stop_loss_drivers
        lines += ["", "## What the dollars are for members above the attachment", "",
                  f"Members above ${d['attachment']:,.0f} paid in service year {d['year']}: {d['members_above']}, with "
                  f"${d['paid_above_group']:,.0f} paid in total (all of it, not only the part above the attachment). "
                  "The group is picked by paid dollars, so costly procedures are expected to lead it. It does not show "
                  "why anyone crossed. Top five procedures, synthetic data.", "",
                  "| Procedure | Paid for this group | Share of group's paid | Share of everyone else's paid | "
                  "Members in group with it |", "| --- | ---: | ---: | ---: | ---: |"]
        for p in d["procedures"][:5]:
            lines.append(f"| {p['procedure']} | ${p['paid_above_group']:,.0f} | {p['share_above_group']:.1%} | "
                         f"{p['share_rest']:.1%} | {p['members_above_with_it']} |")
    if denial_procs:
        lines += ["", "## Procedures behind the top denial reasons", "",
                  "| Denial reason | Denials | Top procedures (share of that reason) |",
                  "| --- | ---: | --- |"]
        for d in denial_procs:
            procs = ", ".join(f"{p['code']} ({p['share']:.0%})" for p in d["procedures"])
            lines.append(f"| {d['reason']} | {d['denials']} | {procs} |")
    if gates:
        failing = sum(1 for _n, c in gates if c)
        lines += ["", "## Data quality gates", "",
                  f"{len(gates) - failing} of {len(gates)} checks passed on this run.", "",
                  "| Check | Issues | Result |", "| --- | ---: | --- |"]
        for name, count in gates:
            lines.append(f"| {name} | {count} | {'pass' if not count else 'FAIL'} |")
    if procedures:
        lines += ["", "## Top procedures by paid amount", "",
                  "| Code | Claims | Avg billed | Paid | Denial rate |",
                  "| --- | ---: | ---: | ---: | ---: |"]
        for r in procedures:
            lines.append(f"| {r['code']} | {r['claims']} | ${r['avg_billed']:,.0f} | "
                         f"${r['paid']:,.0f} | {r['denial_rate']:.1%} |")
    if utilization and utilization.get("members_total"):
        lines += ["", "## Member utilization", "",
                  f"{utilization['high_utilizers']} of {utilization['members_total']} "
                  f"synthetic members have 3+ claims and account for "
                  f"{utilization['share_of_paid']:.1%} of paid dollars.", "",
                  "| Member | Claims | Paid |", "| --- | ---: | ---: |"]
        for r in utilization["top"]:
            lines.append(f"| {r['member_id']} | {r['claims']} | ${r['paid']:,.0f} |")
    if reasons_by_plan:
        lines += ["", "## Top denial reason by plan", "",
                  "| Plan | Denials | Top reason | Count |", "| --- | ---: | --- | ---: |"]
        for plan, reasons in reasons_by_plan.items():
            lines.append(f"| {plan} | {sum(c for _, c in reasons)} | {reasons[0][0]} | {reasons[0][1]} |")
    if plan_intervals:
        lines += ["", "## Plan denial rates with 95% intervals", "",
                  "Wilson score intervals. The generator draws denials at the same rate for every plan, so a plan "
                  "that sits clearly apart would point to a data or generator problem; overlap describes this store and is not "
                  "evidence of fairness. Claims are treated as independent although members hold many, so the intervals are "
                  "narrower than they should be. Plan labels carry no benefit realism.", "",
                  "| Plan | Claims | Denial rate | 95% interval | Differs from overall |",
                  "| --- | ---: | ---: | --- | --- |"]
        for r in plan_intervals:
            lines.append(f"| {r['plan']} | {r['claims']} | {r['denial_rate']:.1%} | "
                         f"{r['low']:.1%} to {r['high']:.1%} | {'yes' if r['differs_from_overall'] else 'no'} |")
    if plan_age and plan_age["rows"]:
        lines += ["", "## Average paid per claim: plan x age band", "",
                  f"Denied claims count as 0; cells under {plan_age['min_claims']} claims show '-'. "
                  "Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).", "",
                  "| Plan | " + " | ".join(plan_age["bands"]) + " |",
                  "| --- |" + " ---: |" * len(plan_age["bands"])]
        for r in plan_age["rows"]:
            lines.append(f"| {r['plan']} | " + " | ".join("-" if v is None else f"${v:,.0f}" for v in r["avg_paid"]) + " |")
    if denial_matrix and denial_matrix.get("max_gap_pp") is not None:
        m = denial_matrix
        lines += ["", "## Denial rate: plan x age band", "",
                  "![Denial rate by plan and age band](denial_matrix.png)", "",
                  f"Overall {m['overall_rate']:.1%}. The widest gap between two cells with {m['min_claims']}+ claims is "
                  f"{m['max_gap_pp']:.1f} points. With this many cells some gaps arrive by chance, and plan and age are "
                  "synthetic labels that the generator does not use to decide denials: prompts to look, not findings."]
    if proc_screen and proc_screen["tested"]:
        lines += ["", "## Procedure denial-rate screen", "",
                  f"{proc_screen['tested']} procedure codes with {proc_screen['min_claims']}+ claims tested against the overall "
                  f"denial rate ({proc_screen['overall']:.1%}) using 95% Wilson intervals. With this many tests an occasional hit is "
                  "expected by chance, and the generator uses one denial rate for every code: leads for review, not findings."]
        if proc_screen["hits"]:
            lines += ["", "| Procedure | Claims | Denial rate | 95% interval | Gap vs overall |",
                      "| --- | ---: | ---: | --- | ---: |"]
            for h in proc_screen["hits"]:
                lines.append(f"| {h['procedure']} | {h['claims']} | {h['denial_rate']:.1%} | "
                             f"{h['low']:.1%} to {h['high']:.1%} | {h['gap_pp']:+.1f} pp |")
        else:
            lines += ["", "No procedure's interval excludes the overall rate."]
    if proc_intervals and proc_intervals.get("procedures"):
        pi = proc_intervals
        lines += ["", "## Procedure denial rates with intervals", "",
                  "![Procedure denial rates](procedure_denial_intervals.png)", "",
                  f"{pi['codes_listed']} procedure codes with {pi['min_claims']}+ claims "
                  f"({pi['codes_below_min']} thinner codes counted, not listed), 95% Wilson intervals "
                  f"against the overall denial rate ({pi['overall_denial_rate']:.1%}). {pi['flagged']} code(s) "
                  "have an interval that excludes the overall rate. Claims are treated as independent although "
                  "members hold many, so the intervals are narrower than they should be, and with this many codes "
                  "an occasional flag arrives by chance: prompts to look, not findings. Codes are illustrative.",
                  "Top 10 by claim count.", "",
                  "| Procedure | Claims | Denial rate | 95% interval | Differs from overall |",
                  "| --- | ---: | ---: | --- | --- |"]
        for r in pi["procedures"][:10]:
            lines.append(f"| {r['procedure_code']} | {r['claims']} | {r['denial_rate']:.1%} | "
                         f"{r['low']:.1%} to {r['high']:.1%} | "
                         f"{'yes' if r['differs_from_overall'] else 'no'} |")
    if reason_mix_proc and "chi2" in reason_mix_proc:
        rm = reason_mix_proc
        small = ("The smallest expected cell count is below 5, so the p-value is approximate. "
                 if rm["small_cells"] else "")
        lines += ["", "## Denial-reason mix by procedure", "",
                  f"Among {rm['denied_claims']} denied claims, a chi-square test of the denial-reason mix across "
                  f"{rm['procedures']} procedure codes: chi2 = {rm['chi2']}, df = {rm['df']}, "
                  f"p = {rm['p_value']}, Cramer's V = {rm['cramers_v']}. " + small +
                  "A small p-value says the mix differs in this store, not why; a large one is not evidence "
                  "the mix is the same. Procedure codes are illustrative synthetic labels."]
    if proc_costs and proc_costs.get("procedures"):
        pc = proc_costs
        lines += ["", "## Cost sharing by procedure", "",
                  f"Non-denied claims only, dollar-weighted per procedure code ({pc['codes_listed']} codes with "
                  f"{pc['min_claims']}+ claims; {pc['codes_below_min']} thinner codes counted, not listed). "
                  "Highest member cost share first, top 10 shown. Illustrative synthetic metrics, not real "
                  "benefit design.", "",
                  "| Procedure | Claims | Network discount | Member cost share | Avg allowed |",
                  "| --- | ---: | ---: | ---: | ---: |"]
        for r in pc["procedures"][:10]:
            lines.append(f"| {r['procedure_code']} | {r['claims']} | {r['network_discount']:.1%} | "
                         f"{r['member_cost_share']:.1%} | ${r['avg_allowed']:,.0f} |")
    if member_denials and member_denials["members"]:
        lines += ["", "## Member denial experience", "",
                  f"Members with {member_denials['min_claims']}+ claims ({member_denials['members']}). "
                  "Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.", "",
                  "| Denials | Members | Share |", "| --- | ---: | ---: |"]
        for b in member_denials["buckets"]:
            lines.append(f"| {b['bucket']} | {b['members']} | {b['share']:.1%} |")
    if age_denials:
        lines += ["", "## Denials by age band", "",
                  "Age band is a synthetic per-member label with no clinical or benefit realism; "
                  "differences come from the generator's random draws.", "",
                  "| Age band | Claims | Denied | Denial rate | Top reason |",
                  "| --- | ---: | ---: | ---: | --- |"]
        for a in age_denials:
            lines.append(f"| {a['age_band']} | {a['claims']} | {a['denied']} | "
                         f"{a['denial_rate']:.1%} | {a['top_reason'] or '-'} |")
    if reason_shift and reason_shift.get("rows"):
        rs = reason_shift
        lines += ["", "## Denial-reason shift, latest two ended months", "",
                  f"Each reason's share of all claims, {rs['previous_month']} ({rs['previous_claims']:,} claims) to "
                  f"{rs['current_month']} ({rs['current_claims']:,} claims), with a 95% interval for the change. "
                  "Several reasons are tested at once without adjustment and claims from one member are treated as "
                  "independent, so read an interval that excludes zero as a prompt to look, not a finding. "
                  "Synthetic data.", "",
                  *([f"**{rs['current_month']} can still gain claims from later batches**, so its counts and these "
                     "changes are provisional.", ""]
                    if still_filling_through(rs["current_month"], snapshot_date) else []),
                  f"| Reason | {rs['previous_month']} | {rs['current_month']} | Change (points) | 95% interval (points) |",
                  "| --- | ---: | ---: | ---: | ---: |"]
        for r in rs["rows"]:
            lines.append(f"| {r['reason']} | {r['previous']} ({r['previous_share']:.2%}) | "
                         f"{r['current']} ({r['current_share']:.2%}) | {r['change'] * 100:+.2f} | "
                         f"{r['low'] * 100:+.2f} to {r['high'] * 100:+.2f} |")
    if paid_bridge:
        b = paid_bridge

        def money(v):
            return f"-${abs(v):,.0f}" if round(v) < 0 else f"${v:,.0f}"

        lines += ["", "## What moved paid dollars, latest two ended months", "",
                  "![Paid change bridge](paid_change_bridge.png)", "",
                  *([f"**{b['current_month']} can still gain claims from later batches through "
                     f"{still_filling_through(b['current_month'], snapshot_date).isoformat()}.** A drop against "
                     f"{b['previous_month']} may only be incomplete data.", ""]
                    if still_filling_through(b["current_month"], snapshot_date) else []),
                  f"Paid went from {money(b['previous_paid'])} on {b['previous_claims']:,} claims ({b['previous_month']}) "
                  f"to {money(b['current_paid'])} on {b['current_claims']:,} claims ({b['current_month']}). The three parts "
                  "add up to the change (rounding aside). Synthetic data: monthly claim volume follows how batches "
                  "were generated and months differ in length, so do not read volume as utilization.", "",
                  "| Part | Paid dollars |", "| --- | ---: |",
                  f"| Claim volume | {money(b['volume_effect'])} |",
                  f"| Procedure mix | {money(b['mix_effect'])} |",
                  f"| Paid per claim within procedure (includes denial changes) | {money(b['paid_per_claim_effect'])} |",
                  f"| Total change | {money(b['change'])} |"]
    if trend and len(trend) > 1:
        def fmt(v, suffix=""):
            return "-" if v is None else f"{v:+.1%}" if suffix == "%" else f"{v:+.2f} pp"
        lines += ["", "## Month-over-month trend (up to 6 ended months with data)", "", MONTH_NOTE, "",
                  "A dash means there is no comparable prior calendar month or the prior value is zero for a percent change.", "",
                  *(["\\* This month can still gain claims from later batches, so its changes are provisional and a "
                     "drop may only be incomplete data.", ""]
                    if any(still_filling_through(t["month"], snapshot_date) for t in trend[-6:]) else []),
                  "| Month | Claims | Paid | Denial rate |", "| --- | ---: | ---: | ---: |"]
        for t in trend[-6:]:
            star = "\\*" if still_filling_through(t["month"], snapshot_date) else ""
            lines.append(f"| {t['month']}{star} | {fmt(t['claims_change'], '%')} | "
                         f"{fmt(t['paid_change'], '%')} | {fmt(t['denial_rate_pp'])} |")
    if duplicates is not None:
        lines += ["", "## Potential duplicate services", "",
                  f"{len(duplicates)} groups share a member, procedure and service date "
                  "(review queue, not a quality failure)."]
        if duplicates:
            lines += ["", "| Member | Procedure | Date | Claims | Paid |",
                      "| --- | --- | --- | ---: | ---: |"]
            for g in duplicates[:5]:
                lines.append(f"| {g['member_id']} | {g['procedure_code']} | {g['service_date']} | "
                             f"{len(g['claim_ids'])} | ${g['paid']:,.0f} |")
    if age_bands:
        lines += ["", "## Cost by age band", "", "![Average paid by age band](age_band_costs.png)"]
    if dated:
        lines += ["", "![Monthly billed vs paid](monthly_financials.png)",
                  "", "![Denial rate by service month](monthly_denial_rate.png)"]
    lines += [
        "",
        "![Denial reasons](denial_reasons.png)",
        "",
        "Synthetic data generated by `healthdata.claims.ClaimGenerator`. "
        "Codes, plan types and payment rules are illustrative examples, not "
        "authoritative coding or adjudication logic. Not medical, financial "
        "or insurance advice.",
        "",
    ]
    return "\n".join(lines)


def plot_monthly_financials(monthly: list[dict], out_path, *, snapshot_date: dt.date | None = None,
                            latest_service_date: dt.date | None = None) -> bool:
    invalid = sum(m["claims"] for m in monthly if m["month"] == INVALID_SERVICE_MONTH)
    monthly = [m for m in monthly if m["month"] != INVALID_SERVICE_MONTH]
    if not monthly:
        return False
    months = [m["month"] for m in monthly]
    tail, coverage = unfinished_tail(months, snapshot_date, latest_service_date)
    x = list(range(len(months)))
    fig, ax = plt.subplots(figsize=(9, 4.7 if invalid else (4.4 if coverage else 4)))
    for field, color in (("billed", "C0"), ("paid", "C1")):
        amounts = [m[field] for m in monthly]
        n_solid = len(months) - len(tail)
        ax.plot(x[:n_solid], amounts[:n_solid], color=color, marker="o", markersize=3, label=field)
        if coverage:
            start = max(0, n_solid - 1)
            ax.plot(x[start:], amounts[start:], color=color, linestyle="--", marker="o",
                    markerfacecolor="white", markevery=list(range(n_solid - start, len(x[start:]))), markersize=5,
                    label=None if n_solid else field)
    if coverage:
        ax.axvspan(x[-len(tail)] - 0.3, x[-1] + 0.3, color="#fff0ca", zorder=0)
        months[-len(tail):] = [m + "*" for m in tail]
    ax.set_xticks(x, months)
    title = "Monthly billed vs paid (synthetic, generator-shaped)\nMonths before the 90-day spread are sparse backfill"
    if coverage:
        title += "\n" + textwrap.fill(f"* {coverage}. Do not compare with a full month.", 95)
    if invalid:
        title += f"\nExcluded from chart: {invalid:,} claims with invalid service dates"
    ax.set_title(title, fontsize=10)
    max_amount = max(m["billed"] for m in monthly)
    if max_amount >= 1_000_000:
        scale, suffix = 1_000_000, "M"
    elif max_amount >= 1_000:
        scale, suffix = 1_000, "k"
    else:
        scale, suffix = 1, ""
    ax.set_ylim(bottom=0)
    ax.yaxis.set_major_formatter(FuncFormatter(lambda value, _pos: f"${value / scale:g}{suffix}" if value else "$0"))
    ax.set_ylabel("USD")
    ax.legend()
    fig.autofmt_xdate()
    fig.tight_layout()
    fig.savefig(out_path, dpi=120)
    plt.close(fig)
    return True


def plot_monthly_denial_rate(monthly: list[dict], out_path, *, snapshot_date: dt.date | None = None,
                             latest_service_date: dt.date | None = None, min_claims: int = 100) -> bool:
    """Denial rate by service month with a 95% Wilson band. Months under
    min_claims are not drawn (their count is stated in the title), since the
    early backfill holds few claims. The latest month is marked when partial.
    Claims are treated as independent. Synthetic data."""
    valid = [m for m in monthly if m["month"] != INVALID_SERVICE_MONTH]
    rows = [m for m in valid if m["claims"] >= min_claims]
    if not rows:
        return False
    months = [m["month"] for m in rows]
    tail, coverage = unfinished_tail([m["month"] for m in valid], snapshot_date, latest_service_date)
    drawn = [m for m in months if m in tail]
    if not drawn:
        coverage = ""                         # no unsettled month is large enough to be drawn
    rates, lows, highs = [], [], []
    z = 1.96
    for m in rows:
        n, p = m["claims"], m["denied"] / m["claims"]
        centre = (p + z * z / (2 * n)) / (1 + z * z / n)
        half = z * ((p * (1 - p) / n + z * z / (4 * n * n)) ** 0.5) / (1 + z * z / n)
        rates.append(p)
        lows.append(max(0.0, p - (centre - half)))
        highs.append(max(0.0, centre + half - p))
    x = list(range(len(months)))
    fig, ax = plt.subplots(figsize=(9, 4.4))
    ax.errorbar(x, rates, yerr=[lows, highs], fmt="o", capsize=4, color="#1971c2")
    if coverage:
        ax.axvspan(x[-len(drawn)] - 0.3, x[-1] + 0.3, color="#fff0ca", zorder=0)
        months[-len(drawn):] = [m + "*" for m in drawn]
    ax.set_xticks(x, months)
    title = "Denial rate by service month with 95% interval (synthetic, generator-shaped)"
    if len(valid) > len(rows):
        title += f"\n{len(valid) - len(rows)} months under {min_claims} claims (sparse backfill) not shown"
    if coverage:
        title += "\n" + textwrap.fill(f"* {coverage}.", 95)
    ax.set_title(title, fontsize=10)
    ax.set_ylim(bottom=0)
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _pos: f"{v:.0%}"))
    ax.set_ylabel("Share of claims denied")
    fig.autofmt_xdate()
    fig.tight_layout()
    fig.savefig(out_path, dpi=120)
    plt.close(fig)
    return True


def plot_denial_categories(cats: list[dict], out_path) -> bool:
    """Grouped bars per broad denial category: share of denied claims next to
    share of denied billed dollars. Synthetic data, illustrative taxonomy."""
    if not cats:
        return False
    total_billed = sum(c["billed"] for c in cats)
    names = [c["category"] for c in cats]
    count_share = [c["share"] * 100 for c in cats]
    dollar_share = [(c["billed"] / total_billed * 100) if total_billed else 0.0 for c in cats]
    fig, ax = plt.subplots(figsize=(8, 3.6))
    ys = range(len(names))
    ax.barh([y - 0.2 for y in ys], count_share, height=0.38, color="#a61e4d", label="share of denied claims")
    ax.barh([y + 0.2 for y in ys], dollar_share, height=0.38, color="#364fc7", label="share of denied billed dollars")
    ax.set_yticks(list(ys))
    ax.set_yticklabels(names)
    ax.invert_yaxis()
    ax.set_xlabel("percent")
    ax.set_title("Denials by broad category (synthetic, illustrative taxonomy)")
    ax.legend(loc="lower right", fontsize=8)
    fig.tight_layout()
    fig.savefig(out_path, dpi=120)
    plt.close(fig)
    return True


def plot_dollar_waterfall(w: dict, out_path) -> bool:
    """Waterfall of billed dollars: each component starts where the previous
    one ended, so the bars tile the total billed. Skips an empty store.
    Synthetic data, illustrative rules."""
    if not w or not w.get("billed"):
        return False
    parts = [("Denied billed", "denied_billed", "#a61e4d"), ("Network discount", "network_discount", "#868e96"),
             ("Member share", "member_share", "#f08c00"), ("Plan paid", "plan_paid", "#2b8a3e")]
    billed = w["billed"]
    scale, suffix = (1e6, "M") if billed >= 1e6 else (1e3, "k") if billed >= 1e3 else (1, "")

    def display_amount(value):
        if not suffix or (value and abs(value) < scale / 100):
            return f"${value:,.2f}"
        return f"${value / scale:,.2f}{suffix}"

    fig, ax = plt.subplots(figsize=(8, 3.6))
    left = 0.0
    offset = billed / scale * 0.008
    for i, (_, key, color) in enumerate(parts):
        value = w[key] / scale
        ax.barh(i, value, left=left, color=color)
        ax.text(left + value + offset, i, f"{display_amount(w[key])} ({w['shares'][key]:.1%})",
                va="center", fontsize=8)
        left += value
    ax.set_yticks(range(len(parts)))
    ax.set_yticklabels([p[0] for p in parts])
    ax.invert_yaxis()
    ax.set_xlim(0, max(left, billed / scale) * 1.3)
    ax.xaxis.set_major_formatter(FuncFormatter(lambda value, _: f"${value:g}{suffix}" if value else "$0"))
    ax.set_xlabel(f"Cumulative billed (USD; total {display_amount(billed)})")
    ax.set_title("Where billed dollars go (synthetic, illustrative)")
    fig.tight_layout()
    fig.savefig(out_path, dpi=120)
    plt.close(fig)
    return True


def plot_paid_change_bridge(b: dict, out_path, as_of: dt.date | None = None) -> bool:
    """Waterfall from the earlier month's paid dollars to the later month's:
    volume, procedure mix and paid per claim, each starting where the last one
    ended. With no bridge to draw it removes a chart left by an earlier run."""
    if not b:
        Path(out_path).unlink(missing_ok=True)
        return False

    def short(v, signed=False):
        sign = "-" if v < 0 else "+" if signed else ""
        size, unit = (1e6, "M") if abs(v) >= 1e6 else (1e3, "k") if abs(v) >= 1e3 else (1, "")
        return f"{sign}${abs(v) / size:,.{2 if unit else 0}f}{unit}"

    fig, ax = plt.subplots(figsize=(8, 4))
    ax.bar(0, b["previous_paid"], color="#868e96")
    ax.text(0, b["previous_paid"], short(b["previous_paid"]), ha="center", va="bottom", fontsize=8)
    level = b["previous_paid"]
    for i, key in enumerate(("volume_effect", "mix_effect", "paid_per_claim_effect"), start=1):
        step = b[key]
        ax.bar(i, abs(step), bottom=min(level, level + step), color="#a61e4d" if step < 0 else "#2b8a3e")
        ax.text(i, max(level, level + step), short(step, signed=True), ha="center", va="bottom", fontsize=8)
        level += step
    ax.bar(4, b["current_paid"], color="#495057")
    ax.text(4, b["current_paid"], short(b["current_paid"]), ha="center", va="bottom", fontsize=8)
    ax.set_xticks(range(5))
    ax.set_xticklabels([f"Paid {b['previous_month']}", "Claim\nvolume", "Procedure\nmix",
                        "Paid per claim\n(incl. denials)", f"Paid {b['current_month']}"], fontsize=8)
    ax.margins(y=0.12)
    ax.set_ylim(bottom=0)
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: short(v)))
    ax.set_ylabel("Paid (USD)")
    ax.set_title("What moved paid dollars by service month (synthetic)")
    note = "Arithmetic split, not a cause. Claim volume follows how batches were generated, not utilization."
    if filling := still_filling_through(b["current_month"], as_of):
        note += f"\n{b['current_month']} can still gain claims through {filling.isoformat()}, so a drop may be incomplete data."
    fig.text(0.5, 0.01, note, ha="center", fontsize=8)
    fig.tight_layout(rect=(0, 0.07, 1, 1))
    fig.savefig(out_path, dpi=120)
    plt.close(fig)
    return True


def plot_procedure_denial_intervals(data: dict, out_path) -> bool:
    """Dot-and-whisker chart of denial rate per procedure code with its 95%
    Wilson interval and a line at the overall rate. Codes whose interval
    excludes the overall rate are red. With no listed code it removes a chart
    left by an earlier run."""
    rows = (data or {}).get("procedures") or []
    if not rows:
        Path(out_path).unlink(missing_ok=True)
        return False
    rows = sorted(rows, key=lambda r: (r["denial_rate"], r["procedure_code"]))
    overall = data["overall_denial_rate"]
    fig, ax = plt.subplots(figsize=(8, 1.6 + 0.3 * len(rows)))
    for i, r in enumerate(rows):
        color = "#a61e4d" if r["differs_from_overall"] else "#495057"
        ax.plot([r["low"], r["high"]], [i, i], color=color, linewidth=2)
        ax.plot([r["denial_rate"]], [i], "o", color=color)
    ax.axvline(overall, color="#f08c00", linestyle="--", label=f"Overall {overall:.1%}")
    ax.set_yticks(range(len(rows)))
    ax.set_yticklabels([f"{r['procedure_code']} (n={r['claims']:,})" for r in rows], fontsize=8)
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:.0%}"))
    ax.set_xlabel("Denial rate with 95% Wilson interval (axis does not start at zero)")
    ax.set_title("Denial rate by procedure code (synthetic)")
    ax.legend(fontsize=8, loc="lower right")
    fig.text(0.5, 0.01, "Red excludes the overall rate: a prompt to look, not a finding. Repeat members make intervals too narrow.",
             ha="center", fontsize=8)
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    fig.savefig(out_path, dpi=120)
    plt.close(fig)
    return True


def plot_denial_matrix(data: dict, out_path) -> bool:
    """Heatmap of denial rate by plan and age band, coloured by distance from
    the overall rate. Cells under the claim floor are grey with no rate. With no
    reportable cell it removes a chart left by an earlier run."""
    rows = (data or {}).get("rows") or []
    rates = [c["denial_rate"] for r in rows for c in r["cells"] if c["denial_rate"] is not None]
    if not rates:
        Path(out_path).unlink(missing_ok=True)
        return False
    overall = data["overall_rate"]
    # A floor of 5 points keeps small chance gaps from looking like strong colour.
    spread = max(0.05, max(abs(v - overall) for v in rates))
    grid = [[float("nan") if c["denial_rate"] is None else c["denial_rate"] for c in r["cells"]] for r in rows]
    fig, ax = plt.subplots(figsize=(8, 1.9 + 0.6 * len(rows)))
    cmap = plt.get_cmap("RdBu_r").copy()
    cmap.set_bad("#dee2e6")
    image = ax.imshow(grid, cmap=cmap, vmin=overall - spread, vmax=overall + spread, aspect="auto")
    for y, r in enumerate(rows):
        for x, c in enumerate(r["cells"]):
            rate = "-" if c["denial_rate"] is None else f"{c['denial_rate']:.1%}"
            dark = c["denial_rate"] is not None and abs(c["denial_rate"] - overall) > 0.6 * spread
            ax.text(x, y, f"{rate}\nn={c['claims']:,}", ha="center", va="center", fontsize=8,
                    color="white" if dark else "black")
    ax.set_xticks(range(len(data["bands"])))
    ax.set_xticklabels(data["bands"])
    ax.set_yticks(range(len(rows)))
    ax.set_yticklabels([r["plan"] for r in rows])
    ax.set_xlabel("Age band")
    ax.set_title(f"Denial rate by plan and age band (synthetic), overall {overall:.1%}")
    fig.colorbar(image, ax=ax, format=FuncFormatter(lambda v, _: f"{v:.0%}"))
    fig.text(0.5, 0.01, f"Many cells, so some gaps are chance. Grey: under {data['min_claims']} claims.",
             ha="center", fontsize=8)
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    fig.savefig(out_path, dpi=120)
    plt.close(fig)
    return True


def plot_denied_dollars_by_month(data: dict, out_path, as_of: dt.date | None = None) -> bool:
    """Stacked bars of denied billed dollars by reason per ended service month.
    With nothing denied in those months it removes a chart left by an earlier run."""
    months, reasons = (data or {}).get("months") or [], (data or {}).get("reasons") or {}
    totals = [sum(values[i] for values in reasons.values()) for i in range(len(months))]
    if not sum(totals):
        Path(out_path).unlink(missing_ok=True)
        return False

    def short(v):
        size, unit = (1e6, "M") if v >= 1e6 else (1e3, "k") if v >= 1e3 else (1, "")
        return f"${v / size:,.{1 if unit else 0}f}{unit}"

    filling = [m for m in months if still_filling_through(m, as_of)]
    labels = [m + "*" if m in filling else m for m in months]
    fig, ax = plt.subplots(figsize=(9, 4.6))
    base = [0.0] * len(months)
    for name, values in sorted(reasons.items(), key=lambda item: (-sum(item[1]), item[0])):
        ax.bar(labels, values, bottom=base, label=name)
        base = [a + b for a, b in zip(base, values)]
    for i, total in enumerate(totals):
        ax.annotate(short(total), xy=(i, total), xytext=(0, 3), textcoords="offset points", ha="center", fontsize=8)
    ax.set_ylim(0, max(totals) * 1.15)
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: short(v)))
    ax.set_ylabel("Billed on denied claims (USD)")
    ax.set_title("Denied billed dollars by reason, ended service months (synthetic)", fontsize=11)
    ax.legend(fontsize=8, loc="upper left", bbox_to_anchor=(1.01, 1))
    note = "Billed is a charge, not a loss. Early months are sparse backfill; month size is not utilization."
    if filling:
        note += "\n* Can still gain claims from later batches, so a lower bar may be incomplete data."
    fig.text(0.5, 0.01, note, ha="center", fontsize=8)
    fig.tight_layout(rect=(0, 0.07 if filling else 0.04, 1, 1))
    fig.savefig(out_path, dpi=120)
    plt.close(fig)
    return True


def plot_denial_aging(cells: list[dict], out_path, as_of: dt.date) -> bool:
    """Stacked bars of denied claims per reason by days since the service date.
    No denial date is stored, so this is not age since denial. False when there
    is nothing to draw."""
    if not cells:
        return False
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    reasons = sorted({c["denial_reason"] for c in cells},
                     key=lambda r: sum(c["claims"] for c in cells if c["denial_reason"] == r))
    ages = list(dict.fromkeys(c["age_days"] for c in cells))
    counts = {(c["denial_reason"], c["age_days"]): c["claims"] for c in cells}
    fig, ax = plt.subplots(figsize=(9, 4.5))
    left = [0] * len(reasons)
    for age, color in zip(ages, ("#c6dbef", "#9ecae1", "#6baed6", "#3182bd", "#08519c")):
        values = [counts.get((r, age), 0) for r in reasons]
        ax.barh(reasons, values, left=left, label=f"{age} days", color=color)
        left = [a + b for a, b in zip(left, values)]
    ax.set_xlabel("Denied claims")
    ax.set_title(f"Denied claims by days since service, as of {as_of.isoformat()} (synthetic)\n"
                 "No denial date is stored, so this is not time left to appeal", fontsize=10)
    ax.legend(title="Age since service", fontsize=8, loc="center left", bbox_to_anchor=(1.0, 0.5))
    fig.tight_layout()
    fig.savefig(out_path, dpi=120)
    plt.close(fig)
    return True


def plot_denial_reasons(denial_reasons: list[tuple[str, int]], out_path) -> bool:
    if not denial_reasons:
        return False
    reasons = [r for r, _ in denial_reasons]
    counts = [c for _, c in denial_reasons]
    fig, ax = plt.subplots(figsize=(8, 3.2))
    ax.barh(reasons, counts, color="#a61e4d")
    ax.set_title("Denial reasons (synthetic claims)")
    ax.set_xlabel("claims denied")
    ax.invert_yaxis()
    fig.tight_layout()
    fig.savefig(out_path, dpi=120)
    plt.close(fig)
    return True


def plot_age_band_costs(age_bands: list[dict], out_path) -> bool:
    if not age_bands:
        return False
    names = [b["age_band"] for b in age_bands]
    fig, ax = plt.subplots(figsize=(8, 3.6))
    bars = ax.bar(names, [b["avg_paid"] for b in age_bands], color="#1c7ed6")
    for bar, b in zip(bars, age_bands):
        ax.annotate(f"{b['denial_rate']:.0%} denied", (bar.get_x() + bar.get_width() / 2,
                    bar.get_height()), ha="center", va="bottom", fontsize=8)
    ax.set_title("Average paid per claim by age band (synthetic claims)")
    ax.set_ylabel("USD per claim")
    fig.tight_layout()
    fig.savefig(out_path, dpi=120)
    plt.close(fig)
    return True


def plot_paid_concentration(curve: list[tuple[float, float]], out_path) -> bool:
    """Cumulative paid share vs claim share (largest first) against the
    equal-spend diagonal. Synthetic data."""
    if not curve:
        return False
    fig, ax = plt.subplots(figsize=(5.5, 4.5))
    ax.plot([p[0] * 100 for p in curve], [p[1] * 100 for p in curve], color="#1c7ed6", linewidth=2,
            label="largest claims first")
    ax.plot([0, 100], [0, 100], color="grey", linestyle="--", label="equal spend")
    ax.set_xlabel("% of claims (largest paid first)")
    ax.set_ylabel("% of total paid")
    ax.set_title("Paid-amount concentration (synthetic)", fontsize=11)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.legend(loc="lower right", fontsize=8)
    fig.tight_layout()
    fig.savefig(out_path, dpi=120)
    plt.close(fig)
    return True


def plot_member_paid_distribution(watch: dict, out_path, lines: tuple[float, ...] = (25000.0, 50000.0),
                                  bin_width: float = 5000.0) -> bool:
    """Histogram of paid dollars per member in the watch view's service year,
    with vertical lines at illustrative attachment points. Needs a watch built
    with a share small enough to include every member with paid dollars
    (`all_paid`). Members with nothing paid are not in the histogram and are
    counted in the title. Synthetic data."""
    paid = [m["paid"] for m in watch["members"] if m["paid"] > 0]
    if not paid or not watch["year"]:
        return False
    zero = watch["members_in_year"] - len(paid)
    top = (int(max(max(paid), *lines) // bin_width) + 1) * bin_width
    edges = [i * bin_width for i in range(int(top // bin_width) + 1)]
    fig, ax = plt.subplots(figsize=(9, 4.4))
    ax.hist(paid, bins=edges, color="#1971c2", edgecolor="white")
    for x in lines:
        above = sum(v > x for v in paid)
        ax.axvline(x, color="#e8590c", linestyle="--")
        ax.text(x, 0.96, f" ${x:,.0f}: {above} above", transform=ax.get_xaxis_transform(), va="top", fontsize=9)
    ax.xaxis.set_major_formatter(lambda v, _pos: f"${v / 1000:,.0f}K")
    ax.set_xlabel(f"Paid per member in service year {watch['year']} (bins of ${bin_width:,.0f})")
    ax.set_ylabel("Members")
    ax.set_title(f"Paid per member, {watch['year']} through {watch['latest_service_date']} (synthetic)\n"
                 f"{len(paid):,} members with paid dollars; members with none (not shown): {zero:,}", fontsize=11)
    fig.tight_layout()
    fig.savefig(out_path, dpi=120)
    plt.close(fig)
    return True


def plot_cost_share_distribution(data: dict, out_path, limits: tuple[float, ...] = (3000.0, 6000.0, 9000.0),
                                 bin_width: float = 500.0) -> bool:
    """Histogram of cost share per member in the reporting service year, with a
    line at each hypothetical out-of-pocket limit and the number of members
    above it. `data` comes from Pipeline.member_cost_shares. The count axis is
    logarithmic so the small tail stays visible. Synthetic data."""
    shares = data["shares"]
    if not shares or not data["year"]:
        return False
    top = (int(max(max(shares), *limits) // bin_width) + 1) * bin_width
    edges = [i * bin_width for i in range(int(top // bin_width) + 1)]
    fig, ax = plt.subplots(figsize=(9, 4.4))
    ax.hist(shares, bins=edges, color="#1971c2", edgecolor="white")
    ax.set_yscale("log")
    for x, color, style in zip(limits, ("#e8590c", "#9c36b5", "#2b8a3e") * len(limits),
                               ("--", "-.", ":") * len(limits)):
        above = sum(v > x for v in shares)
        ax.axvline(x, color=color, linestyle=style, label=f"${x:,.0f} limit: {above} members above")
    ax.legend(loc="upper right", fontsize=9)
    ax.xaxis.set_major_formatter(lambda v, _pos: f"${v / 1000:,.0f}K")
    ax.set_xlabel(f"Cost share per member in service year {data['year']} (bins of ${bin_width:,.0f})")
    ax.set_ylabel("Members (log scale)")
    ax.set_title(f"Cost share per member, {data['year']} through {data['latest_service_date']} (synthetic)\n"
                 "No limit is applied by the generator; the lines are hypothetical", fontsize=11)
    fig.tight_layout()
    fig.savefig(out_path, dpi=120)
    plt.close(fig)
    return True


def plot_plan_denial_rates(plan_perf: list[dict], out_path, min_claims: int = 1) -> bool:
    """Bar chart of denial rate per plan type with claim counts, plus the
    overall rate as a reference line. Synthetic data, illustrative."""
    rows = [r for r in plan_perf if r["claims"] >= min_claims]
    if not rows:
        return False
    total = sum(r["claims"] for r in rows)
    overall = sum(r["denial_rate"] * r["claims"] for r in rows) / total
    fig, ax = plt.subplots(figsize=(6.5, 4))
    bars = ax.bar([r["plan"] for r in rows], [r["denial_rate"] * 100 for r in rows], color="#e8590c")
    for bar, r in zip(bars, rows):
        ax.annotate(f"{r['denial_rate']:.1%}\n(n={r['claims']})",
                    xy=(bar.get_x() + bar.get_width() / 2, bar.get_height()),
                    xytext=(0, 3), textcoords="offset points", ha="center", fontsize=8,
                    bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.85), zorder=5)
    ax.axhline(overall * 100, color="grey", linestyle="--", label=f"overall {overall:.1%}")
    ax.set_ylabel("% of claims denied")
    ax.set_ylim(0, max(r["denial_rate"] for r in rows) * 100 * 1.3 + 1)
    ax.set_title("Denial rate by plan type (synthetic)", fontsize=11)
    ax.legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(out_path, dpi=120)
    plt.close(fig)
    return True


def plot_size_bands(size_bands: list[dict], out_path) -> bool:
    """Grouped bars: share of claims vs share of paid dollars per billed-amount
    band. Makes the concentration visible (many small claims, few large ones
    carrying most of the spend)."""
    if not size_bands or not any(b["claims"] for b in size_bands):
        return False
    # escape $ or matplotlib treats the labels as mathtext
    names = [b["band"].replace("$", "\\$") for b in size_bands]
    x = list(range(len(names)))
    width = 0.38
    fig, ax = plt.subplots(figsize=(8, 3.8))
    ax.bar([i - width / 2 for i in x], [b["claim_share"] * 100 for b in size_bands],
           width, label="% of claims", color="#1c7ed6")
    ax.bar([i + width / 2 for i in x], [b["paid_share"] * 100 for b in size_bands],
           width, label="% of paid $", color="#e8590c")
    ax.set_xticks(x)
    ax.set_xticklabels(names, fontsize=9)
    ax.set_ylabel("share (%)")
    ax.set_title("Claim count vs paid dollars by billed-amount band (synthetic claims)")
    ax.legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(out_path, dpi=120)
    plt.close(fig)
    return True
