"""Report rendering: markdown content and chart files."""
import datetime as dt

import pytest

from healthdata import report

MONTHLY = [
    {"month": "2026-09", "claims": 40, "billed": 5000.0, "allowed": 4000.0,
     "paid": 3000.0, "denial_rate": 0.1},
    {"month": "2026-10", "claims": 55, "billed": 7000.0, "allowed": 5600.0,
     "paid": 4200.0, "denial_rate": 0.12},
]
REASONS = [("duplicate claim", 8), ("timely filing exceeded", 4)]
MIX = [("PPO", 50), ("HMO", 45)]


def test_markdown_has_key_sections():
    md = report.render_markdown(MONTHLY, REASONS, MIX, 95,
                                generated_at=dt.datetime(2026, 11, 16, 12, 0))
    assert "95 claims" in md
    assert "2026-10" in md
    assert "duplicate claim (8)" in md
    assert "synthetic" in md.lower()


def test_charts_render(tmp_path):
    assert report.plot_monthly_financials(MONTHLY, tmp_path / "m.png") is True
    assert (tmp_path / "m.png").stat().st_size > 0
    assert report.plot_denial_reasons(REASONS, tmp_path / "d.png") is True
    assert (tmp_path / "d.png").stat().st_size > 0


def test_charts_empty_input(tmp_path):
    assert report.plot_monthly_financials([], tmp_path / "x.png") is False
    assert report.plot_denial_reasons([], tmp_path / "y.png") is False


def test_plan_denial_chart_renders_and_handles_empty(tmp_path):
    perf = [{"plan": "PPO", "claims": 100, "denial_rate": 0.1, "paid_to_billed": 0.5},
            {"plan": "HMO", "claims": 50, "denial_rate": 0.2, "paid_to_billed": 0.4}]
    assert report.plot_plan_denial_rates(perf, tmp_path / "p.png") is True
    assert (tmp_path / "p.png").stat().st_size > 1000
    assert report.plot_plan_denial_rates([], tmp_path / "e.png") is False
    assert report.plot_plan_denial_rates(perf, tmp_path / "m.png", min_claims=500) is False   # all filtered out
    # zero-denial plans must not break the axis limits
    zero = [{"plan": "PPO", "claims": 10, "denial_rate": 0.0, "paid_to_billed": 0.6}]
    assert report.plot_plan_denial_rates(zero, tmp_path / "z.png") is True


def test_plan_performance_section_embeds_chart():
    md = report.render_markdown([], [], [], 0, plan_perf=[
        {"plan": "PPO", "claims": 2, "denial_rate": 0.5, "paid_to_billed": 0.3}])
    assert "plan_denial_rates.png" in md


def test_size_band_chart_renders_and_handles_empty(tmp_path):
    bands = [{"band": "under $100", "claims": 10, "claim_share": 0.5, "paid": 100.0, "paid_share": 0.1,
              "denial_rate": 0.0},
             {"band": "$10,000+", "claims": 10, "claim_share": 0.5, "paid": 900.0, "paid_share": 0.9,
              "denial_rate": 0.0}]
    assert report.plot_size_bands(bands, tmp_path / "s.png") is True
    assert (tmp_path / "s.png").stat().st_size > 1000
    assert report.plot_size_bands([], tmp_path / "e.png") is False
    assert report.plot_size_bands([dict(bands[0], claims=0)], tmp_path / "z.png") is False


def test_size_band_section_embeds_chart():
    row = {"band": "under $100", "claims": 3, "claim_share": 0.6, "paid": 120.0, "paid_share": 0.1,
           "denial_rate": 0.0}
    assert "size_bands.png" in report.render_markdown([], [], [], 0, size_bands=[row])


def test_plot_denial_categories_writes_png_and_skips_empty(tmp_path):
    cats = [{"category": "administrative process", "claims": 5, "billed": 500.0, "share": 0.5},
            {"category": "clinical review", "claims": 5, "billed": 1500.0, "share": 0.5}]
    out = tmp_path / "c.png"
    assert report.plot_denial_categories(cats, out) is True
    assert out.stat().st_size > 1000
    assert report.plot_denial_categories([], tmp_path / "none.png") is False
    assert not (tmp_path / "none.png").exists()
    assert report.plot_denial_categories([{"category": "x", "claims": 0, "billed": 0.0, "share": 0.0}], tmp_path / "z.png") is True


def test_limitations_doc_covers_known_simplifications_and_is_linked():
    from pathlib import Path
    root = Path(__file__).resolve().parents[1]
    doc = (root / "docs" / "generator-limitations.md").read_text()
    for phrase in ("adjusted", "nominal allowed amount", "Plan type and age band", "generator-shaped", "enrollment"):
        assert phrase in doc
    assert "docs/generator-limitations.md" in (root / "README.md").read_text()


def test_plot_dollar_waterfall_writes_png_and_skips_empty(tmp_path):
    w = {"billed": 350.0, "denied_billed": 200.0, "network_discount": 30.0, "member_share": 20.0,
         "plan_paid": 100.0, "unreconciled": 0.0,
         "shares": {"denied_billed": 0.5714, "network_discount": 0.0857, "member_share": 0.0571, "plan_paid": 0.2857}}
    out = tmp_path / "w.png"
    assert report.plot_dollar_waterfall(w, out) is True and out.stat().st_size > 1000
    assert report.plot_dollar_waterfall({"billed": 0.0}, tmp_path / "n.png") is False
    assert not (tmp_path / "n.png").exists()
    md = report.render_markdown([], [], [], 3, waterfall=w)
    assert "![Where billed dollars go](dollar_waterfall.png)" in md


def test_procedure_intervals_section():
    pi = {"overall_denial_rate": 0.15, "min_claims": 30, "codes_listed": 2,
          "codes_below_min": 1, "flagged": 1,
          "procedures": [
              {"procedure_code": "99213", "claims": 100, "denial_rate": 0.20,
               "low": 0.12, "high": 0.28, "differs_from_overall": False},
              {"procedure_code": "27447", "claims": 50, "denial_rate": 0.40,
               "low": 0.26, "high": 0.54, "differs_from_overall": True}]}
    md = report.render_markdown(MONTHLY, REASONS, MIX, 95, proc_intervals=pi)
    assert "## Procedure denial rates with intervals" in md
    assert "27447" in md
    assert "| 27447 | 50 | 40.0% | 26.0% to 54.0% | yes |" in md
    assert "prompts to look, not findings" in md


def test_procedure_intervals_section_skipped_when_empty():
    md = report.render_markdown(MONTHLY, REASONS, MIX, 95,
                                proc_intervals={"procedures": []})
    assert "Procedure denial rates with intervals" not in md


def test_reason_mix_by_procedure_section():
    rm = {"procedures": 5, "reasons": 3, "denied_claims": 200, "chi2": 12.3,
          "df": 8, "p_value": 0.14, "cramers_v": 0.09, "min_expected": 3.1,
          "small_cells": True}
    md = report.render_markdown(MONTHLY, REASONS, MIX, 95, reason_mix_proc=rm)
    assert "## Denial-reason mix by procedure" in md
    assert "chi2 = 12.3" in md
    assert "p-value is approximate" in md
    assert "not evidence" in md


def test_reason_mix_by_procedure_skipped_without_chi2():
    md = report.render_markdown(MONTHLY, REASONS, MIX, 95,
                                reason_mix_proc={"procedures": 1, "reasons": 1})
    assert "Denial-reason mix by procedure" not in md


def test_proc_costs_section():
    pc = {"min_claims": 30, "codes_listed": 2, "codes_below_min": 0,
          "procedures": [
              {"procedure_code": "27447", "claims": 80, "network_discount": 0.55,
               "member_cost_share": 0.18, "avg_allowed": 12000.0},
              {"procedure_code": "99213", "claims": 300, "network_discount": 0.40,
               "member_cost_share": 0.10, "avg_allowed": 95.0}]}
    md = report.render_markdown(MONTHLY, REASONS, MIX, 95, proc_costs=pc)
    assert "## Cost sharing by procedure" in md
    assert "| 27447 | 80 | 55.0% | 18.0% | $12,000 |" in md
    assert "not real benefit design" in md


def test_diagnosis_intervals_section():
    dx = [{"code": "M54.5", "claims": 100, "denial_rate": 0.20, "low": 0.12,
           "high": 0.28, "differs_from_overall": False},
          {"code": "I10", "claims": 80, "denial_rate": 0.45, "low": 0.33,
           "high": 0.57, "differs_from_overall": True}]
    md = report.render_markdown(MONTHLY, REASONS, MIX, 95, dx_intervals=dx, dx_overall_rate=0.21)
    assert "overall denial rate (21.0%)" in md
    assert "## Diagnosis denial rates with intervals" in md
    assert "| I10 | 80 | 45.0% | 33.0% to 57.0% | yes |" in md
    assert "prompts to look, not findings" in md
    assert "1 code(s)" in md


def test_diagnosis_intervals_section_skipped_when_empty():
    md = report.render_markdown(MONTHLY, REASONS, MIX, 95, dx_intervals=[])
    assert "Diagnosis denial rates with intervals" not in md


def test_report_uses_exact_denied_count_instead_of_inverting_rounded_rate():
    monthly = [dict(MONTHLY[0], month="2026-09", claims=3, denied=1, denial_rate=0.3333)]
    assert "denied 1 overall" in report.render_markdown(monthly, [], [], 3)
    # Rounding the product does not reliably recover the count for large months.
    monthly[0].update(claims=35000, denied=7001, denial_rate=0.2)
    assert "denied 7001 overall" in report.render_markdown(monthly, [], [], 35000)


def test_report_legacy_monthly_rows_round_instead_of_truncating():
    monthly = [dict(MONTHLY[0], claims=3, denial_rate=0.3333)]
    assert "denied 1 overall" in report.render_markdown(monthly, [], [], 3)


def test_financials_chart_and_report_label_the_open_month(tmp_path, monkeypatch):
    from matplotlib.figure import Figure

    captured = {}
    savefig = Figure.savefig

    def capture(fig, *args, **kwargs):
        ax = fig.axes[0]
        captured['title'] = ax.get_title()
        captured['ticks'] = [t.get_text() for t in ax.get_xticklabels()]
        captured['styles'] = [line.get_linestyle() for line in ax.lines]
        captured['tick_formatter'] = ax.yaxis.get_major_formatter()
        captured['bottom'] = ax.get_ylim()[0]
        return savefig(fig, *args, **kwargs)

    monkeypatch.setattr(Figure, 'savefig', capture)
    dates = {'snapshot_date': dt.date(2026, 10, 15), 'latest_service_date': dt.date(2026, 10, 14)}
    assert report.plot_monthly_financials(MONTHLY, tmp_path / 'open.png', **dates)
    assert '2026-10 is month to date (latest stored service date: 2026-10-14)' in captured['title'].replace('\n', ' ')
    assert 'Do not compare with a full month' in captured['title'].replace('\n', ' ')
    assert 'synthetic' in captured['title'] and 'sparse backfill' in captured['title']
    assert captured['ticks'] == ['2026-09*', '2026-10*']      # September can still gain claims too
    assert captured['styles'] == ['-', '--', '-', '--']
    assert captured['bottom'] == 0
    assert captured['tick_formatter'](6000) == '$6k' and captured['tick_formatter'](0) == '$0'
    assert '2026-10 is month to date' in report.render_markdown(MONTHLY, REASONS, MIX, 95, **dates)


def test_financials_coverage_labels_service_dates_without_asserting_completeness():
    note = report.partial_month_note
    assert 'stop before month-end' in note('2028-02', dt.date(2028, 3, 1), dt.date(2028, 2, 28))
    assert 'can still gain claims' in note('2028-02', dt.date(2028, 3, 1), dt.date(2028, 2, 29))
    assert not note('2028-02', dt.date(2028, 7, 1), dt.date(2028, 2, 29))      # no batch can reach back this far
    assert 'month to date' in note('2028-02', dt.date(2028, 2, 29), dt.date(2028, 2, 29))


def test_waterfall_chart_keeps_small_dollars_readable_at_different_scales(tmp_path, monkeypatch):
    captured = {}
    original = report.plt.subplots

    def capture(*args, **kwargs):
        fig, ax = original(*args, **kwargs)
        captured["axis"] = ax
        return fig, ax

    monkeypatch.setattr(report.plt, "subplots", capture)
    for billed, expected_total, expected_tick in ((0.41, "$0.41", "$0.2"),
                                                   (350, "$350.00", "$100"),
                                                   (3200, "$3.20k", "$2k"),
                                                   (4_000_000, "$4.00M", "$2M")):
        w = {"billed": billed, "denied_billed": .14, "network_discount": 0,
             "member_share": 0, "plan_paid": billed - .14,
             "shares": {"denied_billed": .14 / billed, "network_discount": 0,
                        "member_share": 0, "plan_paid": (billed - .14) / billed}}
        assert report.plot_dollar_waterfall(w, tmp_path / "scaled.png")
        ax = captured["axis"]
        assert expected_total in ax.get_xlabel()
        assert ax.texts[0].get_text().startswith("$0.14 ")
        assert all(text.get_position()[0] < ax.get_xlim()[1] for text in ax.texts)
        scale = 1 if billed < 1000 else 1000 if billed < 1e6 else 1e6
        tick = .2 if billed == .41 else 100 if scale == 1 else 2
        assert ax.xaxis.get_major_formatter()(tick) == expected_tick


def test_monthly_financials_display_explains_invalid_date_bucket(tmp_path, monkeypatch):
    from matplotlib.figure import Figure

    invalid = dict(MONTHLY[0], month='Invalid service date', claims=2, billed=99999)
    rows = [*MONTHLY, invalid]
    dates = {'snapshot_date': dt.date(2026, 10, 15), 'latest_service_date': dt.date(2026, 10, 14)}
    md = report.render_markdown(rows, [], [], 97, **dates)
    assert '2026-10 is month to date' in md and '| Invalid service date | 2 | $99,999 |' in md
    assert 'included in the totals above but excluded from the monthly chart and trend' in md
    assert 'monthly_financials.png' not in report.render_markdown([invalid], [], [], 2)
    assert not report.plot_monthly_financials([invalid], tmp_path / 'invalid.png')
    def check(fig, *_args, **_kwargs):
        ax, = fig.axes
        assert [tick.get_text() for tick in ax.get_xticklabels()] == ['2026-09*', '2026-10*']
        assert 'Excluded from chart: 2 claims with invalid service dates' in ax.get_title()
        assert ax.get_ylim()[1] < invalid['billed']
    monkeypatch.setattr(Figure, 'savefig', check)
    assert report.plot_monthly_financials(rows, tmp_path / 'mixed.png', **dates)


def test_report_renders_fixed_denial_followup_with_denominators_and_caveats():
    sample = {'fixed_window': {'days': 30, 'latest_stored_service_date': '2026-12-21',
                               'eligible_denials': 2, 'excluded_recent_denials': 1,
                               'with_later_paid_within_window': 1, 'share': 0.5},
              'fixed_window_by_reason': [
                  {'reason': 'recent | only', 'eligible_denials': 0, 'excluded_recent_denials': 1,
                   'with_later_paid_within_window': 0, 'share': None}]}
    sample['fixed_window_by_service_month'] = [
        {'month': '2026-10', 'eligible_denials': 2, 'excluded_recent_denials': 0,
         'with_later_paid_within_window': 1, 'share': 0.5},
        {'month': '2026-12', 'eligible_denials': 0, 'excluded_recent_denials': 1,
         'with_later_paid_within_window': 0, 'share': None},
    ]
    md = report.render_markdown([], [], [], 4, denial_followup=sample)
    assert '| Denied service month |' in md
    assert '| 2026-10 | 2 | 0 | 1 | 50.00% |' in md
    assert '| 2026-12 | 0 | 1 | 0 | n/a |' in md
    assert 'A later match can fall in a different month.' in md
    assert 'Do not read these rates as a trend.' in md
    assert 'Latest stored service date: 2026-12-21' in md
    assert '| recent \\| only | 0 | 1 | 0 | n/a |' in md
    assert '| All reasons | 2 | 1 | 1 | 50.00% |' in md
    assert 'not a resubmission or recovery' in md and 'does not establish coverage or enrollment' in md


def test_report_labels_cumulative_followup_and_fixed_denominator():
    sample = {'fixed_window': {'days': 30, 'latest_stored_service_date': '2026-12-21',
                               'eligible_denials': 5, 'excluded_recent_denials': 2,
                               'with_later_paid_within_window': 3, 'share': 0.6},
              'fixed_window_by_reason': [],
              'fixed_window_cumulative': [
                  {'days': day, 'eligible_denials': 5, 'matches': count, 'share': count / 5}
                  for day, count in [(7, 1), (14, 2), (30, 3)]]}
    md = report.render_markdown([], [], [], 7, denial_followup=sample)
    assert 'All rows use the same 30-day eligible cohort.' in md and 'do not add the rows.' in md
    for row in ('| 7 | 5 | 1 | 20.00% |', '| 14 | 5 | 2 | 40.00% |', '| 30 | 5 | 3 | 60.00% |'):
        assert row in md


def test_monthly_denial_rate_chart_skips_small_months_and_marks_a_partial_one(tmp_path, monkeypatch):
    seen = {}

    def keep(fig, *_a, **_k):
        ax = fig.axes[0]
        seen["title"], seen["ticks"] = ax.get_title(), [t.get_text() for t in ax.get_xticklabels()]

    monkeypatch.setattr(report.plt.Figure, "savefig", keep)

    def month(name, claims, denied):
        return {"month": name, "claims": claims, "denied": denied}

    rows = [month("2026-09", 5, 5), month("2026-10", 200, 20), month("2026-11", 100, 0),
            month("2026-12", 300, 33), month(report.INVALID_SERVICE_MONTH, 500, 500)]
    assert report.plot_monthly_denial_rate(rows, tmp_path / "d.png", snapshot_date=dt.date(2026, 12, 20),
                                           latest_service_date=dt.date(2026, 12, 20))
    assert seen["ticks"] == ["2026-10*", "2026-11*", "2026-12*"]      # all three can still gain claims
    assert "1 months under 100 claims" in seen["title"] and "* 2026-09 to 2026-11 can still gain claims" in seen["title"].replace("\n", " ")
    assert not report.plot_monthly_denial_rate([month("2026-09", 5, 1)], tmp_path / "n.png")


def test_paid_change_bridge_chart_tiles_steps_and_removes_a_stale_file(tmp_path, monkeypatch):
    bridge = {"previous_month": "2026-10", "current_month": "2026-11", "previous_paid": 1000.0,
              "current_paid": 900.0, "volume_effect": -300.0, "mix_effect": 150.0, "paid_per_claim_effect": 50.0}
    seen = []
    monkeypatch.setattr(report.plt, "close", seen.append)
    out = tmp_path / "b.png"
    assert report.plot_paid_change_bridge(bridge, out) and out.stat().st_size > 0
    bars = [(p.get_y(), p.get_height()) for p in seen[0].axes[0].patches]
    assert bars == [(0, 1000), (700, 300), (700, 150), (850, 50), (0, 900)]
    assert [t.get_text() for t in seen[0].axes[0].texts] == ["$1.00k", "-$300", "+$150", "+$50", "$900"]
    assert not report.plot_paid_change_bridge({}, out) and not out.exists()


def test_procedure_interval_chart_sorts_colors_flags_and_removes_a_stale_file(tmp_path, monkeypatch):
    def row(code, rate, flag):
        return {"procedure_code": code, "claims": 1200, "denial_rate": rate, "low": rate - 0.02,
                "high": rate + 0.02, "differs_from_overall": flag}
    data = {"overall_denial_rate": 0.14, "procedures": [row("99213", 0.2, True), row("93000", 0.13, False)]}
    seen = []
    monkeypatch.setattr(report.plt, "close", seen.append)
    out = tmp_path / "p.png"
    assert report.plot_procedure_denial_intervals(data, out) and out.stat().st_size > 0
    ax = seen[0].axes[0]
    assert [t.get_text() for t in ax.get_yticklabels()] == ["93000 (n=1,200)", "99213 (n=1,200)"]
    colors = [line.get_color() for line in ax.lines if len(line.get_xdata()) == 2 and line.get_linestyle() == "-"]
    assert colors == ["#495057", "#a61e4d"]
    assert not report.plot_procedure_denial_intervals({"procedures": []}, out) and not out.exists()


def test_denial_matrix_chart_hides_thin_cells_and_removes_a_stale_file(tmp_path, monkeypatch):
    data = {"bands": ["0-17", "18-34"], "min_claims": 30, "overall_rate": 0.14, "max_gap_pp": None,
            "rows": [{"plan": "HMO", "cells": [{"claims": 40, "denial_rate": 0.15}, {"claims": 3, "denial_rate": None}]}]}
    seen = []
    monkeypatch.setattr(report.plt, "close", seen.append)
    out = tmp_path / "m.png"
    assert report.plot_denial_matrix(data, out) and out.stat().st_size > 0
    ax = seen[0].axes[0]
    assert [t.get_text() for t in ax.texts] == ["15.0%\nn=40", "-\nn=3"]
    assert ax.images[0].get_clim() == pytest.approx((0.09, 0.19))
    data["rows"][0]["cells"][0]["denial_rate"] = None
    assert not report.plot_denial_matrix(data, out) and not out.exists()


def test_denied_dollars_by_month_data_and_chart(tmp_path, monkeypatch):
    from healthdata.pipeline import Pipeline

    def claim(cid, day, billed, reason=""):
        return {"claim_id": cid, "member_id": "MBR-0001", "plan_type": "PPO", "age_band": "30-44",
                "service_date": day, "procedure_code": "99213", "diagnosis_code": "I10", "billed_amount": billed,
                "allowed_amount": 0 if reason else billed, "paid_amount": 0 if reason else billed,
                "status": "denied" if reason else "paid", "denial_reason": reason}

    pipe = Pipeline(tmp_path / "c.csv")
    pipe.ingest([claim("CLM-A", "2026-09-05", 100.10, "duplicate claim"), claim("CLM-B", "2026-09-06", 50.20, "duplicate claim"),
                 claim("CLM-C", "2026-10-05", 40, "timely filing exceeded"), claim("CLM-D", "2026-10-06", 999),
                 claim("CLM-E", "2026-11-01", 500, "duplicate claim")])       # latest month is left out
    data = pipe.denied_dollars_by_reason_month()
    assert data == {"months": ["2026-09", "2026-10"],
                    "reasons": {"duplicate claim": [150.3, 0.0], "timely filing exceeded": [0.0, 40.0]}}
    seen = []
    monkeypatch.setattr(report.plt, "close", seen.append)
    out = tmp_path / "d.png"
    assert report.plot_denied_dollars_by_month(data, out) and out.stat().st_size > 0
    assert [t.get_text() for t in seen[0].axes[0].texts] == ["$150", "$40"]
    assert not report.plot_denied_dollars_by_month({"months": [], "reasons": {}}, out) and not out.exists()


def test_a_recently_ended_month_stays_marked_until_batches_can_no_longer_reach_it(tmp_path):
    assert report.still_filling_through("2026-12", dt.date(2027, 3, 30)) == dt.date(2027, 3, 30)
    assert report.still_filling_through("2026-12", dt.date(2027, 3, 31)) is None
    assert report.still_filling_through("2026-12", None) is None
    note = report.partial_month_note("2026-12", dt.date(2027, 1, 1), dt.date(2026, 12, 31))
    assert note == ("2026-12 can still gain claims from later batches through 2027-03-30 "
                    "(latest stored service date: 2026-12-31)")
    assert report.partial_month_note("2026-12", dt.date(2027, 4, 1), dt.date(2026, 12, 31)) == ""
    bridge = {"previous_month": "2026-11", "current_month": "2026-12", "previous_claims": 10, "current_claims": 4,
              "previous_paid": 1000.0, "current_paid": 400.0, "change": -600.0, "volume_effect": -600.0,
              "mix_effect": 0.0, "paid_per_claim_effect": 0.0}
    md = report.render_markdown([], [], [], 14, paid_bridge=bridge, snapshot_date=dt.date(2027, 1, 2))
    assert "**2026-12 can still gain claims from later batches through 2027-03-30.**" in md
    assert "can still gain" not in report.render_markdown([], [], [], 14, paid_bridge=bridge,
                                                          snapshot_date=dt.date(2027, 6, 1))


def test_still_filling_months_are_marked_in_trend_shift_and_denied_dollars(tmp_path, monkeypatch):
    trend = [{"month": m, "claims_change": -0.5, "paid_change": -0.5, "denial_rate_pp": 0.1}
             for m in ("2026-08", "2026-12")]
    shift = {"previous_month": "2026-11", "current_month": "2026-12", "previous_claims": 10, "current_claims": 4,
             "rows": [{"reason": "duplicate claim", "previous": 1, "current": 1, "previous_share": 0.1,
                       "current_share": 0.25, "change": 0.15, "low": -0.2, "high": 0.5}]}
    day = dt.date(2027, 1, 1)
    md = report.render_markdown([], [], [], 14, trend=trend, reason_shift=shift, snapshot_date=day)
    assert "| 2026-12\\* |" in md and "| 2026-08 |" in md
    assert "**2026-12 can still gain claims from later batches**" in md
    later = report.render_markdown([], [], [], 14, trend=trend, reason_shift=shift, snapshot_date=dt.date(2027, 6, 1))
    assert "can still gain" not in later and "| 2026-12 |" in later

    seen = []
    monkeypatch.setattr(report.plt, "close", seen.append)
    data = {"months": ["2026-08", "2026-12"], "reasons": {"duplicate claim": [10.0, 5.0]}}
    assert report.plot_denied_dollars_by_month(data, tmp_path / "d.png", as_of=day)
    seen[0].canvas.draw()
    assert [t.get_text() for t in seen[0].axes[0].get_xticklabels()] == ["2026-08", "2026-12*"]
    assert "lower bar may be incomplete" in seen[0].texts[0].get_text()


def test_new_year_round_keeps_december_marked(tmp_path):
    import sys
    from pathlib import Path
    from zoneinfo import ZoneInfo

    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
    import daily_update

    def run(*when):
        assert daily_update.main(root=tmp_path, now=dt.datetime(*when, tzinfo=ZoneInfo("America/New_York"))) == 0
        return (tmp_path / "reports" / "claims_report.md").read_text()

    run(2026, 12, 31, 20, 0)
    md = run(2027, 1, 1, 0, 30)
    assert "Do not compare those totals with a full month" in md and "| 2026-12\\* |" in md
    ids = (tmp_path / "data" / "claims.csv").read_text()
    assert "CLM-61231-B01-" in ids and "CLM-70101-B01-" in ids


def test_a_first_claim_in_a_new_month_does_not_unmark_the_filling_months(tmp_path, monkeypatch):
    def month(name, claims):
        return {"month": name, "claims": claims, "denied": claims // 10, "billed": 100.0 * claims,
                "allowed": 80.0 * claims, "paid": 60.0 * claims, "denial_rate": 0.1}
    rows = [month("2026-07", 300), month("2026-11", 300), month("2026-12", 300), month("2027-01", 1)]
    dates = {"snapshot_date": dt.date(2027, 1, 1), "latest_service_date": dt.date(2027, 1, 1)}
    tail, note = report.unfinished_tail([r["month"] for r in rows], **dates)
    assert tail == ["2026-11", "2026-12", "2027-01"]
    assert note.startswith("2026-11 to 2026-12 can still gain claims") and "2027-01 is month to date" in note

    seen = []
    monkeypatch.setattr(report.plt, "close", seen.append)
    assert report.plot_monthly_financials(rows, tmp_path / "f.png", **dates)
    assert report.plot_monthly_denial_rate(rows, tmp_path / "r.png", **dates)
    for fig in seen:
        fig.canvas.draw()
    money, rate = ([t.get_text() for t in f.axes[0].get_xticklabels()] for f in seen)
    assert money == ["2026-07", "2026-11*", "2026-12*", "2027-01*"]
    assert rate == ["2026-07", "2026-11*", "2026-12*"]          # January is too small to draw
    md = report.render_markdown(rows, [], [], 901, **dates)
    assert "| 2026-12\\* |" in md and "| 2027-01\\* |" in md and "| 2026-07 |" in md
    assert "Do not compare those totals with a full month" in md
