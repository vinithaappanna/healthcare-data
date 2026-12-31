"""Pipeline: validation, idempotent ingest, and mart math."""
import datetime as dt

import pytest

from healthdata.claims import ClaimGenerator
from healthdata.pipeline import Pipeline, validate


def make_valid(claim_id="CLM-T1", **overrides):
    claim = {
        "claim_id": claim_id, "member_id": "MBR-0001", "plan_type": "PPO",
        "age_band": "30-44", "service_date": "2026-11-01",
        "procedure_code": "99213", "diagnosis_code": "I10",
        "billed_amount": 100.0, "allowed_amount": 80.0,
        "paid_amount": 60.0, "status": "paid", "denial_reason": "",
    }
    claim.update(overrides)
    return claim


def test_validate_accepts_clean_claim():
    assert validate(make_valid()) == []


def test_validate_catches_problems():
    assert "missing member_id" in validate(make_valid(member_id=""))
    assert "negative billed_amount" in validate(make_valid(billed_amount=-1))
    assert "unknown status" in " ".join(validate(make_valid(status="lost")))
    assert "denied without denial_reason" in validate(
        make_valid(status="denied", denial_reason="", paid_amount=0.0))


def test_ingest_is_idempotent(tmp_path):
    pipe = Pipeline(tmp_path / "claims.csv")
    batch = ClaimGenerator(seed=9).claims(20)
    first = pipe.ingest(batch)
    second = pipe.ingest(batch)
    assert first["added"] == 20
    assert second["added"] == 0 and second["total"] == 20


def test_ingest_rejects_bad_rows_loudly(tmp_path):
    pipe = Pipeline(tmp_path / "claims.csv")
    stats = pipe.ingest([make_valid("CLM-OK"), make_valid("CLM-BAD", billed_amount=-5)])
    assert stats["added"] == 1
    assert stats["rejected"][0]["claim_id"] == "CLM-BAD"


def test_monthly_financials_math(tmp_path):
    pipe = Pipeline(tmp_path / "claims.csv")
    pipe.ingest([
        make_valid("CLM-A", billed_amount=100, allowed_amount=80, paid_amount=60),
        make_valid("CLM-B", billed_amount=200, allowed_amount=150, paid_amount=0,
                   status="denied", denial_reason="duplicate claim"),
    ])
    (m,) = pipe.monthly_financials()
    assert m["month"] == "2026-11"
    assert m["claims"] == 2
    assert m["billed"] == 300.0 and m["allowed"] == 230.0 and m["paid"] == 60.0
    assert m["denied"] == 1 and m["denial_rate"] == 0.5
    assert next(r for r in pipe.reconcile() if r["check"] == "denied claims: monthly view")["ok"]


def test_denial_reasons_and_plan_mix(tmp_path):
    pipe = Pipeline(tmp_path / "claims.csv")
    pipe.ingest([
        make_valid("CLM-A", status="denied", paid_amount=0,
                   denial_reason="duplicate claim"),
        make_valid("CLM-B", status="denied", paid_amount=0,
                   denial_reason="duplicate claim"),
        make_valid("CLM-C", plan_type="HMO"),
    ])
    assert pipe.denial_reasons() == [("duplicate claim", 2)]
    assert dict(pipe.plan_mix()) == {"PPO": 2, "HMO": 1}


def test_plan_performance_rates(tmp_path):
    pipe = Pipeline(tmp_path / "c.csv")
    pipe.ingest([
        make_valid("CLM-A", plan_type="PPO", billed_amount=100, allowed_amount=80, paid_amount=60),
        make_valid("CLM-B", plan_type="PPO", billed_amount=100, allowed_amount=80, paid_amount=0,
                   status="denied", denial_reason="duplicate claim"),
        make_valid("CLM-C", plan_type="HMO", billed_amount=50, allowed_amount=40, paid_amount=40),
    ])
    perf = {r["plan"]: r for r in pipe.plan_performance()}
    assert perf["PPO"]["claims"] == 2
    assert perf["PPO"]["denial_rate"] == 0.5
    assert perf["PPO"]["paid_to_billed"] == 0.3
    assert perf["HMO"]["denial_rate"] == 0.0
    assert pipe.plan_performance()[0]["plan"] == "PPO"  # most claims first


def test_report_includes_plan_performance_table():
    from healthdata import report
    md = report.render_markdown([], [], [], 0, plan_perf=[
        {"plan": "PPO", "claims": 2, "denial_rate": 0.5, "paid_to_billed": 0.3}])
    assert "## Plan performance" in md and "| PPO | 2 | 50.0% | 30.0% |" in md


def test_procedure_summary_ranks_by_paid(tmp_path):
    pipe = Pipeline(tmp_path / "c.csv")
    pipe.ingest([
        make_valid("CLM-A", procedure_code="27447", billed_amount=1000, allowed_amount=900, paid_amount=800),
        make_valid("CLM-B", procedure_code="99213", billed_amount=100, allowed_amount=80, paid_amount=70),
        make_valid("CLM-C", procedure_code="99213", billed_amount=200, allowed_amount=0, paid_amount=0,
                   status="denied", denial_reason="duplicate claim"),
    ])
    out = pipe.procedure_summary()
    assert [r["code"] for r in out] == ["27447", "99213"]
    assert out[1]["claims"] == 2 and out[1]["avg_billed"] == 150.0
    assert out[1]["denial_rate"] == 0.5
    assert len(pipe.procedure_summary(top=1)) == 1


def test_report_includes_procedure_table():
    from healthdata import report
    md = report.render_markdown([], [], [], 0, procedures=[
        {"code": "99213", "claims": 2, "avg_billed": 150.0, "paid": 70.0, "denial_rate": 0.5}])
    assert "## Top procedures by paid amount" in md and "| 99213 | 2 |" in md


def test_high_utilizers_threshold_and_share(tmp_path):
    pipe = Pipeline(tmp_path / "c.csv")
    pipe.ingest(
        [make_valid(f"CLM-H{i}", member_id="MBR-0001", billed_amount=100,
                    allowed_amount=80, paid_amount=60) for i in range(3)]
        + [make_valid("CLM-L1", member_id="MBR-0002", billed_amount=100,
                      allowed_amount=80, paid_amount=60)])
    out = pipe.high_utilizers(min_claims=3)
    assert out["members_total"] == 2 and out["high_utilizers"] == 1
    assert out["share_of_paid"] == 0.75  # 180 of 240
    assert out["top"] == [{"member_id": "MBR-0001", "claims": 3, "paid": 180.0}]
    assert pipe.high_utilizers(min_claims=4)["high_utilizers"] == 0


def test_high_utilizers_empty_store(tmp_path):
    out = Pipeline(tmp_path / "none.csv").high_utilizers()
    assert out["members_total"] == 0 and out["share_of_paid"] == 0.0


def test_report_includes_utilization_section():
    from healthdata import report
    md = report.render_markdown([], [], [], 0, utilization={
        "members_total": 10, "high_utilizers": 2, "share_of_paid": 0.25,
        "top": [{"member_id": "MBR-0001", "claims": 4, "paid": 900.0}]})
    assert "## Member utilization" in md and "| MBR-0001 | 4 | $900 |" in md


def test_age_band_costs_order_and_math(tmp_path):
    pipe = Pipeline(tmp_path / "c.csv")
    pipe.ingest([
        make_valid("CLM-1", age_band="60-74", billed_amount=100, allowed_amount=80, paid_amount=60),
        make_valid("CLM-2", age_band="0-17", billed_amount=100, allowed_amount=80, paid_amount=40),
        make_valid("CLM-3", age_band="0-17", billed_amount=100, allowed_amount=0, paid_amount=0,
                   status="denied", denial_reason="duplicate claim"),
    ])
    out = pipe.age_band_costs()
    assert [b["age_band"] for b in out] == ["0-17", "60-74"]  # natural age order
    assert out[0]["avg_paid"] == 20.0 and out[0]["denial_rate"] == 0.5


def test_age_band_chart_written(tmp_path):
    from healthdata import report
    bands = [{"age_band": "0-17", "claims": 2, "avg_paid": 20.0, "denial_rate": 0.5}]
    assert report.plot_age_band_costs(bands, tmp_path / "a.png")
    assert (tmp_path / "a.png").stat().st_size > 1000
    assert report.plot_age_band_costs([], tmp_path / "b.png") is False


def test_denial_reasons_by_plan(tmp_path):
    pipe = Pipeline(tmp_path / "c.csv")
    den = dict(status="denied", paid_amount=0, allowed_amount=0, billed_amount=100)
    pipe.ingest([
        make_valid("CLM-1", plan_type="PPO", denial_reason="duplicate claim", **den),
        make_valid("CLM-2", plan_type="PPO", denial_reason="duplicate claim", **den),
        make_valid("CLM-3", plan_type="PPO", denial_reason="timely filing exceeded", **den),
        make_valid("CLM-4", plan_type="HMO", denial_reason="out-of-network provider", **den),
        make_valid("CLM-5", plan_type="HMO"),  # paid, ignored
    ])
    out = pipe.denial_reasons_by_plan()
    assert list(out) == ["HMO", "PPO"]
    assert out["PPO"] == [("duplicate claim", 2), ("timely filing exceeded", 1)]
    assert out["HMO"] == [("out-of-network provider", 1)]


def test_report_renders_reasons_by_plan():
    from healthdata import report
    md = report.render_markdown([], [], [], 0, reasons_by_plan={
        "PPO": [("duplicate claim", 2), ("timely filing exceeded", 1)]})
    assert "| PPO | 3 | duplicate claim | 2 |" in md


def test_potential_duplicates_groups_same_service(tmp_path):
    pipe = Pipeline(tmp_path / "c.csv")
    same = dict(member_id="MBR-0001", procedure_code="99213", service_date="2026-11-01")
    pipe.ingest([
        make_valid("CLM-1", paid_amount=50, allowed_amount=60, billed_amount=100, **same),
        make_valid("CLM-2", paid_amount=40, allowed_amount=60, billed_amount=100, **same),
        make_valid("CLM-3", member_id="MBR-0001", procedure_code="99213",
                   service_date="2026-11-02"),  # different date
        make_valid("CLM-4", member_id="MBR-0002", procedure_code="99213",
                   service_date="2026-11-01"),  # different member
    ])
    out = pipe.potential_duplicates()
    assert len(out) == 1
    assert out[0]["claim_ids"] == ["CLM-1", "CLM-2"] and out[0]["paid"] == 90.0
    assert Pipeline(tmp_path / "empty.csv").potential_duplicates() == []


def test_report_renders_duplicates_section_even_when_empty():
    from healthdata import report
    assert "0 groups" in report.render_markdown([], [], [], 0, duplicates=[])
    md = report.render_markdown([], [], [], 0, duplicates=[{
        "member_id": "MBR-0001", "procedure_code": "99213", "service_date": "2026-11-01",
        "claim_ids": ["A", "B"], "paid": 90.0}])
    assert "| MBR-0001 | 99213 | 2026-11-01 | 2 | $90 |" in md


def test_monthly_trend_changes(tmp_path):
    pipe = Pipeline(tmp_path / "c.csv")
    pipe.ingest([
        make_valid("CLM-1", service_date="2026-09-05", paid_amount=100, allowed_amount=100, billed_amount=200),
        make_valid("CLM-2", service_date="2026-09-06", paid_amount=100, allowed_amount=100, billed_amount=200),
        make_valid("CLM-3", service_date="2026-10-05", paid_amount=300, allowed_amount=300, billed_amount=400),
        make_valid("CLM-4", service_date="2026-10-06", status="denied", paid_amount=0,
                   allowed_amount=0, billed_amount=100, denial_reason="duplicate claim"),
        make_valid("CLM-5", service_date="2026-10-07", paid_amount=0, allowed_amount=0,
                   billed_amount=100, status="denied", denial_reason="duplicate claim"),
        make_valid("CLM-6", service_date="2026-10-08", paid_amount=100, allowed_amount=100, billed_amount=200),
    ])
    first, second = pipe.monthly_trend()
    assert first["claims_change"] is None and first["denial_rate_pp"] is None
    assert second["claims_change"] == 1.0   # 2 -> 4 claims
    assert second["paid_change"] == 1.0     # 200 -> 400
    assert second["denial_rate_pp"] == 50.0  # 0% -> 50%


def test_report_renders_trend_table():
    from healthdata import report
    md = report.render_markdown([], [], [], 0, trend=[
        {"month": "2026-09", "claims_change": None, "paid_change": None, "denial_rate_pp": None},
        {"month": "2026-10", "claims_change": 0.25, "paid_change": -0.1, "denial_rate_pp": 1.5}])
    assert "| 2026-10 | +25.0% | -10.0% | +1.50 pp |" in md and "| 2026-09 | - | - | - |" in md


def test_plan_cost_sharing_math_and_excludes_denied(tmp_path):
    pipe = Pipeline(tmp_path / "c.csv")
    pipe.ingest([
        make_valid("CLM-1", plan_type="PPO", billed_amount=100, allowed_amount=80, paid_amount=60),
        make_valid("CLM-2", plan_type="PPO", billed_amount=100, allowed_amount=80, paid_amount=40),
        make_valid("CLM-3", plan_type="HMO", billed_amount=100, allowed_amount=50, paid_amount=50),
        make_valid("CLM-4", plan_type="HMO", billed_amount=900, allowed_amount=0, paid_amount=0,
                   status="denied", denial_reason="duplicate claim"),
    ])
    out = {r["plan"]: r for r in pipe.plan_cost_sharing()}
    assert out["PPO"]["network_discount"] == 0.2          # 1 - 160/200
    assert out["PPO"]["member_cost_share"] == 0.375       # (160-100)/160
    assert out["HMO"] == {"plan": "HMO", "claims": 1, "network_discount": 0.5,
                          "member_cost_share": 0.0}       # denied claim ignored
    assert [r["plan"] for r in pipe.plan_cost_sharing()] == ["PPO", "HMO"]  # highest share first


def test_cost_sharing_section_renders_with_illustrative_label():
    from healthdata import report
    md = report.render_markdown([], [], [], 0, cost_sharing=[
        {"plan": "PPO", "claims": 2, "network_discount": 0.2, "member_cost_share": 0.375}])
    assert "| PPO | 2 | 20.0% | 37.5% |" in md and "Illustrative" in md


def _cell(plan, month, n, denied, start=0):
    return [make_valid(f"CLM-{plan}-{month}-{start + i}", plan_type=plan, service_date=f"{month}-10",
                       status="denied" if i < denied else "paid",
                       denial_reason="duplicate claim" if i < denied else "",
                       paid_amount=0 if i < denied else 60) for i in range(n)]


def test_denial_rate_outliers_flags_high_cell_and_skips_small(tmp_path):
    pipe = Pipeline(tmp_path / "c.csv")
    claims = (_cell("PPO", "2026-09", 100, 5) + _cell("HMO", "2026-09", 100, 5)
              + _cell("PPO", "2026-10", 100, 5) + _cell("HMO", "2026-10", 100, 40)
              + _cell("HDHP", "2026-10", 10, 10))          # tiny cell: skipped
    pipe.ingest(claims)
    out = pipe.denial_rate_outliers()
    assert (out[0]["plan"], out[0]["month"]) == ("HMO", "2026-10")  # largest |z| first
    assert out[0]["z"] > 2 and out[0]["denial_rate"] == 0.4
    assert all(o["plan"] != "HDHP" for o in out)                    # 10-claim cell skipped
    assert any(o["z"] < 0 for o in out)                             # unusually low cells flagged too


def test_denial_rate_outliers_edge_cases(tmp_path):
    assert Pipeline(tmp_path / "e.csv").denial_rate_outliers() == []      # empty store
    pipe = Pipeline(tmp_path / "u.csv")
    pipe.ingest(_cell("PPO", "2026-10", 50, 0))                            # no denials at all
    assert pipe.denial_rate_outliers() == []


def test_outlier_section_renders_both_states():
    from healthdata import report
    md = report.render_markdown([], [], [], 0, outliers=[
        {"plan": "HMO", "month": "2026-10", "claims": 100, "denial_rate": 0.4,
         "overall_rate": 0.1, "z": 5.2}])
    assert "| HMO | 2026-10 | 100 | 40.0% | 10.0% | +5.20 |" in md and "Flags are prompts to investigate, not findings" in md
    assert "No plan/month cells" in report.render_markdown([], [], [], 0, outliers=[])


def test_paid_concentration_math(tmp_path):
    pipe = Pipeline(tmp_path / "c.csv")
    paid = [1000] + [10] * 99                               # 100 claims, total 1990
    pipe.ingest([make_valid(f"CLM-{i}", billed_amount=2000, allowed_amount=1500, paid_amount=p)
                 for i, p in enumerate(paid)])
    out = pipe.paid_concentration()
    assert out["claims"] == 100 and out["total_paid"] == 1990.0
    tiers = {t["top_pct"]: t for t in out["tiers"]}
    assert tiers[0.01]["claims"] == 1 and tiers[0.01]["share_of_paid"] == 0.5025   # 1000/1990
    assert tiers[0.05]["claims"] == 5 and tiers[0.05]["share_of_paid"] == 0.5226   # 1040/1990
    assert tiers[0.10]["claims"] == 10


def test_paid_concentration_tiny_and_empty_stores(tmp_path):
    assert Pipeline(tmp_path / "e.csv").paid_concentration()["tiers"] == []
    pipe = Pipeline(tmp_path / "one.csv")
    pipe.ingest([make_valid("CLM-1", paid_amount=60)])
    out = pipe.paid_concentration()
    assert [t["claims"] for t in out["tiers"]] == [1, 1, 1]       # at least one claim per tier
    assert all(t["share_of_paid"] == 1.0 for t in out["tiers"])
    pipe2 = Pipeline(tmp_path / "den.csv")
    pipe2.ingest([make_valid("CLM-D", paid_amount=0, allowed_amount=0, status="denied",
                             denial_reason="duplicate claim")])
    assert pipe2.paid_concentration()["tiers"] == []              # zero total: no division


def test_concentration_section_renders():
    from healthdata import report
    md = report.render_markdown([], [], [], 0, concentration={
        "claims": 100, "total_paid": 1990.0,
        "tiers": [{"top_pct": 0.01, "claims": 1, "share_of_paid": 0.5025}]})
    assert "| top 1% | 1 | 50.2% |" in md or "| top 1% | 1 | 50.3% |" in md


def test_paid_curve_shape_and_values(tmp_path):
    pipe = Pipeline(tmp_path / "c.csv")
    pipe.ingest([make_valid(f"CLM-{i}", billed_amount=2000, allowed_amount=1500, paid_amount=p)
                 for i, p in enumerate([60, 20, 10, 10])])      # total 100
    curve = pipe.paid_curve(points=4)
    assert curve == [(0.0, 0.0), (0.25, 0.6), (0.5, 0.8), (0.75, 0.9), (1.0, 1.0)]
    shares = [c[1] for c in pipe.paid_curve(points=20)]
    assert shares == sorted(shares) and shares[-1] == 1.0       # monotonic, ends at 100%
    assert Pipeline(tmp_path / "e.csv").paid_curve() == []
    assert pipe.paid_curve(points=0) == []


def test_concentration_chart_renders(tmp_path):
    from healthdata import report
    assert report.plot_paid_concentration([(0.0, 0.0), (0.5, 0.8), (1.0, 1.0)], tmp_path / "c.png") is True
    assert (tmp_path / "c.png").stat().st_size > 1000
    assert report.plot_paid_concentration([], tmp_path / "x.png") is False


def test_procedures_by_denial_reason_ranking_and_ties(tmp_path):
    pipe = Pipeline(tmp_path / "c.csv")
    def den(i, proc, reason):
        return make_valid(f"CLM-D{i}", procedure_code=proc, status="denied", paid_amount=0,
                          allowed_amount=0, denial_reason=reason)
    claims = ([den(i, "27447", "missing prior authorization") for i in range(3)]
              + [den(10 + i, "99213", "missing prior authorization") for i in range(2)]
              + [den(20, "70553", "missing prior authorization")]
              + [den(30, "99213", "duplicate claim"), den(31, "93000", "duplicate claim")]
              + [make_valid("CLM-OK1"), make_valid("CLM-OK2")])        # paid claims are ignored
    pipe.ingest(claims)
    out = pipe.procedures_by_denial_reason(top_reasons=2, top_procs=2)
    assert [d["reason"] for d in out] == ["missing prior authorization", "duplicate claim"]
    top = out[0]
    assert top["denials"] == 6
    assert top["procedures"] == [{"code": "27447", "denials": 3, "share": 0.5},
                                 {"code": "99213", "denials": 2, "share": 0.3333}]
    assert [p["code"] for p in out[1]["procedures"]] == ["93000", "99213"]   # tie: code order
    assert Pipeline(tmp_path / "e.csv").procedures_by_denial_reason() == []


def test_denial_procs_section_renders():
    from healthdata import report
    md = report.render_markdown([], [], [], 0, denial_procs=[
        {"reason": "duplicate claim", "denials": 4,
         "procedures": [{"code": "99213", "denials": 3, "share": 0.75}]}])
    assert "| duplicate claim | 4 | 99213 (75%) |" in md


def test_procedure_discounts_ratio_filter_and_order(tmp_path):
    pipe = Pipeline(tmp_path / "d.csv")
    rows = [make_valid(f"CLM-A{i}", procedure_code="99213", billed_amount=100, allowed_amount=60, paid_amount=50)
            for i in range(20)]
    rows += [make_valid(f"CLM-B{i}", procedure_code="93000", billed_amount=100, allowed_amount=40, paid_amount=30)
             for i in range(20)]
    rows += [make_valid(f"CLM-C{i}", procedure_code="99214", billed_amount=100, allowed_amount=10, paid_amount=5)
             for i in range(3)]                                   # too few claims
    rows += [make_valid(f"CLM-D{i}", procedure_code="93000", billed_amount=500, allowed_amount=0, paid_amount=0,
                        status="denied", denial_reason="duplicate claim") for i in range(5)]
    pipe.ingest(rows)
    out = pipe.procedure_discounts()
    assert [d["procedure"] for d in out] == ["93000", "99213"]    # lowest ratio first, 99214 skipped
    assert out[0]["allowed_to_billed"] == 0.4 and out[0]["claims"] == 20   # denied excluded
    assert Pipeline(tmp_path / "e.csv").procedure_discounts() == []


def test_discount_section_renders():
    from healthdata import report
    md = report.render_markdown([], [], [], 0, discounts=[
        {"procedure": "93000", "claims": 20, "billed": 2000.0, "allowed": 800.0, "allowed_to_billed": 0.4}])
    assert "| 93000 | 20 | $2,000 | $800 | 40.0% |" in md
    assert "Allowed-to-billed" not in report.render_markdown([], [], [], 0, discounts=[])


def test_denied_dollars_by_reason(tmp_path):
    pipe = Pipeline(tmp_path / "dd.csv")
    pipe.ingest([
        make_valid("CLM-1", billed_amount=900, allowed_amount=0, paid_amount=0, status="denied",
                   denial_reason="not covered"),
        make_valid("CLM-2", billed_amount=100, allowed_amount=0, paid_amount=0, status="denied",
                   denial_reason="duplicate claim"),
        make_valid("CLM-3", billed_amount=100, allowed_amount=0, paid_amount=0, status="denied",
                   denial_reason="duplicate claim"),
        make_valid("CLM-4", billed_amount=5000, allowed_amount=3000, paid_amount=2500),   # paid: ignored
    ])
    out = pipe.denied_dollars_by_reason()
    assert [d["reason"] for d in out] == ["not covered", "duplicate claim"]
    assert out[0]["billed"] == 900.0 and out[0]["share"] == 0.8182     # 900/1100
    assert out[1]["claims"] == 2 and out[1]["avg_billed"] == 100.0
    assert Pipeline(tmp_path / "e.csv").denied_dollars_by_reason() == []


def test_denied_dollars_section_renders():
    from healthdata import report
    md = report.render_markdown([], [], [], 0, denied_dollars=[
        {"reason": "not covered", "claims": 3, "billed": 900.0, "share": 0.5, "avg_billed": 300.0}])
    assert "| not covered | 3 | $900 | 50.0% | $300 |" in md
    assert "Denied dollars" not in report.render_markdown([], [], [], 0, denied_dollars=[])


def test_repeat_denial_members(tmp_path):
    pipe = Pipeline(tmp_path / "rd.csv")
    den = dict(allowed_amount=0, paid_amount=0, status="denied", denial_reason="not covered")
    rows = [make_valid(f"CLM-A{i}", member_id="MBR-0001", **den) for i in range(4)]
    rows += [make_valid("CLM-A9", member_id="MBR-0001")]
    rows += [make_valid(f"CLM-B{i}", member_id="MBR-0002", **den) for i in range(3)]
    rows += [make_valid(f"CLM-C{i}", member_id="MBR-0003", **den) for i in range(2)]   # below threshold
    pipe.ingest(rows)
    out = pipe.repeat_denial_members()
    assert [(d["member"], d["denied"], d["claims"]) for d in out] == [("MBR-0001", 4, 5), ("MBR-0002", 3, 3)]
    assert out[0]["denial_rate"] == 0.8
    assert pipe.repeat_denial_members(min_denials=5) == []


def test_repeat_denials_section_renders():
    from healthdata import report
    md = report.render_markdown([], [], [], 0, repeat_denials=[
        {"member": "MBR-0001", "claims": 5, "denied": 4, "denial_rate": 0.8}])
    assert "| MBR-0001 | 5 | 4 | 80.0% |" in md
    assert "repeated denials" not in report.render_markdown([], [], [], 0, repeat_denials=[])


def test_plan_per_member(tmp_path):
    pipe = Pipeline(tmp_path / "pm.csv")
    pipe.ingest([
        make_valid("CLM-1", plan_type="PPO", member_id="MBR-1", allowed_amount=100, paid_amount=100),
        make_valid("CLM-2", plan_type="PPO", member_id="MBR-1", paid_amount=50),
        make_valid("CLM-3", plan_type="PPO", member_id="MBR-2", paid_amount=50),
        make_valid("CLM-4", plan_type="HMO", member_id="MBR-3", paid_amount=40),
    ])
    out = pipe.plan_per_member()
    assert [d["plan"] for d in out] == ["PPO", "HMO"]
    assert out[0] == {"plan": "PPO", "members": 2, "claims": 3, "claims_per_member": 1.5,
                      "paid_per_member": 100.0}
    assert Pipeline(tmp_path / "e.csv").plan_per_member() == []


def test_per_member_section_renders():
    from healthdata import report
    md = report.render_markdown([], [], [], 0, per_member=[
        {"plan": "PPO", "members": 2, "claims": 3, "claims_per_member": 1.5, "paid_per_member": 100.0}])
    assert "| PPO | 2 | 3 | 1.50 | $100 |" in md
    assert "Cost per member" not in report.render_markdown([], [], [], 0, per_member=[])


def test_reconcile_passes_on_clean_store_and_catches_dropped_rows(tmp_path):
    from healthdata.claims import ClaimGenerator
    pipe = Pipeline(tmp_path / "r.csv")
    pipe.ingest(ClaimGenerator(seed=33).claims(250, service_date=dt.date(2026, 12, 1), spread_days=90))   # fixed: check count follows the years stored
    out = pipe.reconcile()
    assert len(out) == 80 and all(r["ok"] for r in out)
    # a blank plan_type silently drops the row from the plan views: reconcile must say so
    store = pipe.load_store()
    victim = next(iter(store.values()))
    victim["plan_type"] = ""
    import csv
    from healthdata.pipeline import FIELDNAMES
    with (tmp_path / "r.csv").open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=FIELDNAMES); w.writeheader(); w.writerows(store.values())
    bad = {r["check"] for r in pipe.reconcile() if not r["ok"]}
    assert {"claims: plan mix", "claims: plan performance"} <= bad or "claims: plan mix" in bad
    assert "claims: monthly view" not in bad
    assert Pipeline(tmp_path / "empty.csv").reconcile()[0]["ok"] is True


def test_reconciliation_section_renders_pass_and_fail():
    from healthdata import report
    ok = report.render_markdown([], [], [], 0, reconciliation=[
        {"check": "claims: plan mix", "view": 10, "store": 10, "ok": True}])
    assert "accounts for the whole store" in ok and "| claims: plan mix | 10 | 10 | yes |" in ok
    bad = report.render_markdown([], [], [], 0, reconciliation=[
        {"check": "claims: plan mix", "view": 9, "store": 10, "ok": False}])
    assert "1 view(s) do not match" in bad and "**NO**" in bad


def test_claim_size_bands_edges_shares_and_totals(tmp_path):
    pipe = Pipeline(tmp_path / "s.csv")
    pipe.ingest([
        make_valid("CLM-1", billed_amount=99.99, allowed_amount=50, paid_amount=40),
        make_valid("CLM-2", billed_amount=100, allowed_amount=80, paid_amount=60),       # edge: next band
        make_valid("CLM-3", billed_amount=9999.99, allowed_amount=5000, paid_amount=4000),
        make_valid("CLM-4", billed_amount=10000, allowed_amount=8000, paid_amount=5900,
                   status="adjusted"),
        make_valid("CLM-5", billed_amount=20000, allowed_amount=0, paid_amount=0, status="denied",
                   denial_reason="not covered"),
    ])
    out = {b["band"]: b for b in pipe.claim_size_bands()}
    assert [b["claims"] for b in pipe.claim_size_bands()] == [1, 1, 1, 2]
    assert out["$100-$999"]["paid"] == 60.0
    big = out["$10,000+"]
    assert big["denial_rate"] == 0.5 and big["claim_share"] == 0.4
    assert abs(sum(b["paid_share"] for b in out.values()) - 1.0) < 0.001
    assert sum(b["claims"] for b in out.values()) == 5          # every claim in exactly one band
    assert all(b["claims"] == 0 for b in Pipeline(tmp_path / "e.csv").claim_size_bands())


def test_size_band_section_renders_only_with_claims():
    from healthdata import report
    row = {"band": "under $100", "claims": 3, "claim_share": 0.6, "paid": 120.0, "paid_share": 0.1,
           "denial_rate": 0.0}
    assert "| under $100 | 3 | 60.0% | $120 | 10.0% | 0.0% |" in report.render_markdown([], [], [], 0, size_bands=[row])
    assert "billed-amount band" not in report.render_markdown([], [], [], 0, size_bands=[dict(row, claims=0)])


def test_duplicate_leakage_original_catch_leak_and_unsupported(tmp_path):
    pipe = Pipeline(tmp_path / "dl.csv")
    dup = dict(allowed_amount=0, paid_amount=0, status="denied", denial_reason="duplicate claim")
    pipe.ingest([
        # group 1: original paid, repeat caught
        make_valid("CLM-A1", member_id="M1", procedure_code="99213", paid_amount=50),
        make_valid("CLM-A2", member_id="M1", procedure_code="99213", **dup),
        # group 2: original paid, repeat also paid (leak 40), third denied for another reason
        make_valid("CLM-B1", member_id="M2", procedure_code="99213", paid_amount=50),
        make_valid("CLM-B2", member_id="M2", procedure_code="99213", paid_amount=40),
        make_valid("CLM-B3", member_id="M2", procedure_code="99213", allowed_amount=0, paid_amount=0,
                   status="denied", denial_reason="not covered"),
        # lone claim denied as duplicate: unsupported
        make_valid("CLM-C1", member_id="M3", procedure_code="99213", **dup),
        # lone normal claim
        make_valid("CLM-D1", member_id="M4", procedure_code="99213", paid_amount=10),
    ])
    out = pipe.duplicate_leakage()
    assert out == {"groups": 2, "later_claims": 3, "caught": 1, "leaked_claims": 1, "leaked_paid": 40.0,
                   "unsupported_duplicate_denials": 1, "duplicate_denials_nothing_paid": 1,
                   "nothing_paid_groups": 1, "nothing_paid_billed": 100.0,
                   "nothing_paid_by_other_claim": {"no other claim": 1},
                   "leaked_by_procedure": [{"procedure": "99213", "claims": 1, "paid": 40.0}],
                   "leaked_without_earlier_paid": {"claims": 0, "paid": 0},
                   "leaked_by_billed_match": [{"match": "same billed and diagnosis", "claims": 1, "paid": 40.0}]}
    assert Pipeline(tmp_path / "e.csv").duplicate_leakage()["groups"] == 0


def test_leakage_section_renders_only_with_findings():
    from healthdata import report
    d = {"groups": 2, "later_claims": 3, "caught": 1, "leaked_claims": 1, "leaked_paid": 40.0,
         "unsupported_duplicate_denials": 1}
    md = report.render_markdown([], [], [], 0, dup_leakage=d)
    assert "$40 to review" in md and "no matching original: 1" in md
    assert "leakage screen" not in report.render_markdown([], [], [], 0, dup_leakage=dict(d, groups=0, unsupported_duplicate_denials=0))


def test_member_claim_distribution_buckets_and_shares(tmp_path):
    pipe = Pipeline(tmp_path / "md.csv")
    rows = [make_valid("CLM-A1", member_id="M1", paid_amount=10)]
    rows += [make_valid(f"CLM-B{i}", member_id="M2", paid_amount=20) for i in range(2)]
    rows += [make_valid(f"CLM-C{i}", member_id="M3", paid_amount=30) for i in range(5)]   # 4+ bucket
    pipe.ingest(rows)
    out = {b["bucket"]: b for b in pipe.member_claim_distribution()}
    assert out["1 claim"]["members"] == 1 and out["2 claims"]["paid"] == 40.0
    assert out["3 claims"]["members"] == 0
    assert out["4+ claims"]["members"] == 1 and out["4+ claims"]["paid"] == 150.0
    assert abs(sum(b["member_share"] for b in out.values()) - 1.0) < 0.001
    assert abs(sum(b["paid_share"] for b in out.values()) - 1.0) < 0.001
    assert all(b["members"] == 0 for b in Pipeline(tmp_path / "e.csv").member_claim_distribution())


def test_member_dist_section_renders_only_with_members():
    from healthdata import report
    row = {"bucket": "1 claim", "members": 3, "member_share": 0.5, "paid": 90.0, "paid_share": 0.25}
    assert "| 1 claim | 3 | 50.0% | $90 | 25.0% |" in report.render_markdown([], [], [], 0, member_dist=[row])
    assert "Members by number" not in report.render_markdown([], [], [], 0, member_dist=[dict(row, members=0)])


def test_status_breakdown_order_shares_and_totals(tmp_path):
    pipe = Pipeline(tmp_path / "sb.csv")
    pipe.ingest([
        make_valid("CLM-1", status="paid", billed_amount=100, allowed_amount=80, paid_amount=60),
        make_valid("CLM-2", status="paid", billed_amount=100, allowed_amount=80, paid_amount=40),
        make_valid("CLM-3", status="adjusted", billed_amount=200, allowed_amount=150, paid_amount=100),
        make_valid("CLM-4", status="denied", billed_amount=500, allowed_amount=0, paid_amount=0,
                   denial_reason="not covered"),
    ])
    out = pipe.status_breakdown()
    assert [s["status"] for s in out] == ["paid", "adjusted", "denied"]
    assert out[0] == {"status": "paid", "claims": 2, "share": 0.5, "billed": 200.0, "paid": 100.0}
    assert out[2]["paid"] == 0.0 and out[2]["billed"] == 500.0
    assert sum(s["claims"] for s in out) == 4
    assert Pipeline(tmp_path / "e.csv").status_breakdown() == []


def test_status_section_renders():
    from healthdata import report
    md = report.render_markdown([], [], [], 0, statuses=[
        {"status": "paid", "claims": 3, "share": 0.75, "billed": 300.0, "paid": 200.0}])
    assert "| paid | 3 | 75.0% | $300 | $200 |" in md


def test_diagnosis_summary_math_descriptions_and_order(tmp_path):
    pipe = Pipeline(tmp_path / "dx.csv")
    pipe.ingest([
        make_valid("CLM-1", diagnosis_code="I10", billed_amount=100, allowed_amount=80, paid_amount=60),
        make_valid("CLM-2", diagnosis_code="I10", billed_amount=300, allowed_amount=200, paid_amount=140),
        make_valid("CLM-3", diagnosis_code="R51", billed_amount=500, allowed_amount=400, paid_amount=300),
        make_valid("CLM-4", diagnosis_code="M54.5", billed_amount=100, allowed_amount=0, paid_amount=0,
                   status="denied", denial_reason="not covered"),
    ])
    out = pipe.diagnosis_summary()
    assert [d["code"] for d in out][:2] == ["R51", "I10"]
    assert out[1] == {"code": "I10", "description": "Essential hypertension", "claims": 2,
                      "avg_billed": 200.0, "paid": 200.0, "denial_rate": 0.0}
    m54 = next(d for d in out if d["code"] == "M54.5")
    assert m54["denial_rate"] == 1.0 and m54["paid"] == 0.0
    assert Pipeline(tmp_path / "e.csv").diagnosis_summary() == []


def test_diagnosis_section_renders():
    from healthdata import report
    md = report.render_markdown([], [], [], 0, diagnoses=[
        {"code": "I10", "description": "Essential hypertension", "claims": 2, "avg_billed": 200.0,
         "paid": 200.0, "denial_rate": 0.0}])
    assert "| I10 | Essential hypertension | 2 | $200 | $200 | 0.0% |" in md


def test_store_summary_totals_and_empty(tmp_path):
    pipe = Pipeline(tmp_path / "ss.csv")
    assert pipe.store_summary()["claims"] == 0 and pipe.store_summary()["first_month"] is None
    pipe.ingest([
        make_valid("CLM-1", member_id="M1", service_date="2026-09-15", billed_amount=100,
                   allowed_amount=80, paid_amount=60),
        make_valid("CLM-2", member_id="M2", service_date="2026-11-02", billed_amount=200,
                   allowed_amount=0, paid_amount=0, status="denied", denial_reason="not covered"),
    ])
    out = pipe.store_summary()
    assert out["claims"] == 2 and out["members"] == 2 and out["months"] == 2
    assert out["first_month"] == "2026-09" and out["last_month"] == "2026-11"
    assert out["billed"] == 300.0 and out["paid"] == 60.0 and out["denial_rate"] == 0.5
    assert out["origins"] == {"generated": 2}


def test_diagnosis_procedure_pairs_threshold_order_and_render(tmp_path):
    from healthdata import report
    pipe = Pipeline(tmp_path / "pairs.csv")
    rows = [make_valid(f"A-{i}", diagnosis_code="I10", procedure_code="99213",
                       billed_amount=100, allowed_amount=80, paid_amount=50) for i in range(3)]
    rows += [make_valid("A-9", diagnosis_code="I10", procedure_code="99213", billed_amount=100,
                        allowed_amount=0, paid_amount=0, status="denied", denial_reason="not covered")]
    rows += [make_valid(f"B-{i}", diagnosis_code="R51", procedure_code="99214",
                        billed_amount=100, allowed_amount=80, paid_amount=40) for i in range(2)]
    rows += [make_valid("C-1", diagnosis_code="M54.5", procedure_code="99213",
                        billed_amount=100, allowed_amount=80, paid_amount=40)]
    pipe.ingest(rows)
    out = pipe.diagnosis_procedure_pairs(min_claims=2)
    assert out == [
        {"diagnosis": "I10", "procedure": "99213", "claims": 4, "denial_rate": 0.25, "paid": 150.0},
        {"diagnosis": "R51", "procedure": "99214", "claims": 2, "denial_rate": 0.0, "paid": 80.0}]
    assert pipe.diagnosis_procedure_pairs(min_claims=5) == []
    assert Pipeline(tmp_path / "e.csv").diagnosis_procedure_pairs() == []
    md = report.render_markdown([], [], [], 0, dx_proc_pairs=out)
    assert "| I10 | 99213 | 4 | 25.0% | $150 |" in md


def test_denial_reasons_by_month_threshold_ties_and_render(tmp_path):
    from healthdata import report
    pipe = Pipeline(tmp_path / "drm.csv")
    def den(i, month, reason):
        return make_valid(f"D-{month}-{i}", service_date=f"{month}-10", billed_amount=100,
                          allowed_amount=0, paid_amount=0, status="denied", denial_reason=reason)
    rows = [den(i, "2026-10", "not covered") for i in range(3)]
    rows += [den(i + 10, "2026-10", "prior auth missing") for i in range(1)]
    rows += [den(i, "2026-11", "not covered") for i in range(2)]
    rows += [den(i + 5, "2026-11", "prior auth missing") for i in range(2)]   # tie: name order wins
    rows += [den(0, "2026-09", "not covered")]                                # too few denials
    pipe.ingest(rows)
    out = pipe.denial_reasons_by_month(min_denials=4)
    assert out == [
        {"month": "2026-10", "denials": 4, "top_reason": "not covered", "top_share": 0.75},
        {"month": "2026-11", "denials": 4, "top_reason": "not covered", "top_share": 0.5}]
    assert pipe.denial_reasons_by_month(min_denials=5) == []
    assert Pipeline(tmp_path / "e.csv").denial_reasons_by_month() == []
    assert "| 2026-10 | 4 | not covered | 75.0% |" in report.render_markdown([], [], [], 0, reasons_by_month=out)


def test_generator_spreads_dates_and_keeps_repeats_aligned():
    import datetime as dt
    from healthdata.claims import ClaimGenerator
    anchor = dt.date(2026, 11, 23)
    out = ClaimGenerator(seed=7).claims(300, service_date=anchor, spread_days=90)
    days = {dt.date.fromisoformat(c["service_date"]) for c in out}
    assert max(days) <= anchor and min(days) > anchor - dt.timedelta(days=90) and len(days) > 40
    # without spread every claim keeps the single date
    assert {c["service_date"] for c in ClaimGenerator(seed=7).claims(20, service_date=anchor)} == {"2026-11-23"}


def test_redistribution_moves_legacy_batches_only_tags_and_is_idempotent(tmp_path):
    import csv
    from healthdata.pipeline import FIELDNAMES, Pipeline
    pipe = Pipeline(tmp_path / "rd.csv")
    legacy = [make_valid(f"CLM-61123-B01-{i:06d}", member_id=f"MBR-{i:04d}", service_date="2026-11-23",
                         procedure_code="99213") for i in range(1, 41)]
    spread = [make_valid("CLM-61124-B01-000001", service_date="2026-10-01"),
              make_valid("CLM-61124-B01-000002", service_date="2026-11-20")]   # already varied: untouched
    pipe.ingest(legacy + spread)
    # two legacy claims sharing member/procedure/date must keep sharing a date
    pipe.ingest([make_valid("CLM-61123-B01-000100", member_id="MBR-0001", service_date="2026-11-23",
                            procedure_code="99213")])
    import copy
    before = pipe.load_store()
    after = copy.deepcopy(before)
    moved = Pipeline._redistribute_service_dates(after)      # the step alone: no member repairs mixed in
    assert moved > 0 and Pipeline._redistribute_service_dates(after) == 0   # idempotent
    changed = [k for k in after if after[k]["service_date"] != before[k]["service_date"]]
    assert changed and all(k.startswith("CLM-61123-B01") for k in changed)
    assert all(after[k]["data_origin"].endswith("2026-11-23") for k in changed)
    assert all(after[k]["service_date"] <= "2026-11-23" and after[k]["service_date"] > "2026-08-24" for k in after if k.startswith("CLM-61123"))
    for k in changed:                       # only service_date and data_origin differ
        diff = {f for f in FIELDNAMES if after[k].get(f) != before[k].get(f)}
        assert diff <= {"service_date", "data_origin"}
    assert after["CLM-61123-B01-000001"]["service_date"] == after["CLM-61123-B01-000100"]["service_date"]
    assert after["CLM-61124-B01-000001"] == before["CLM-61124-B01-000001"]
    pipe.harmonize_members()
    assert pipe.harmonize_members() == 0     # the full repair pass is idempotent too


def test_origin_tag_composes_without_duplicates():
    from healthdata.pipeline import Pipeline
    row = {"data_origin": "generated"}
    Pipeline._add_origin_tag(row, "2026-11-23")
    assert row["data_origin"] == "regenerated-2026-11-23"
    row = {"data_origin": "regenerated-2026-11-21+2026-11-22"}
    Pipeline._add_origin_tag(row, "2026-11-23"); Pipeline._add_origin_tag(row, "2026-11-23")
    assert row["data_origin"] == "regenerated-2026-11-21+2026-11-22+2026-11-23"


def test_month_concentration_gate_and_monthly_note():
    from healthdata import quality, report
    skewed = [{"claim_id": f"C{i}", "service_date": "2026-11-10"} for i in range(300)]
    assert any("2026-11" in i for i in quality.check_month_concentration(skewed))
    spread = [{"claim_id": f"C{i}", "service_date": f"2026-{(i % 4) + 8:02d}-10"} for i in range(300)]
    assert quality.check_month_concentration(spread) == []
    assert quality.check_month_concentration(skewed[:50]) == []        # too small to judge
    md = report.render_markdown([], [], [], 0)
    assert "not evidence of utilization trends" in md


def test_month_distribution_shares_largest_and_render(tmp_path):
    from healthdata import report
    pipe = Pipeline(tmp_path / "md.csv")
    assert pipe.month_distribution() == []
    pipe.ingest([make_valid("A-1", service_date="2026-09-01"), make_valid("A-2", service_date="2026-10-01"),
                 make_valid("A-3", service_date="2026-10-02"), make_valid("A-4", service_date="2026-10-02")])
    out = pipe.month_distribution()
    assert out == [{"month": "2026-09", "claims": 1, "share": 0.25, "largest": False,
                    "dates_with_claims": 1, "calendar_days": 30},
                   {"month": "2026-10", "claims": 3, "share": 0.75, "largest": True,
                    "dates_with_claims": 2, "calendar_days": 31}]
    md = report.render_markdown([], [], [], 0, month_dist=out)
    assert "| 2026-10 (largest) | 3 | 75.0% | 2 / 31 |" in md
    assert "| 2026-09 | 1 | 25.0% | 1 / 30 |" in md
    assert "not extract completeness or enrollment" in md


def test_denials_by_age_band_rates_order_and_render(tmp_path):
    from healthdata import report
    pipe = Pipeline(tmp_path / "ab.csv")
    assert pipe.denials_by_age_band() == []
    def row(cid, band, **kw):
        return make_valid(cid, member_id=f"MBR-{cid[-1]}00", age_band=band, **kw)
    pipe.ingest([
        row("A-1", "18-29"), row("A-2", "18-29", billed_amount=100, allowed_amount=0, paid_amount=0,
                                  status="denied", denial_reason="not covered"),
        row("B-3", "0-17"),
    ])
    out = pipe.denials_by_age_band()
    assert [o["age_band"] for o in out] == ["0-17", "18-29"]        # AGE_BANDS order
    assert out[1] == {"age_band": "18-29", "claims": 2, "denied": 1, "denial_rate": 0.5,
                      "top_reason": "not covered"}
    assert out[0]["top_reason"] == "" and out[0]["denial_rate"] == 0.0
    md = report.render_markdown([], [], [], 0, age_denials=out)
    assert "| 18-29 | 2 | 1 | 50.0% | not covered |" in md and "| 0-17 | 1 | 0 | 0.0% | - |" in md


def test_member_denial_experience_buckets_and_floor(tmp_path):
    from healthdata import report
    pipe = Pipeline(tmp_path / "mde.csv")
    assert pipe.member_denial_experience()["members"] == 0
    rows = []
    def add(m, i, denied):
        kw = dict(status="denied", denial_reason="not covered", allowed_amount=0, paid_amount=0) if denied else {}
        rows.append(make_valid(f"{m}-{i}", member_id=m, **kw))
    for i in range(3): add("MBR-0001", i, False)            # none
    for i in range(3): add("MBR-0002", i, i == 0)           # one
    for i in range(4): add("MBR-0003", i, i < 2)            # two
    add("MBR-0004", 0, True)                                # below floor
    pipe.ingest(rows)
    out = pipe.member_denial_experience()
    assert out["members"] == 3 and [b["members"] for b in out["buckets"]] == [1, 1, 1]
    assert out["buckets"][0]["share"] == 0.3333
    assert "| 2+ denials | 1 | 33.3% |" in report.render_markdown([], [], [], 0, member_denials=out)


def test_plan_denial_intervals_wilson_and_flag(tmp_path):
    from healthdata import report
    pipe = Pipeline(tmp_path / "wi.csv")
    assert pipe.plan_denial_intervals() == []
    rows = []
    def add(plan, i, denied):
        kw = dict(status="denied", denial_reason="not covered", allowed_amount=0, paid_amount=0) if denied else {}
        rows.append(make_valid(f"{plan}-{i}", plan_type=plan, **kw))
    for i in range(200): add("PPO", i, i < 100)      # 50%
    for i in range(200): add("HMO", i, i < 2)        # 1%
    for i in range(4): add("EPO", i, i == 0)         # tiny: wide interval
    pipe.ingest(rows)
    out = {r["plan"]: r for r in pipe.plan_denial_intervals()}
    assert out["PPO"]["low"] < 0.5 < out["PPO"]["high"] and 0.43 < out["PPO"]["low"] < 0.44
    assert out["HMO"]["differs_from_overall"] and out["PPO"]["differs_from_overall"]
    assert not out["EPO"]["differs_from_overall"] and out["EPO"]["high"] - out["EPO"]["low"] > 0.5
    assert all(0.0 <= r["low"] <= r["denial_rate"] <= r["high"] <= 1.0 for r in out.values())
    assert "| PPO | 200 | 50.0% |" in report.render_markdown([], [], [], 0, plan_intervals=list(out.values()))


def test_paid_concentration_gini(tmp_path):
    from healthdata import report
    pipe = Pipeline(tmp_path / "g.csv")
    assert pipe.paid_concentration()["gini"] is None
    eq = [make_valid(f"E-{i}", billed_amount=100, allowed_amount=80, paid_amount=50) for i in range(4)]
    pipe.ingest(eq)
    assert pipe.paid_concentration()["gini"] == 0.0
    pipe2 = Pipeline(tmp_path / "g2.csv")
    pipe2.ingest([make_valid("U-0", billed_amount=100, allowed_amount=80, paid_amount=60)] +
                 [make_valid(f"U-{i}", billed_amount=100, allowed_amount=0, paid_amount=0,
                             status="denied", denial_reason="not covered") for i in range(1, 4)])
    assert pipe2.paid_concentration()["gini"] == 0.75          # (n-1)/n when one of n holds all
    md = report.render_markdown([], [], [], 0, concentration=pipe2.paid_concentration())
    assert "Gini coefficient of paid per claim: **0.750**" in md


def test_plan_age_matrix_means_thin_cells_and_render(tmp_path):
    from healthdata import report
    pipe = Pipeline(tmp_path / "pa.csv")
    assert pipe.plan_age_matrix()["rows"] == []
    rows = [make_valid(f"A-{i}", plan_type="PPO", age_band="18-29", billed_amount=100, allowed_amount=80,
                       paid_amount=40 if i % 2 else 0, **({} if i % 2 else dict(status="denied", denial_reason="not covered")))
            for i in range(4)]                                   # mean (0+40+0+40)/4 = 20
    rows += [make_valid("B-0", plan_type="PPO", age_band="0-17")]  # thin cell
    rows += [make_valid(f"C-{i}", plan_type="HMO", age_band="0-17", billed_amount=100, allowed_amount=80, paid_amount=60)
             for i in range(4)]
    pipe.ingest(rows)
    out = pipe.plan_age_matrix(min_claims=4)
    assert out["bands"] == ["0-17", "18-29"]
    by = {r["plan"]: r["avg_paid"] for r in out["rows"]}
    assert by["PPO"] == [None, 20.0] and by["HMO"] == [60.0, None]
    md = report.render_markdown([], [], [], 0, plan_age=out)
    assert "| PPO | - | $20 |" in md and "| HMO | $60 | - |" in md


def test_procedure_denial_screen_flags_outlier_only_and_renders(tmp_path):
    from healthdata import report
    pipe = Pipeline(tmp_path / "ps.csv")
    assert pipe.procedure_denial_screen()["tested"] == 0
    rows = []
    def add(code, i, denied):
        kw = dict(status="denied", denial_reason="not covered", allowed_amount=0, paid_amount=0) if denied else {}
        rows.append(make_valid(f"{code}-{i}", procedure_code=code, **kw))
    for i in range(200): add("99213", i, i < 20)     # 10%
    for i in range(200): add("99214", i, i < 22)     # 11%
    for i in range(200): add("43239", i, i < 18)     # 9%
    for i in range(50): add("93000", i, i < 25)      # 50%: clear outlier
    for i in range(10): add("80053", i, False)       # under floor: skipped
    pipe.ingest(rows)
    out = pipe.procedure_denial_screen()
    assert out["tested"] == 4 and [h["procedure"] for h in out["hits"]] == ["93000"]
    assert out["hits"][0]["gap_pp"] > 25 and out["hits"][0]["low"] < 0.5 < out["hits"][0]["high"]
    assert pipe.procedure_denial_screen(min_claims=500)["tested"] == 0
    md = report.render_markdown([], [], [], 0, proc_screen=out)
    assert "| 93000 | 50 | 50.0% |" in md
    none = {"overall": 0.1, "tested": 5, "min_claims": 30, "hits": []}
    assert "No procedure's interval excludes" in report.render_markdown([], [], [], 0, proc_screen=none)


def test_plan_denied_dollars_shares_and_render(tmp_path):
    from healthdata import report
    pipe = Pipeline(tmp_path / "c.csv")
    pipe.ingest([
        make_valid("CLM-1", plan_type="PPO", billed_amount=100, allowed_amount=0, paid_amount=0,
                   status="denied", denial_reason="duplicate claim"),
        make_valid("CLM-2", plan_type="PPO", billed_amount=300),
        make_valid("CLM-3", plan_type="HMO", billed_amount=50, allowed_amount=40, paid_amount=30),
    ])
    out = {r["plan"]: r for r in pipe.plan_denied_dollars()}
    assert out["PPO"] == {"plan": "PPO", "claims": 2, "denial_rate": 0.5, "denied_billed": 100.0, "denied_dollar_share": 0.25}
    assert out["HMO"]["denied_billed"] == 0.0 and out["HMO"]["denied_dollar_share"] == 0.0
    assert [r["plan"] for r in pipe.plan_denied_dollars()] == ["PPO", "HMO"]
    md = report.render_markdown([], [], [], 0, plan_denied_dollars=list(out.values()))
    assert "| PPO | 2 | 50.0% | 100.00 | 25.0% |" in md and "synthetic label" in md
    assert Pipeline(tmp_path / "none.csv").plan_denied_dollars() == []


def test_denial_categories_group_reasons_and_render(tmp_path):
    from healthdata import report
    pipe = Pipeline(tmp_path / "c.csv")
    def den(i, reason, billed):
        return make_valid(f"CLM-D{i}", member_id=f"MBR-{i:04d}", billed_amount=billed, allowed_amount=0, paid_amount=0,
                          status="denied", denial_reason=reason)
    pipe.ingest([den(1, "missing prior authorization", 100), den(2, "timely filing exceeded", 50),
                 den(3, "not medically necessary", 400), make_valid("CLM-OK", member_id="MBR-0009")])
    out = {r["category"]: r for r in pipe.denial_categories()}
    assert out["administrative process"] == {"category": "administrative process", "claims": 2, "billed": 150.0, "share": 0.6667}
    assert out["clinical review"]["claims"] == 1 and "billing error" not in out    # paid claim ignored
    assert pipe.denial_categories()[0]["category"] == "administrative process"
    md = report.render_markdown([], [], [], 0, denial_cats=list(out.values()))
    assert "| administrative process | 2 | 66.7% | 150.00 |" in md and "not an industry standard" in md
    assert Pipeline(tmp_path / "none.csv").denial_categories() == []


def test_status_payment_ratios_math_and_render(tmp_path):
    from healthdata import report
    pipe = Pipeline(tmp_path / "c.csv")
    pipe.ingest([
        make_valid("CLM-1", member_id="MBR-0001", billed_amount=100, allowed_amount=80, paid_amount=40),
        make_valid("CLM-2", member_id="MBR-0002", billed_amount=200, allowed_amount=100, paid_amount=100),
        make_valid("CLM-3", member_id="MBR-0003", billed_amount=50, allowed_amount=0, paid_amount=0,
                   status="denied", denial_reason="timely filing exceeded"),
    ])
    out = {r["status"]: r for r in pipe.status_payment_ratios()}
    assert out["paid"] == {"status": "paid", "claims": 2, "priced": 2, "paid_to_allowed": 0.75, "allowed_to_billed": 0.65}
    assert out["denied"] == {"status": "denied", "claims": 1, "priced": 0, "paid_to_allowed": 0.0, "allowed_to_billed": 0.0}
    assert [r["status"] for r in pipe.status_payment_ratios()] == ["paid", "denied"]
    md = report.render_markdown([], [], [], 0, status_ratios=list(out.values()))
    assert "| paid | 2 | 2 | 75.0% | 65.0% |" in md and "status label" in md
    assert Pipeline(tmp_path / "none.csv").status_payment_ratios() == []


def test_chi2_sf_matches_known_values():
    from healthdata.pipeline import Pipeline as P
    assert abs(P.chi2_sf(3.841, 1) - 0.05) < 0.001
    assert abs(P.chi2_sf(5.991, 2) - 0.05) < 0.001
    assert abs(P.chi2_sf(18.307, 10) - 0.05) < 0.001
    assert abs(P.chi2_sf(1.0, 4) - 0.9098) < 0.001           # series branch
    assert abs(P.chi2_sf(30.0, 3) - 1.38e-6) < 1e-6           # continued-fraction branch
    assert P.chi2_sf(0, 3) == 1.0 and P.chi2_sf(5, 0) == 1.0


def test_plan_denial_independence_flags_dependence_and_handles_degenerate(tmp_path):
    from healthdata import report
    pipe = Pipeline(tmp_path / "c.csv")
    claims = (_cell("PPO", "2026-09", 100, 5) + _cell("HMO", "2026-09", 100, 5))   # same denial rate
    pipe.ingest(claims)
    same = pipe.plan_denial_independence()
    assert same["df"] == 1 and same["chi2"] == 0.0 and same["p_value"] == 1.0
    pipe2 = Pipeline(tmp_path / "d.csv")
    pipe2.ingest(_cell("PPO", "2026-09", 100, 40) + _cell("HMO", "2026-09", 100, 5, start=1000))
    diff = pipe2.plan_denial_independence()
    assert diff["p_value"] < 0.001
    assert Pipeline(tmp_path / "none.csv").plan_denial_independence() == {"plans": 0}
    md = report.render_markdown([], [], [], 0, independence=same)
    assert "chi2 = 0.0, df = 1, p = 1.0" in md and "not evidence of fairness" in md


def test_member_claim_dispersion_math_and_render(tmp_path):
    from healthdata import report
    pipe = Pipeline(tmp_path / "c.csv")
    pipe.ingest([make_valid(f"CLM-{m}-{i}", member_id=f"MBR-{m:04d}") for m, n in ((1, 1), (2, 3)) for i in range(n)])
    d = pipe.member_claim_dispersion()
    assert d == {"members": 2, "mean_claims": 2.0, "variance": 2.0, "ratio": 1.0}
    assert Pipeline(tmp_path / "none.csv").member_claim_dispersion() == {"members": 0}
    md = report.render_markdown([], [], [], 0, dispersion=d)
    assert "variance-to-mean ratio 1.0" in md and "indicative only" in md


def test_billed_outliers_ratio_min_claims_and_render(tmp_path):
    from healthdata import report
    pipe = Pipeline(tmp_path / "c.csv")
    claims = [make_valid(f"CLM-P-{i:03d}", member_id=f"MBR-{i % 50 + 1:04d}", billed_amount=100, allowed_amount=80, paid_amount=60)
              for i in range(30)]
    claims.append(make_valid("CLM-BIG", member_id="MBR-0099", billed_amount=450, allowed_amount=300, paid_amount=200))
    claims += [make_valid(f"CLM-S{i}", member_id="MBR-0098", procedure_code="99214", billed_amount=9000, allowed_amount=1, paid_amount=1)
               for i in range(3)]                                              # too few claims: skipped
    pipe.ingest(claims)
    out = pipe.billed_outliers(top=2)
    assert out[0] == {"claim_id": "CLM-BIG", "procedure": "99213", "billed": 450.0, "procedure_median": 100.0, "ratio": 4.5}
    assert all(o["procedure"] == "99213" for o in out)
    assert Pipeline(tmp_path / "none.csv").billed_outliers() == []
    md = report.render_markdown([], [], [], 0, billed_out=out)
    assert "| CLM-BIG | 99213 | 450.00 | 100.00 | 4.5x |" in md and "no true outliers" in md


def test_cost_sharing_by_age_band_math_gap_and_flags(tmp_path):
    pipe = Pipeline(tmp_path / "c.csv")
    pipe.ingest([
        make_valid("CLM-1", member_id="MBR-1", age_band="0-17", allowed_amount=100, paid_amount=90),
        make_valid("CLM-2", member_id="MBR-2", age_band="60-74", allowed_amount=100, paid_amount=70),
        make_valid("CLM-3", member_id="MBR-2", age_band="60-74", allowed_amount=100, paid_amount=70),
        make_valid("CLM-4", member_id="MBR-3", age_band="0-17", billed_amount=500, allowed_amount=0,
                   paid_amount=0, status="denied", denial_reason="duplicate claim"),
    ])
    out = {r["age_band"]: r for r in pipe.cost_sharing_by_age_band(min_claims=2)}
    assert out["60-74"]["member_cost_share"] == 0.3 and out["0-17"]["member_cost_share"] == 0.1
    # overall = (300-230)/300 = 0.2333; gaps are relative to it, in percentage points
    assert out["60-74"]["gap_pp"] == 6.67 and out["0-17"]["gap_pp"] == -13.33
    assert out["0-17"]["low_volume"] is True and out["60-74"]["low_volume"] is False  # denied claim not counted
    assert [r["age_band"] for r in pipe.cost_sharing_by_age_band()] == ["60-74", "0-17"]


def test_cost_sharing_by_age_band_empty_store(tmp_path):
    assert Pipeline(tmp_path / "c.csv").cost_sharing_by_age_band() == []


def test_validate_rejects_non_finite_amounts_in_every_money_field():
    """Regression: nan and inf passed the `< 0` test, entered the store and poisoned every sum."""
    for bad in ("nan", "inf", "-inf", float("nan"), float("inf"), "1e999"):
        assert "billed_amount not finite" in validate(make_valid(billed_amount=bad)), bad
        assert "allowed_amount not finite" in validate(make_valid(allowed_amount=bad)), bad
        assert "paid_amount not finite" in validate(make_valid(paid_amount=bad)), bad
    assert "paid_amount not numeric" in validate(make_valid(paid_amount="abc"))
    assert "negative paid_amount" in validate(make_valid(paid_amount=-1))
    assert validate(make_valid(allowed_amount="", paid_amount="", status="denied",
                               denial_reason="timely filing exceeded")) == []  # blank amounts still mean zero


def test_amount_gate_flags_non_finite_amounts_instead_of_passing_them():
    from healthdata import quality
    for field in ("billed_amount", "allowed_amount", "paid_amount"):
        for bad in ("nan", "inf", "-inf"):
            issues = quality.check_amount_consistency([make_valid("CLM-X", **{field: bad})])
            assert issues and "non-finite" in issues[0], (field, bad, issues)
    assert quality.check_amount_consistency([make_valid("CLM-OK")]) == []


def test_ingest_drops_nan_claim_and_sums_stay_finite(tmp_path):
    import math
    pipe = Pipeline(tmp_path / "n.csv")
    pipe.ingest([make_valid("CLM-1"), make_valid("CLM-2", paid_amount="nan")])
    rows = pipe.load_store()
    assert list(rows) == ["CLM-1"] and math.isfinite(sum(float(r["paid_amount"]) for r in rows.values()))


def test_ingest_counts_duplicates_and_rejects_padded_or_case_variant_ids(tmp_path):
    """Regression: a repeated id was skipped without any trace although ingest promises nothing is
    silently dropped, and ' X ' or 'x' were accepted as new claims next to 'X'."""
    from healthdata.pipeline import Pipeline
    base = {"member_id": "MBR-0001", "plan_type": "PPO", "age_band": "30-44", "service_date": "2026-11-01",
            "procedure_code": "99213", "diagnosis_code": "I10", "billed_amount": 100.0, "allowed_amount": 80.0,
            "paid_amount": 60.0, "status": "paid", "denial_reason": ""}
    pipe = Pipeline(tmp_path / "c.csv")
    out = pipe.ingest([dict(base, claim_id="CLM-A"), dict(base, claim_id="CLM-A", billed_amount=999.0)])
    assert (out["added"], out["duplicates"], out["rejected"]) == (1, 1, [])
    assert pipe.load_store()["CLM-A"]["billed_amount"] in ("100.0", "100")       # first row wins
    out = pipe.ingest([dict(base, claim_id="CLM-A"), dict(base, claim_id="clm-a"), dict(base, claim_id=" CLM-B "),
                       dict(base, claim_id="CLM-C"), dict(base, claim_id="clm-c")])
    assert (out["added"], out["duplicates"]) == (1, 1)
    reasons = {r["claim_id"]: r["problems"][0] for r in out["rejected"]}
    assert "differs only in case" in reasons["clm-a"] and "surrounding spaces" in reasons[" CLM-B "]
    assert "differs only in case" in reasons["clm-c"]
    assert sorted(pipe.load_store()) == ["CLM-A", "CLM-C"]


def test_ingest_rejects_at_the_door_what_the_quality_gates_would_flag(tmp_path):
    """Regression: paid > allowed, allowed > billed, an impossible service date and a denial reason on
    a paid claim were stored and only failed the gates afterwards."""
    pipe = Pipeline(tmp_path / "c.csv")
    bad = {"CLM-1": dict(paid_amount=90), "CLM-2": dict(allowed_amount=150), "CLM-3": dict(service_date="2026-13-45"),
           "CLM-4": dict(denial_reason="duplicate claim")}
    out = pipe.ingest([make_valid(k, **v) for k, v in bad.items()] + [make_valid("CLM-5"), make_valid("CLM-6", paid_amount=80.00)])
    assert out["added"] == 2 and sorted(pipe.load_store()) == ["CLM-5", "CLM-6"]
    reasons = {r["claim_id"]: r["problems"][0] for r in out["rejected"]}
    assert "exceeds allowed_amount" in reasons["CLM-1"] and "exceeds billed_amount" in reasons["CLM-2"]
    assert "unparseable service_date" in reasons["CLM-3"] and "denial_reason on a paid claim" in reasons["CLM-4"]


def test_procedure_diagnosis_pairs_flags_an_outlier_pair_and_reports_the_chance_baseline(tmp_path):
    import pytest
    pipe = Pipeline(tmp_path / "c.csv")
    rows = []
    def add(prefix, proc, dx, n, denied):
        for i in range(n):
            den = i < denied
            rows.append(make_valid(f"CLM-{prefix}-{i}", procedure_code=proc, diagnosis_code=dx,
                                   **({"status": "denied", "denial_reason": "duplicate claim", "allowed_amount": 0,
                                       "paid_amount": 0} if den else {})))
    add("A", "99213", "I10", 100, 10)       # 10% denied
    add("B", "99214", "E11.9", 100, 10)     # 10%
    add("C", "27447", "M17.0", 40, 30)      # 75% denied: far above overall
    add("D", "80053", "R51", 5, 0)          # too thin: hidden
    pipe.ingest(rows)
    out = pipe.procedure_diagnosis_pairs(min_claims=15)
    assert out["pairs_in_store"] == 4 and out["pairs_tested"] == 3
    assert out["expected_flags_by_chance"] == 0.2 and out["flagged"] == 3     # overall rate is 50/240, so the 10% pairs differ too
    assert out["flagged_pairs"][0]["procedure_code"] == "27447" and out["flagged_pairs"][0]["denial_rate"] == 0.75
    assert [r["claims"] for r in out["largest_pairs"]] == [100, 100, 40]
    assert all("R51" != r["diagnosis_code"] for r in out["largest_pairs"])
    for bad in ({"min_claims": 0}, {"top": 0}, {"z": float("nan")}, {"z": -1}):
        with pytest.raises(ValueError):
            pipe.procedure_diagnosis_pairs(**bad)
    assert Pipeline(tmp_path / "empty.csv").procedure_diagnosis_pairs()["pairs_tested"] == 0


def test_pairs_cli_command_prints_the_note(tmp_path, capsys):
    import json as _json
    from healthdata import cli
    pipe = Pipeline(tmp_path / "c.csv")
    pipe.ingest([make_valid(f"CLM-{i}") for i in range(20)])
    assert cli.main(["pairs"], store=tmp_path / "c.csv") == 0
    out = _json.loads(capsys.readouterr().out)
    assert out["pairs_tested"] == 1 and "expected_flags_by_chance" in out and "medical-necessity" in out["note"]


def test_member_diagnosis_breadth_groups_and_math(tmp_path):
    pipe = Pipeline(tmp_path / "claims.csv")
    pipe.ingest([
        make_valid("CLM-A1", member_id="MBR-1", diagnosis_code="I10", billed_amount=150.0,
                   allowed_amount=120.0, paid_amount=100.0),
        make_valid("CLM-A2", member_id="MBR-1", diagnosis_code="I10", status="denied",
                   denial_reason="missing prior auth", paid_amount=0.0),
        make_valid("CLM-B1", member_id="MBR-2", diagnosis_code="I10", billed_amount=300.0,
                   allowed_amount=250.0, paid_amount=200.0),
        make_valid("CLM-B2", member_id="MBR-2", diagnosis_code="E11", billed_amount=400.0,
                   allowed_amount=350.0, paid_amount=300.0),
        make_valid("CLM-C1", member_id="MBR-3", diagnosis_code="I10"),
        make_valid("CLM-C2", member_id="MBR-3", diagnosis_code="E11"),
        make_valid("CLM-C3", member_id="MBR-3", diagnosis_code="J06"),
    ])
    out = pipe.member_diagnosis_breadth()
    assert out["members"] == 3
    by = {g["breadth"]: g for g in out["groups"]}
    assert by["1 code"]["members"] == 1 and by["1 code"]["member_share"] == round(1 / 3, 4)
    assert by["1 code"]["claims"] == 2 and by["1 code"]["denial_rate"] == 0.5
    assert by["1 code"]["avg_paid_per_member"] == 100.0
    assert by["2 codes"]["members"] == 1 and by["2 codes"]["avg_paid_per_member"] == 500.0
    assert by["3+ codes"]["members"] == 1
    assert [g["breadth"] for g in out["groups"]] == ["1 code", "2 codes", "3+ codes"]


def test_member_diagnosis_breadth_empty_store(tmp_path):
    pipe = Pipeline(tmp_path / "claims.csv")
    out = pipe.member_diagnosis_breadth()
    assert out["members"] == 0
    assert [g["members"] for g in out["groups"]] == [0, 0, 0]
    assert all(g["member_share"] == 0.0 and g["denial_rate"] == 0.0 for g in out["groups"])


def test_member_service_spans_buckets_and_math(tmp_path):
    pipe = Pipeline(tmp_path / "claims.csv")
    pipe.ingest([
        make_valid("CLM-S1", member_id="MBR-1", service_date="2026-01-10"),
        make_valid("CLM-S2", member_id="MBR-1", service_date="2026-01-25"),   # span 15 -> 1-30
        make_valid("CLM-S3", member_id="MBR-2", service_date="2026-02-01"),
        make_valid("CLM-S4", member_id="MBR-2", service_date="2026-08-01"),   # span 181 -> 181+
        make_valid("CLM-S5", member_id="MBR-3", service_date="2026-03-15"),   # single day
        make_valid("CLM-S6", member_id="MBR-4", service_date="not-a-date"),   # skipped
    ])
    out = pipe.member_service_spans()
    assert out["members"] == 3            # the bad-date row is rejected at ingest, so MBR-4 never lands
    assert out["median_span_days"] == 15
    assert out["max_span_days"] == 181
    by = {b["span"]: b["members"] for b in out["buckets"]}
    assert by["single day"] == 1 and by["1-30 days"] == 1 and by["31-90 days"] == 0
    assert by["91-180 days"] == 0 and by["181+ days"] == 1
    assert sum(b["members"] for b in out["buckets"]) == 3


def test_member_service_spans_empty_store(tmp_path):
    pipe = Pipeline(tmp_path / "claims.csv")
    assert pipe.member_service_spans() == {"members": 0, "buckets": [], "skipped_rows": 0,
                                           "single_day": {"single_claim": 0, "multiple_same_day_claims": 0}}


def test_procedure_diagnosis_mix_shares_and_order(tmp_path):
    pipe = Pipeline(tmp_path / "claims.csv")
    batch = [make_valid(f"CLM-M{i:02d}", procedure_code="99213", diagnosis_code="I10") for i in range(6)]
    batch += [make_valid(f"CLM-N{i:02d}", procedure_code="99213", diagnosis_code="E11") for i in range(3)]
    batch += [make_valid(f"CLM-O{i:02d}", procedure_code="99213", diagnosis_code="J06") for i in range(1)]
    batch += [make_valid(f"CLM-P{i:02d}", procedure_code="93000", diagnosis_code="R51") for i in range(2)]
    pipe.ingest(batch)
    out = pipe.procedure_diagnosis_mix(top=5, min_claims=2)
    by = {r["procedure_code"]: r for r in out}
    assert list(by) == ["99213", "93000"]                      # volume order
    assert by["99213"]["claims"] == 10 and by["99213"]["distinct_diagnoses"] == 3
    assert by["99213"]["top_share"] == 0.6
    assert by["99213"]["top_diagnoses"][0] == {"diagnosis_code": "I10", "claims": 6, "share": 0.6}
    assert by["93000"]["top_diagnoses"] == [{"diagnosis_code": "R51", "claims": 2, "share": 1.0}]
    assert pipe.procedure_diagnosis_mix(top=5, min_claims=11) == []   # both under the floor


def test_procedure_diagnosis_mix_empty_store(tmp_path):
    pipe = Pipeline(tmp_path / "claims.csv")
    assert pipe.procedure_diagnosis_mix() == []


def test_repeat_procedures_distinct_dates_and_top(tmp_path):
    pipe = Pipeline(tmp_path / "claims.csv")
    pipe.ingest([
        make_valid("CLM-R1", member_id="MBR-1", procedure_code="99213", service_date="2026-01-05"),
        make_valid("CLM-R2", member_id="MBR-1", procedure_code="99213", service_date="2026-01-05"),  # same day: not a second visit
        make_valid("CLM-R3", member_id="MBR-1", procedure_code="99213", service_date="2026-02-05"),
        make_valid("CLM-R4", member_id="MBR-1", procedure_code="93000", service_date="2026-03-01"),  # one visit only
        make_valid("CLM-R5", member_id="MBR-2", procedure_code="99213", service_date="2026-01-10"),
        make_valid("CLM-R6", member_id="MBR-2", procedure_code="99213", service_date="2026-01-20"),
        make_valid("CLM-R7", member_id="MBR-2", procedure_code="99213", service_date="2026-01-30"),
        make_valid("CLM-R8", member_id="MBR-3", procedure_code="85025", service_date="not-a-date"),   # skipped
    ])
    out = pipe.repeat_procedures(min_visits=2, top=5)
    assert out["members"] == 2 and out["groups"] == 2
    assert out["claims"] == 3 + 3   # MBR-1/99213: 3 claims on 2 dates; MBR-2/99213: 3 claims on 3 dates
    assert out["top"][0]["member_id"] == "MBR-2" and out["top"][0]["visits"] == 3
    assert out["top"][1] == {"member_id": "MBR-1", "procedure_code": "99213", "visits": 2,
                             "claims": 3, "paid": 180.0, "first": "2026-01-05", "last": "2026-02-05"}
    assert pipe.repeat_procedures(min_visits=4)["groups"] == 0


def test_repeat_procedures_empty_store(tmp_path):
    pipe = Pipeline(tmp_path / "claims.csv")
    out = pipe.repeat_procedures()
    assert out["members"] == 0 and out["groups"] == 0 and out["top"] == []


def _denied(cid, member, proc, day, reason="missing prior auth"):
    return make_valid(cid, member_id=member, procedure_code=proc, service_date=day, status="denied",
                      denial_reason=reason, paid_amount=0.0)


def test_denial_followups_later_paid_same_member_and_procedure(tmp_path):
    pipe = Pipeline(tmp_path / "claims.csv")
    pipe.ingest([
        _denied("CLM-D1", "MBR-1", "99213", "2026-03-01"),
        make_valid("CLM-P1", member_id="MBR-1", procedure_code="99213", service_date="2026-03-20"),   # later paid: hit
        _denied("CLM-D2", "MBR-2", "99213", "2026-03-01"),
        make_valid("CLM-P2", member_id="MBR-2", procedure_code="99213", service_date="2026-03-01"),   # same day: not later
        _denied("CLM-D3", "MBR-3", "99213", "2026-03-01"),
        make_valid("CLM-P3", member_id="MBR-3", procedure_code="93000", service_date="2026-04-01"),   # other procedure
        _denied("CLM-D4", "MBR-4", "99213", "2026-03-01"),
        make_valid("CLM-P4", member_id="MBR-5", procedure_code="99213", service_date="2026-04-01"),   # other member
    ])
    out = pipe.denial_followups()
    assert out["denied_claims"] == 4 and out["with_later_paid"] == 1 and out["share"] == 0.25
    assert out["by_reason"] == []                  # one reason with 4 denials, under the 20 floor


def test_denial_followups_reason_rows_and_empty_store(tmp_path):
    pipe = Pipeline(tmp_path / "claims.csv")
    assert pipe.denial_followups() == {
        "denied_claims": 0, "with_later_paid": 0, "share": 0.0, "by_reason": [],
        "nearest_later_paid_lag_days": {"1-7": 0, "8-30": 0, "31-90": 0, "91+": 0},
        "skipped_paid_or_denied_rows": 0,
        "fixed_window_match_reuse": {"denials_with_multiple_candidate_paid_dates": 0,
                                     "distinct_paid_member_procedure_dates": 0,
                                     "paid_member_procedure_dates_matching_multiple_denials": 0,
                                     "denials_sharing_a_paid_member_procedure_date": 0},
        "fixed_window_by_reason": [],
        "fixed_window_by_service_month": [],
        "fixed_window_by_plan": [],
        "fixed_window_cumulative": [{"days": d, "eligible_denials": 0, "matches": 0, "share": None}
                                    for d in (7, 14, 30)],
        "fixed_window": {"days": 30, "latest_stored_service_date": None,
                         "eligible_denials": 0, "excluded_recent_denials": 0,
                         "with_later_paid_within_window": 0, "share": None},
    }
    batch = []
    for i in range(20):
        m = f"MBR-{i:02d}"
        batch.append(_denied(f"CLM-X{i:02d}", m, "99213", "2026-03-01", "timely filing exceeded"))
        if i < 5:
            batch.append(make_valid(f"CLM-Y{i:02d}", member_id=m, procedure_code="99213", service_date="2026-05-01"))
    pipe.ingest(batch)
    out = pipe.denial_followups()
    assert out["by_reason"] == [{"reason": "timely filing exceeded", "denied": 20, "with_later_paid": 5, "share": 0.25}]


def test_first_claim_denial_counts_duplicate_exclusion_and_empty(tmp_path):
    pipe = Pipeline(tmp_path / "claims.csv")
    assert pipe.first_claim_denial()["first_claims"] == 0
    pipe.ingest([
        make_valid("CLM-F1", member_id="MBR-1", service_date="2026-01-01"),
        _denied("CLM-F2", "MBR-1", "99213", "2026-01-05", "duplicate claim"),
        make_valid("CLM-F3", member_id="MBR-2", service_date="2026-01-01", procedure_code="93000"),
        _denied("CLM-F4", "MBR-2", "99213", "2026-01-09", "timely filing exceeded"),
        _denied("CLM-F5", "MBR-3", "99213", "2026-01-02"),                 # single claim: first only, denied
    ])
    out = pipe.first_claim_denial()
    assert out["first_claims"] == 3 and out["later_claims"] == 2
    assert out["all_denials"]["first_denied"] == 1 and out["all_denials"]["later_denied"] == 2
    assert out["excluding_duplicate_claim_denials"]["later_denied"] == 1     # the duplicate-claim denial is dropped
    assert out["all_denials"]["first_rate"] == round(1 / 3, 4) and out["all_denials"]["later_rate"] == 1.0
    assert out["all_denials"]["p_value"] is not None
    only = Pipeline(tmp_path / "one.csv")
    only.ingest([make_valid("CLM-G1", member_id="MBR-1")])
    assert only.first_claim_denial()["all_denials"]["p_value"] is None       # no later claims: no test


def test_zero_discount_claims_shares_denied_excluded_and_floor(tmp_path):
    pipe = Pipeline(tmp_path / "claims.csv")
    assert pipe.zero_discount_claims()["overall"]["claims"] == 0
    pipe.ingest([
        make_valid("CLM-Z1", plan_type="PPO", billed_amount=100.0, allowed_amount=100.0, paid_amount=100.0),   # no discount, no cost share
        make_valid("CLM-Z2", plan_type="PPO", billed_amount=100.0, allowed_amount=80.0, paid_amount=80.0),     # discount, no cost share
        make_valid("CLM-Z3", plan_type="PPO", billed_amount=100.0, allowed_amount=100.0, paid_amount=70.0),    # no discount, cost share
        make_valid("CLM-Z4", plan_type="PPO", billed_amount=100.0, allowed_amount=80.0, paid_amount=60.0),     # neither
        _denied("CLM-Z5", "MBR-9", "99213", "2026-03-01"),                                                      # denied: excluded
        make_valid("CLM-Z6", plan_type="HMO", billed_amount=100.0, allowed_amount=100.0, paid_amount=100.0),
    ])
    out = pipe.zero_discount_claims(min_claims=4)
    assert out["overall"]["claims"] == 5 and out["overall"]["no_discount"] == 3 and out["overall"]["no_cost_share"] == 3
    assert [p["plan"] for p in out["plans"]] == ["PPO"]                      # HMO has 1 claim, under the floor
    ppo = out["plans"][0]
    assert ppo["no_discount_share"] == 0.5 and ppo["no_cost_share_share"] == 0.5


def test_round_amount_claims_counts_whole_dollars_all_statuses_and_floor(tmp_path):
    pipe = Pipeline(tmp_path / "claims.csv")
    assert pipe.round_amount_claims()["overall"]["claims"] == 0
    pipe.ingest([
        make_valid("CLM-R1", plan_type="PPO", billed_amount=100.0, allowed_amount=80.0, paid_amount=60.0),
        make_valid("CLM-R2", plan_type="PPO", billed_amount=100.5, allowed_amount=80.0, paid_amount=60.0),
        make_valid("CLM-R3", plan_type="PPO", billed_amount=250.0, allowed_amount=80.0, paid_amount=60.0),
        make_valid("CLM-R4", plan_type="PPO", billed_amount=99.99, allowed_amount=80.0, paid_amount=60.0),
        make_valid("CLM-R5", plan_type="HMO", billed_amount=100.0, allowed_amount=80.0, paid_amount=60.0),
    ])
    out = pipe.round_amount_claims(min_claims=4)
    assert out["overall"]["claims"] == 5 and out["overall"]["whole_dollar"] == 3
    assert [p["plan"] for p in out["plans"]] == ["PPO"] and out["plans"][0]["share"] == 0.5


def test_member_attribute_conflicts_counts_plan_and_age_changes(tmp_path):
    pipe = Pipeline(tmp_path / "claims.csv")
    assert pipe.member_attribute_conflicts()["members"] == 0
    pipe.ingest([
        make_valid("CLM-M1", member_id="MBR-1", plan_type="PPO", age_band="30-44"),
        make_valid("CLM-M2", member_id="MBR-1", plan_type="HMO", age_band="30-44"),    # plan conflict
        make_valid("CLM-M3", member_id="MBR-2", plan_type="PPO", age_band="30-44"),
        make_valid("CLM-M4", member_id="MBR-2", plan_type="PPO", age_band="45-59"),    # age conflict
        make_valid("CLM-M5", member_id="MBR-3", plan_type="PPO", age_band="30-44"),
        make_valid("CLM-M6", member_id="MBR-3", plan_type="PPO", age_band="30-44"),
    ])
    out = pipe.member_attribute_conflicts()
    assert out == {"members": 3, "multi_plan": 1, "multi_plan_share": 0.3333, "multi_age_band": 1,
                   "multi_age_band_share": 0.3333, "either": 2, "either_share": 0.6667}


def test_denial_by_billed_quartile_cuts_ties_and_floor(tmp_path):
    pipe = Pipeline(tmp_path / "claims.csv")
    assert pipe.denial_by_billed_quartile()["claims"] == 0
    rows = [make_valid(f"CLM-B{i}", billed_amount=float(100 + i), allowed_amount=50.0, paid_amount=40.0)
            for i in range(8)]                                      # billed 100..107
    rows[7] = _denied("CLM-B7", "MBR-9", "99213", "2026-03-01")        # denied row keeps its own billed amount
    pipe.ingest(rows)
    out = pipe.denial_by_billed_quartile(min_claims=2)
    assert out["claims"] == 8 and len(out["cut_points"]) == 3
    assert [q["claims"] for q in out["quartiles"]] == [2, 2, 2, 2] and sum(q["denied"] for q in out["quartiles"]) == 1
    assert all(q["denial_rate"] is None for q in pipe.denial_by_billed_quartile(min_claims=3)["quartiles"])


def test_claim_sequence_gaps_per_batch_and_unmatched_ids(tmp_path):
    pipe = Pipeline(tmp_path / "claims.csv")
    assert pipe.claim_sequence_gaps()["batches"] == 0
    pipe.ingest([make_valid(i) for i in ("CLM-00001-000001", "CLM-00001-000002", "CLM-00001-000005",   # 3 missing in range of 5
                                          "CLM-00002-B01-000010", "CLM-00002-B01-000011", "CLM-ODD-1")])
    out = pipe.claim_sequence_gaps()
    assert out["batches"] == 2 and out["unmatched_ids"] == 1
    assert out["range_total"] == 7 and out["missing_total"] == 2 and out["missing_share"] == 0.2857
    assert out["worst"][0] == {"batch": "00001", "claims": 3, "range": 5, "missing": 2, "missing_share": 0.4}


def test_diagnosis_letter_summary_rates_floor_and_case(tmp_path):
    pipe = Pipeline(tmp_path / "claims.csv")
    empty = pipe.diagnosis_letter_summary()
    assert empty == {"letters": [], "skipped_letters": 0, "blank_codes": 0}
    pipe.ingest([make_valid("CLM-L1", diagnosis_code="I10", paid_amount=60.0),
                 make_valid("CLM-L2", diagnosis_code="I25", paid_amount=40.0),
                 _denied("CLM-L3", "MBR-1", "99213", "2026-03-01"),              # default diagnosis I10, denied
                 make_valid("CLM-L4", diagnosis_code="E11")])
    out = pipe.diagnosis_letter_summary(min_claims=2)
    assert out["letters"] == [{"letter": "I", "claims": 3, "denial_rate": 0.3333, "avg_paid_non_denied": 50.0}]
    assert out["skipped_letters"] == 1                                         # E has one claim, under the floor


def test_cost_share_spread_percentiles_skips_and_floor(tmp_path):
    pipe = Pipeline(tmp_path / "claims.csv")
    assert pipe.cost_share_spread() == {"plans": []}
    rows = [make_valid(f"CLM-C{i}", plan_type="PPO", billed_amount=100.0, allowed_amount=100.0, paid_amount=float(100 - 10 * i))
            for i in range(10)]                                     # cost share 0.0, 0.1, ... 0.9
    rows.append(_denied("CLM-CD", "MBR-1", "99213", "2026-03-01"))     # denied: excluded
    rows.append(make_valid("CLM-CH", plan_type="HMO"))                  # HMO under the floor
    pipe.ingest(rows)
    out = pipe.cost_share_spread(min_claims=5)["plans"]
    assert out == [{"plan": "PPO", "claims": 10, "p10": 0.0, "p50": 0.4, "p90": 0.8, "mean": 0.45}]


def test_code_concentration_shares_herfindahl_and_blank(tmp_path):
    pipe = Pipeline(tmp_path / "claims.csv")
    assert pipe.code_concentration() == {"claims": 0, "codes": 0, "blank_codes": 0, "herfindahl": 0.0, "top": []}
    pipe.ingest([make_valid("CLM-H1", procedure_code="99213", billed_amount=100.0),
                 make_valid("CLM-H2", procedure_code="99213", billed_amount=100.0),
                 make_valid("CLM-H3", procedure_code="99213", billed_amount=100.0),
                 make_valid("CLM-H4", procedure_code="93000", billed_amount=300.0)])
    out = pipe.code_concentration()
    assert out["claims"] == 4 and out["codes"] == 2 and out["herfindahl"] == 0.625      # 0.75^2 + 0.25^2
    assert out["top"][0] == {"code": "99213", "claims": 3, "claim_share": 0.75, "billed_share": 0.5}
    assert pipe.code_concentration(top=1)["top"][1:] == []


def test_reconcile_catches_incorrect_monthly_denied_count(tmp_path, monkeypatch):
    pipe = Pipeline(tmp_path / "claims.csv")
    pipe.ingest([make_valid("CLM-D", paid_amount=0, status="denied",
                            denial_reason="timely filing exceeded")])
    monthly = pipe.monthly_financials()
    monthly[0]["denied"] = 0
    monkeypatch.setattr(pipe, "monthly_financials", lambda: monthly)
    checks = {r["check"]: r for r in pipe.reconcile()}
    assert not checks["denied claims: monthly view"]["ok"]
    assert checks["denied claims: reasons"]["ok"]


def test_monthly_trend_skips_missing_months_and_compares_across_year_boundary(tmp_path):
    pipe = Pipeline(tmp_path / "claims.csv")
    claims = [make_valid("CLM-OCT", service_date="2026-10-01"),
              make_valid("CLM-DEC", service_date="2026-12-01"),
              make_valid("CLM-JAN1", service_date="2027-01-01"),
              make_valid("CLM-JAN2", service_date="2027-01-02",
                         status="denied", paid_amount=0, denial_reason="timely filing exceeded")]
    assert pipe.ingest(claims)["added"] == 4
    oct_, dec, jan = pipe.monthly_trend()
    assert oct_["claims_change"] is None
    assert dec == {"month": "2026-12", "claims_change": None,
                   "paid_change": None, "denial_rate_pp": None}
    assert jan["claims_change"] == 1.0 and jan["denial_rate_pp"] == 50.0


def test_partial_csv_write_leaves_original_store_and_removes_temp_file(tmp_path, monkeypatch):
    import csv
    import pytest
    store = tmp_path / "claims.csv"
    pipe = Pipeline(store)
    pipe.ingest([make_valid("CLM-A")])
    before = store.read_bytes()

    def fail_after_one_row(writer, rows):
        writer.writerow(next(iter(rows)))
        raise OSError("simulated incomplete write")

    with monkeypatch.context() as patch:
        patch.setattr(csv.DictWriter, "writerows", fail_after_one_row)
        with pytest.raises(OSError, match="incomplete write"):
            pipe.ingest([make_valid("CLM-B")])
        assert pipe.ingest([make_valid("CLM-A")])["duplicates"] == 1
    assert store.read_bytes() == before and set(tmp_path.iterdir()) == {store}
    assert pipe.ingest([make_valid("CLM-B")])["total"] == 2
    assert set(pipe.load_store()) == {"CLM-A", "CLM-B"}


def test_ingest_rejects_payment_and_denial_reason_mismatches(tmp_path):
    pipe = Pipeline(tmp_path / "claims.csv")
    stats = pipe.ingest([
        make_valid("CLM-DPAY", status="denied", paid_amount=10, denial_reason="timely filing exceeded"),
        make_valid("CLM-NOPAY", status="adjusted", paid_amount=0),
        make_valid("CLM-BLANK", status="denied", paid_amount=0, denial_reason=" "),
        make_valid("CLM-OK", status="denied", paid_amount=0, denial_reason="timely filing exceeded"),
    ])
    assert {r["claim_id"]: r["problems"] for r in stats["rejected"]} == {
        "CLM-DPAY": ["denied claim has a payment"],
        "CLM-NOPAY": ["adjusted claim has no payment"],
        "CLM-BLANK": ["denied without denial_reason"],
    }
    assert set(pipe.load_store()) == {"CLM-OK"}



def test_ingest_refuses_case_collisions_already_in_store_and_rejects_nontext_ids(tmp_path):
    import csv
    import pytest
    from healthdata.pipeline import DuplicateStoredClaim, FIELDNAMES

    path = tmp_path / "claims.csv"
    pipe = Pipeline(path)
    assert pipe.ingest([make_valid(123)])["rejected"][0]["problems"] == ["claim_id must be text"]
    pipe.ingest([make_valid("CLM-A")])
    duplicate = next(iter(pipe.load_store().values())).copy()
    duplicate["claim_id"] = " clm-a "
    with path.open("a", newline="", encoding="utf-8") as fh:
        csv.DictWriter(fh, fieldnames=FIELDNAMES).writerow(duplicate)
    before = path.read_bytes()
    with pytest.raises(DuplicateStoredClaim):
        pipe.ingest([make_valid("CLM-B")])
    assert path.read_bytes() == before


def test_reconcile_flags_monthly_billed_and_allowed_mismatches(tmp_path, monkeypatch):
    pipe = Pipeline(tmp_path / "claims.csv")
    assert pipe.ingest([
        make_valid("CLM-A", service_date="2026-10-02", billed_amount=110.23, allowed_amount=82.14),
        make_valid("CLM-B", service_date="2026-11-02", billed_amount=120.12, allowed_amount=95.08),
    ])["added"] == 2
    monthly = pipe.monthly_financials()
    monthly[0]["billed"] += 0.01
    monthly[1]["allowed"] -= 0.01
    monkeypatch.setattr(pipe, "monthly_financials", lambda: monthly)
    result = {row["check"]: row for row in pipe.reconcile()}
    assert result["billed $: monthly view"] == {"check": "billed $: monthly view", "view": 230.36, "store": 230.35, "ok": False}
    assert result["allowed $: monthly view"] == {"check": "allowed $: monthly view", "view": 177.21, "store": 177.22, "ok": False}
    assert result["paid $: monthly view"]["ok"] and result["claims: monthly view"]["ok"]


def test_age_band_reconciliation_uses_total_not_rounded_average(tmp_path, monkeypatch):
    pipe = Pipeline(tmp_path / 'claims.csv')
    assert pipe.ingest([make_valid(f'CLM-{i}', paid_amount=paid)
                        for i, paid in enumerate((60.00, 60.00, 60.01))])["added"] == 3
    band, = pipe.age_band_costs()
    assert band["avg_paid"] == 60.00 and band["total_paid"] == 180.01
    get_check = lambda: next(r for r in pipe.reconcile() if r["check"] == "paid $: age bands")
    assert get_check()["ok"]
    monkeypatch.setattr(pipe, "age_band_costs", lambda: [dict(band, total_paid=180.00)])
    assert not get_check()["ok"]


def test_reconcile_flags_status_misclassification_even_when_total_matches(tmp_path, monkeypatch):
    pipe = Pipeline(tmp_path / "claims.csv")
    assert pipe.ingest([make_valid("CLM-P"), make_valid("CLM-A", status="adjusted")])["added"] == 2
    status_view = pipe.status_breakdown()
    status_view[0]["claims"] += 1
    status_view[1]["claims"] -= 1
    assert sum(row["claims"] for row in status_view) == 2
    monkeypatch.setattr(pipe, "status_breakdown", lambda: status_view)
    checks = {row["check"]: row for row in pipe.reconcile()}
    assert not checks["claims by status: paid"]["ok"]
    assert not checks["claims by status: adjusted"]["ok"]
    assert checks["claims by status: denied"]["ok"]
    assert checks["claims: monthly view"]["ok"]


def test_reconcile_checks_waterfall_components_against_raw_store(tmp_path, monkeypatch):
    pipe = Pipeline(tmp_path / "claims.csv")
    assert pipe.ingest([make_valid()])["added"] == 1
    waterfall = pipe.dollar_waterfall()
    # A swapped cent preserves the billed split but changes how much was paid.
    monkeypatch.setattr(pipe, "dollar_waterfall", lambda: dict(waterfall, member_share=20.01, plan_paid=59.99))
    checks = {r["check"]: r for r in pipe.reconcile()}
    assert checks["billed $: waterfall components"]["ok"]
    assert not checks["paid $: waterfall"]["ok"]
    # Do not trust the waterfall's own cached reconciliation flag.
    monkeypatch.setattr(pipe, "dollar_waterfall", lambda: dict(waterfall, network_discount=19.99))
    checks = {r["check"]: r for r in pipe.reconcile()}
    assert not checks["billed $: waterfall components"]["ok"]
    assert checks["paid $: waterfall"]["ok"]


def test_reconcile_flags_payment_shift_between_statuses(tmp_path, monkeypatch):
    pipe = Pipeline(tmp_path / "claims.csv")
    assert pipe.ingest([make_valid("CLM-P"), make_valid("CLM-A", status="adjusted")])["added"] == 2
    rows = pipe.status_breakdown()
    rows[0]["paid"] += 0.01
    rows[1]["paid"] -= 0.01
    monkeypatch.setattr(pipe, "status_breakdown", lambda: rows)
    checks = {row["check"]: row for row in pipe.reconcile()}
    assert not checks["paid $ by status: paid"]["ok"]
    assert not checks["paid $ by status: adjusted"]["ok"]
    assert checks["paid $ by status: denied"]["ok"]
    assert checks["claims by status: paid"]["ok"] and checks["paid $: monthly view"]["ok"]


def test_ingest_rejects_fractional_cents_and_single_cent_amount_reversals(tmp_path):
    pipe = Pipeline(tmp_path / 'claims.csv')
    result = pipe.ingest([
        make_valid('CLM-OK', billed_amount='1.00E2', allowed_amount='80.000', paid_amount='6E1'),
        make_valid('CLM-FRACTION', paid_amount='59.999999999999999999'),
        make_valid('CLM-OVERPAID', paid_amount='80.01'),
        make_valid('CLM-OVERALLOWED', allowed_amount='100.01'),
    ])
    assert result['added'] == 1
    assert set(pipe.load_store()) == {'CLM-OK'}
    reasons = {r['claim_id']: ' '.join(r['problems']) for r in result['rejected']}
    assert 'paid_amount has a fractional cent' in reasons['CLM-FRACTION']
    assert 'exceeds allowed_amount' in reasons['CLM-OVERPAID']
    assert 'exceeds billed_amount' in reasons['CLM-OVERALLOWED']


def test_waterfall_reconciles_decimal_cents_without_negative_zero(tmp_path):
    import math

    pipe = Pipeline(tmp_path / "claims.csv")
    claims = [make_valid("CLM-P", billed_amount="0.31", allowed_amount="0.22", paid_amount="0.14"),
              make_valid("CLM-D", billed_amount="0.10", allowed_amount="0.07", paid_amount="0.00",
                         status="denied", denial_reason="Missing prior authorization")]
    assert pipe.ingest(claims)["added"] == 2
    out = pipe.dollar_waterfall()
    assert [out[k] for k in ("billed", "denied_billed", "network_discount", "member_share", "plan_paid")] == [
        .41, .10, .09, .08, .14]
    assert out["unreconciled"] == 0.0 and math.copysign(1, out["unreconciled"]) == 1


def test_month_distribution_keeps_invalid_dates_out_of_valid_months(tmp_path, monkeypatch):
    from healthdata import report

    pipe = Pipeline(tmp_path / "claims.csv")
    rows = ["2026-11-15", "2026-11-31", "20261130", ""]
    monkeypatch.setattr(pipe, "load_store", lambda: {i: {"service_date": date} for i, date in enumerate(rows)})
    distribution = pipe.month_distribution()
    assert distribution == [
        {"month": "2026-11", "claims": 1, "share": .25, "largest": True,
         "dates_with_claims": 1, "calendar_days": 30},
        {"month": "Invalid service date", "claims": 3, "share": .75, "largest": False,
         "dates_with_claims": 0, "calendar_days": None},
    ]
    md = report.render_markdown([], [], [], len(rows), month_dist=distribution)
    assert "| Invalid service date | 3 | 75.0% | n/a |" in md


def test_monthly_financials_reconcile_invalid_dates_outside_calendar_months(tmp_path, monkeypatch):
    pipe = Pipeline(tmp_path / 'claims.csv')
    assert pipe.ingest([
        make_valid('CLM-VALID', service_date='2026-11-15', billed_amount=100, paid_amount=60),
        make_valid('CLM-INVALID', service_date='2026-11-30', billed_amount=100, paid_amount=0,
                   status='denied', denial_reason='duplicate claim'),
    ])['added'] == 2
    rows = pipe.load_store()
    rows['CLM-INVALID']['service_date'] = '2026-11-31'
    monkeypatch.setattr(pipe, 'load_store', lambda: rows)
    valid, invalid = pipe.monthly_financials()
    assert (valid['month'], valid['claims'], valid['billed'], valid['denied']) == ('2026-11', 1, 100, 0)
    assert (invalid['month'], invalid['claims'], invalid['billed'], invalid['denied']) == ('Invalid service date', 1, 100, 1)
    assert [r['month'] for r in pipe.monthly_trend()] == ['2026-11']
    checks = [r for r in pipe.reconcile() if r['check'].endswith('monthly view')]
    assert len(checks) == 5 and all(r['ok'] for r in checks)


def test_summary_and_monthly_views_require_valid_calendar_dates(tmp_path, monkeypatch):
    pipe = Pipeline(tmp_path / 'claims.csv')
    assert pipe.ingest([
        make_valid('CLM-1', service_date='2026-11-15', billed_amount=100, paid_amount=60),
        make_valid('CLM-2', service_date='2026-11-30', billed_amount=100, paid_amount=0,
                   status='denied', denial_reason='duplicate claim'),
        make_valid('CLM-3', service_date='2026-12-10', billed_amount=100, paid_amount=60),
    ])['added'] == 3
    rows = pipe.load_store()
    rows['CLM-2']['service_date'] = '2026-11-31'
    rows['CLM-3']['service_date'] = '20261210'
    monkeypatch.setattr(pipe, 'load_store', lambda: rows)
    summary = pipe.store_summary()
    assert (summary['months'], summary['first_month'], summary['last_month']) == (1, '2026-11', '2026-11')
    assert (summary['claims'], summary['claims_with_invalid_service_date'], summary['paid']) == (3, 2, 120.0)
    assert pipe.denial_reasons_by_month(min_denials=1) == []
    month, = pipe.paid_per_active_member_by_month(min_members=1)
    assert (month['month'], month['claims'], month['paid']) == ('2026-11', 1, 60.0)
    rows['CLM-1']['service_date'] = ''
    summary = pipe.store_summary()
    assert (summary['months'], summary['first_month'], summary['last_month']) == (0, None, None)
    assert summary['claims_with_invalid_service_date'] == 3


def test_denial_screen_excludes_invalid_dates_from_both_cells_and_benchmark(tmp_path, monkeypatch):
    pipe = Pipeline(tmp_path / 'claims.csv')
    fixtures = [('PPO', '2026-11-25', 50, 5), ('PPO', '2026-11-31', 20, 20),
                ('HMO', '2026-11-25', 50, 25), ('EPO', '2026-12-01', 5, 5)]
    rows = [{'plan_type': plan, 'service_date': date, 'status': 'denied' if i < denials else 'paid'}
            for plan, date, n, denials in fixtures for i in range(n)]
    monkeypatch.setattr(pipe, 'load_store', lambda: dict(enumerate(rows)))
    results = pipe.denial_rate_outliers(z=0)
    assert {r['plan']: (r['claims'], r['denial_rate']) for r in results} == {'PPO': (50, .1), 'HMO': (50, .5)}
    assert all(r['overall_rate'] == round(35 / 105, 4) for r in results)


def test_member_span_splits_single_day_claim_counts_and_rejects_invalid_rows(tmp_path, monkeypatch):
    pipe = Pipeline(tmp_path / 'spans.csv')
    entries = [('A', '2026-10-01'), ('B', '2026-11-02'), ('B', '2026-11-02'), ('B', '20261103'),
               ('C', '2026-11-05'), ('C', '2026-11-06'), (' ', '2026-11-06'), ('D', '2026-11-31')]
    monkeypatch.setattr(pipe, 'load_store', lambda: dict(enumerate(
        {'member_id': m, 'service_date': d} for m, d in entries)))
    out = pipe.member_service_spans()
    assert out['members'] == 3 and out['skipped_rows'] == 3
    assert out['single_day'] == {'single_claim': 1, 'multiple_same_day_claims': 1}
    assert next(r['members'] for r in out['buckets'] if r['span'] == 'single day') == sum(out['single_day'].values())
    assert out['max_span_days'] == 1


def test_first_claim_diagnostic_discloses_same_date_ties_without_imputing_order(tmp_path, monkeypatch):
    pipe = Pipeline(tmp_path / 'first.csv')
    entries = [('C', '2026-11-01', 'paid'), ('A', '2026-11-01', 'denied'), ('B', '2026-11-01', 'paid'),
               ('D', '2026-11-02', 'paid'), ('E', '20261103', 'denied')]
    rows = {i: {'claim_id': i, 'service_date': day, 'member_id': 'M1', 'status': status,
                'denial_reason': 'duplicate claim' if status == 'denied' else ''} for i, day, status in entries}
    monkeypatch.setattr(pipe, 'load_store', lambda: rows)
    result = pipe.first_claim_denial()
    assert (result['first_claims'], result['later_claims'], result['skipped_rows']) == (1, 3, 1)
    assert (result['members_with_first_date_ties'], result['later_claims_on_first_date']) == (1, 2)
    assert result['all_denials']['first_denied'] == 1
    assert result['excluding_duplicate_claim_denials']['first_denied'] == 0
    assert Pipeline(tmp_path / 'empty.csv').first_claim_denial()['all_denials']['first_rate'] is None


def test_first_claim_date_comparison_is_independent_of_id_tie_break(tmp_path):
    pipe = Pipeline(tmp_path / 'claims.csv')
    pipe.ingest([
        make_valid('CLM-A', member_id='MBR-1', service_date='2026-01-01'),
        _denied('CLM-B', 'MBR-1', '99213', '2026-01-01', 'duplicate claim'),
        _denied('CLM-C', 'MBR-1', '99213', '2026-01-05', 'timely filing exceeded'),
        make_valid('CLM-D', member_id='MBR-2', service_date='2026-01-03'),
    ])
    result = pipe.first_claim_denial()
    assert result['by_service_date']['earliest_date'] == {
        'claims': 3, 'denied': 1, 'denial_rate': 0.3333,
        'denied_excluding_duplicate_claim_denials': 0,
        'denial_rate_excluding_duplicate_claim_denials': 0.0,
    }
    assert result['by_service_date']['strictly_later_dates'] == {
        'claims': 1, 'denied': 1, 'denial_rate': 1.0,
        'denied_excluding_duplicate_claim_denials': 1,
        'denial_rate_excluding_duplicate_claim_denials': 1.0,
    }
    assert result['all_denials']['first_denied'] == 0
    empty = Pipeline(tmp_path / 'empty.csv').first_claim_denial()['by_service_date']
    assert empty['earliest_date']['denial_rate'] is None
    assert empty['strictly_later_dates']['denial_rate'] is None


def test_denial_followup_buckets_use_nearest_strictly_later_date(tmp_path, monkeypatch):
    from datetime import date, timedelta

    pipe = Pipeline(tmp_path / 'claims.csv')
    rows = []
    start = date(2026, 3, 1)
    for lag in (1, 7, 8, 30, 31, 90, 91):
        for offset, status in ((200, 'paid'), (lag, 'paid'), (0, 'paid'), (0, 'denied'), (-1, 'paid')):
            rows.append({'service_date': (start + timedelta(days=offset)).isoformat(), 'status': status,
                         'member_id': f'MBR-{lag}', 'procedure_code': '99213', 'denial_reason': 'other'})
    rows += [dict(rows[-1], service_date='20260302'), dict(rows[-1], procedure_code=' ')]
    monkeypatch.setattr(pipe, 'load_store', lambda: dict(enumerate(rows)))
    out = pipe.denial_followups()
    assert out['nearest_later_paid_lag_days'] == {'1-7': 2, '8-30': 2, '31-90': 2, '91+': 1}
    assert out['denied_claims'] == out['with_later_paid'] == 7
    assert out['skipped_paid_or_denied_rows'] == 2


def test_denial_followup_fixed_window_uses_calendar_cutoff_and_inclusive_last_day(tmp_path, monkeypatch):
    pipe = Pipeline(tmp_path / 'claims.csv')
    entries = [('A', '2026-04-01', 'denied'), ('A', '2026-05-01', 'paid'),
               ('B', '2026-04-02', 'denied'), ('B', '2026-04-03', 'paid'),
               ('C', '2026-03-30', 'denied'), ('C', '2026-04-30', 'paid'),
               ('D', '2026-04-01', 'denied'), ('E', '2026-05-01', 'adjusted'),
               ('E', '20260601', 'adjusted')]
    rows = {i: {'member_id': member, 'procedure_code': '99213', 'service_date': day,
                'status': status, 'denial_reason': 'other'} for i, (member, day, status) in enumerate(entries)}
    monkeypatch.setattr(pipe, 'load_store', lambda: rows)
    out = pipe.denial_followups()
    assert out['with_later_paid'] == 3
    assert out['fixed_window'] == {'days': 30, 'latest_stored_service_date': '2026-05-01',
                                   'eligible_denials': 3, 'excluded_recent_denials': 1,
                                   'with_later_paid_within_window': 1, 'share': 0.3333}
    assert out['skipped_paid_or_denied_rows'] == 0


def test_denial_followup_fixed_window_breakdown_reconciles_including_recent_only_reasons(tmp_path):
    pipe = Pipeline(tmp_path / 'claims.csv')
    pipe.ingest([
        _denied('CLM-D1', 'MBR-1', '99213', '2026-03-01', 'timely filing exceeded'),
        make_valid('CLM-P1', member_id='MBR-1', procedure_code='99213', service_date='2026-03-31'),
        _denied('CLM-D2', 'MBR-2', '99213', '2026-03-01', 'missing prior authorization'),
        _denied('CLM-D3', 'MBR-3', '99213', '2026-03-10', 'not medically necessary'),
    ])
    out = pipe.denial_followups()
    breakdown = out['fixed_window_by_reason']
    assert [r['reason'] for r in breakdown] == [
        'missing prior authorization', 'timely filing exceeded', 'not medically necessary']
    assert [r['share'] for r in breakdown] == [0.0, 1.0, None]
    for key in ('eligible_denials', 'excluded_recent_denials', 'with_later_paid_within_window'):
        assert sum(r[key] for r in breakdown) == out['fixed_window'][key]
    assert out['by_reason'] == []


def test_denial_followup_month_cohorts_use_denial_date_not_paid_date(tmp_path):
    pipe = Pipeline(tmp_path / 'claims.csv')
    pipe.ingest([
        _denied('CLM-D1', 'MBR-1', '99213', '2026-02-28'),
        make_valid('CLM-P1', member_id='MBR-1', procedure_code='99213', service_date='2026-03-01'),
        _denied('CLM-D2', 'MBR-2', '99213', '2026-03-01'),
        _denied('CLM-D3', 'MBR-3', '99213', '2026-03-02'),
        _denied('CLM-D4', 'MBR-4', '99213', '2026-03-31'),
    ])
    out = pipe.denial_followups()
    rows = out['fixed_window_by_service_month']
    assert rows == [
        {'month': '2026-02', 'eligible_denials': 1, 'excluded_recent_denials': 0,
         'with_later_paid_within_window': 1, 'share': 1.0},
        {'month': '2026-03', 'eligible_denials': 1, 'excluded_recent_denials': 2,
         'with_later_paid_within_window': 0, 'share': 0.0},
    ]
    for key in ('eligible_denials', 'excluded_recent_denials', 'with_later_paid_within_window'):
        assert sum(row[key] for row in rows) == out['fixed_window'][key]


def test_followup_cumulative_horizons_hold_eligible_denominator_fixed(tmp_path):
    pipe = Pipeline(tmp_path / 'claims.csv')
    pipe.ingest([
        _denied('CLM-W1', 'MBR-1', '99213', '2026-03-01'),
        make_valid('CLM-P1', member_id='MBR-1', procedure_code='99213', service_date='2026-03-08'),
        _denied('CLM-W2', 'MBR-2', '99213', '2026-03-01'),
        make_valid('CLM-P2', member_id='MBR-2', procedure_code='99213', service_date='2026-03-15'),
        _denied('CLM-W3', 'MBR-3', '99213', '2026-03-01'),
        make_valid('CLM-P3', member_id='MBR-3', procedure_code='99213', service_date='2026-03-31'),
        _denied('CLM-W4', 'MBR-4', '99213', '2026-03-01'),
        _denied('CLM-RECENT', 'MBR-5', '99213', '2026-03-25'),
        make_valid('CLM-P5', member_id='MBR-5', procedure_code='99213', service_date='2026-03-26'),
    ])
    out = pipe.denial_followups()
    assert out['fixed_window_cumulative'] == [
        {'days': 7, 'eligible_denials': 4, 'matches': 1, 'share': 0.25},
        {'days': 14, 'eligible_denials': 4, 'matches': 2, 'share': 0.5},
        {'days': 30, 'eligible_denials': 4, 'matches': 3, 'share': 0.75},
    ]
    assert out['with_later_paid'] == 4


def test_reconcile_catches_inconsistent_denial_followup_denominators(tmp_path, monkeypatch):
    pipe = Pipeline(tmp_path / 'claims.csv')
    pipe.ingest([
        _denied('CLM-E', 'MBR-1', '99213', '2026-03-01'),
        _denied('CLM-R', 'MBR-2', '99213', '2026-03-02'),
        make_valid('CLM-P', service_date='2026-03-31'),
    ])
    result = pipe.denial_followups()
    result['denied_claims'] = 1
    result['fixed_window']['eligible_denials'] = 0
    monkeypatch.setattr(pipe, 'denial_followups', lambda: result)
    failed = {r['check']: (r['view'], r['store']) for r in pipe.reconcile() if not r['ok']}
    assert failed == {'denial follow-up: matchable denials': (1, 2),
                      'denial follow-up: 30-day eligible denials': (0, 1)}


def test_reconcile_independently_checks_matches_at_the_30_day_boundary(tmp_path, monkeypatch):
    pipe = Pipeline(tmp_path / 'claims.csv')
    pipe.ingest([
        _denied('CLM-A', 'MBR-1', '99213', '2026-03-01'),
        make_valid('CLM-B', member_id='MBR-1', procedure_code='99213', service_date='2026-03-01'),
        make_valid('CLM-C', member_id='MBR-1', procedure_code='99213', service_date='2026-03-31'),
        _denied('CLM-D', 'MBR-2', '99213', '2026-03-01'),
        make_valid('CLM-E', member_id='MBR-2', procedure_code='99213', service_date='2026-04-01'),
    ])
    check = 'denial follow-up: matches within 30 days'
    assert next(row for row in pipe.reconcile() if row['check'] == check)['store'] == 1
    followup = pipe.denial_followups()
    followup['fixed_window']['with_later_paid_within_window'] = 2
    monkeypatch.setattr(pipe, 'denial_followups', lambda: followup)
    assert [row for row in pipe.reconcile() if not row['ok']] == [
        {'check': check, 'view': 2, 'store': 1, 'ok': False}]


def test_denial_followup_counts_reused_nearest_paid_keys_not_paid_rows(tmp_path):
    pipe = Pipeline(tmp_path / 'claims.csv')
    pipe.ingest([
        _denied('CLM-D1', 'MBR-1', '99213', '2026-03-01'),
        _denied('CLM-D2', 'MBR-1', '99213', '2026-03-02'),
        make_valid('CLM-P1', member_id='MBR-1', procedure_code='99213', service_date='2026-03-08'),
        make_valid('CLM-P2', member_id='MBR-1', procedure_code='99213', service_date='2026-03-08'),
        make_valid('CLM-P3', member_id='MBR-1', procedure_code='99213', service_date='2026-03-09'),
        _denied('CLM-D3', 'MBR-2', '99213', '2026-03-01'),
        make_valid('CLM-P4', member_id='MBR-2', procedure_code='99213', service_date='2026-03-08'),
        make_valid('CLM-P5', member_id='MBR-2', procedure_code='99213', service_date='2026-03-08'),
        make_valid('CLM-P6', member_id='MBR-2', procedure_code='99213', service_date='2026-04-01'),
        _denied('CLM-RECENT', 'MBR-1', '99213', '2026-04-01'),
        make_valid('CLM-LATEST', member_id='MBR-1', procedure_code='99213', service_date='2026-04-02'),
    ])
    out = pipe.denial_followups()
    assert out['fixed_window']['with_later_paid_within_window'] == 3
    assert out['fixed_window_match_reuse'] == {
        'denials_with_multiple_candidate_paid_dates': 2,
        'distinct_paid_member_procedure_dates': 2,
        'paid_member_procedure_dates_matching_multiple_denials': 1,
        'denials_sharing_a_paid_member_procedure_date': 2,
    }


def test_duplicate_denials_with_nothing_paid_on_the_service_key(monkeypatch):
    from healthdata.pipeline import Pipeline as ClaimsPipeline

    def row(cid, member, status, paid, billed=100.0):
        return {"claim_id": cid, "member_id": member, "procedure_code": "99213", "service_date": "2026-01-05",
                "status": status, "denial_reason": "duplicate claim" if status == "denied" else "",
                "billed_amount": billed, "paid_amount": paid}

    rows = [row("C1", "M1", "denied", 0), row("C2", "M1", "denied", 0),       # nothing paid: both count
            row("C3", "M2", "denied", 0), row("C4", "M2", "paid", 50),        # later claim paid: excluded
            row("C5", "M3", "denied", 0, 40.0)]                               # single claim counts
    pipe = ClaimsPipeline.__new__(ClaimsPipeline)
    monkeypatch.setattr(pipe, "load_store", lambda: {r["claim_id"]: r for r in rows})
    out = pipe.duplicate_leakage()
    assert (out["duplicate_denials_nothing_paid"], out["nothing_paid_groups"], out["nothing_paid_billed"]) == (3, 2, 240.0)
    assert out["nothing_paid_by_other_claim"] == {"no other claim": 2}

    rows += [dict(row("C6", "M4", "denied", 0), denial_reason="timely filing exceeded"), row("C7", "M4", "denied", 0),
             row("C8", "M5", "paid", 0), row("C9", "M5", "denied", 0)]
    assert pipe.duplicate_leakage()["nothing_paid_by_other_claim"] == {
        "no other claim": 2, "timely filing exceeded": 1, "includes a claim that was not denied": 1}


def test_denial_followups_by_plan_add_up_to_the_fixed_window(monkeypatch):
    from healthdata import report
    from healthdata.pipeline import Pipeline

    def row(member, date, status, plan):
        return {"member_id": member, "procedure_code": "99213", "service_date": date, "status": status,
                "plan_type": plan, "denial_reason": "timely filing exceeded" if status == "denied" else ""}

    rows = [row("M1", "2026-01-01", "denied", "PPO"), row("M1", "2026-01-05", "paid", "HMO"),
            row("M2", "2026-01-01", "denied", "HMO"), row("M3", "2026-03-01", "denied", "HMO")]
    pipe = Pipeline.__new__(Pipeline)
    monkeypatch.setattr(pipe, "load_store", lambda: dict(enumerate(rows)))
    out = pipe.denial_followups()
    assert [(r["plan"], r["eligible_denials"], r["excluded_recent_denials"], r["with_later_paid_within_window"])
            for r in out["fixed_window_by_plan"]] == [("HMO", 1, 1, 0), ("PPO", 1, 0, 1)]
    md = report.render_markdown([], [], [], 0, denial_followup=out)
    hmo, ppo = out["fixed_window_by_plan"]
    assert (hmo["low"], hmo["high"], ppo["low"], ppo["high"]) == (0.0, 0.7935, 0.2065, 1.0)   # 0/1 and 1/1
    assert f"| PPO | 1 | 0 | 1 | 100.00% | {ppo['low']:.1%} to 100.0% |" in md


def test_reconcile_checks_each_plans_follow_up_against_raw_rows(tmp_path, monkeypatch):
    pipe = Pipeline(tmp_path / "plans.csv")
    pipe.ingest([make_valid("CLM-P1", member_id="M1", plan_type="PPO", service_date="2026-01-01", status="denied",
                            denial_reason="timely filing exceeded", paid_amount=0, allowed_amount=0),
                 make_valid("CLM-P2", member_id="M1", plan_type="PPO", service_date="2026-01-05"),
                 make_valid("CLM-P3", member_id="M2", plan_type="HMO", service_date="2026-03-01")])
    good = {r["check"]: r["ok"] for r in pipe.reconcile()}
    assert good["denial follow-up: PPO eligible denials"] and good["denial follow-up: PPO matches within 30 days"]

    real = pipe.denial_followups()
    real["fixed_window_by_plan"][0]["with_later_paid_within_window"] = 0
    monkeypatch.setattr(pipe, "denial_followups", lambda: real)
    bad = [r["check"] for r in pipe.reconcile() if not r["ok"]]
    assert bad == ["denial follow-up: PPO matches within 30 days"]


def test_appeal_scenario_splits_the_queue_by_reason(tmp_path):
    pipe = Pipeline(tmp_path / "ap.csv")
    d = dict(status="denied", paid_amount=0, allowed_amount=0)
    pipe.ingest([make_valid("CLM-1", billed_amount=300, denial_reason="timely filing exceeded", **d),
                 make_valid("CLM-2", billed_amount=500, denial_reason="not medically necessary", **d),
                 make_valid("CLM-3", billed_amount=100, denial_reason="not medically necessary", **d),
                 make_valid("CLM-4")])
    out = pipe.appeal_scenario()
    assert [(r["reason"], r["denied_claims"], r["denied_billed"], r["share_of_billed_in_scope"],
             r["largest_claim_billed"]) for r in out["by_reason"]] == [
        ("not medically necessary", 2, 600.0, 0.6667, 500.0), ("timely filing exceeded", 1, 300.0, 0.3333, 300.0)]
    assert sum(r["denied_billed"] for r in out["by_reason"]) == out["denied_billed_in_scope"]
    left = pipe.appeal_scenario(exclude_reasons=("not medically necessary",))["by_reason"]
    assert [r["reason"] for r in left] == ["timely filing exceeded"]


def test_appeal_scenario_counts_largest_claims_needed_for_billed_share(tmp_path):
    pipe = Pipeline(tmp_path / "cv.csv")
    d = dict(status="denied", paid_amount=0, allowed_amount=0, denial_reason="timely filing exceeded")
    pipe.ingest([make_valid(f"CLM-{i}", billed_amount=a, **d) for i, a in enumerate([10, 500, 300, 90, 100], 1)])
    assert pipe.appeal_scenario()["largest_first_coverage"] == [
        {"share_of_billed": 0.5, "claims_needed": 1, "share_of_claims": 0.2},      # 500 of 1000 is exactly half
        {"share_of_billed": 0.8, "claims_needed": 2, "share_of_claims": 0.4}]
    empty = Pipeline(tmp_path / "none.csv").appeal_scenario()["largest_first_coverage"]
    assert [c["claims_needed"] for c in empty] == [None, None]


def test_appeal_scenario_ages_the_queue_from_service_date(tmp_path):
    pipe = Pipeline(tmp_path / "age.csv")
    d = dict(status="denied", paid_amount=0, allowed_amount=0, denial_reason="timely filing exceeded")
    dates = ["2026-07-01", "2026-06-01", "2026-05-31", "2026-04-02", "2026-04-01", "2026-01-02", "2026-01-01"]
    pipe.ingest([make_valid(f"CLM-{i}", service_date=day, billed_amount=100, **d) for i, day in enumerate(dates)])
    out = pipe.appeal_scenario()
    assert out["age_as_of_latest_service_date"] == "2026-07-01"
    # ages in days: 0, 30, 31, 90, 91, 180, 181
    assert [b["denied_claims"] for b in out["by_service_age"]] == [2, 2, 2, 1, 0]
    assert sum(b["denied_billed"] for b in out["by_service_age"]) == out["denied_billed_in_scope"]
    assert Pipeline(tmp_path / "none.csv").appeal_scenario()["age_as_of_latest_service_date"] is None


def test_duplicate_leakage_splits_later_paid_dollars_by_procedure(tmp_path, monkeypatch):
    def row(cid, member, code, paid, status="paid", reason=""):
        return {"claim_id": cid, "member_id": member, "procedure_code": code, "service_date": "2026-12-01",
                "paid_amount": paid, "billed_amount": "100", "status": status, "denial_reason": reason}
    rows = [row("A1", "M1", "99213", "90"), row("A2", "M1", "99213", "80"), row("A3", "M1", "99213", "70"),
            row("B1", "M2", "27447", "20000"), row("B2", "M2", "27447", "19000"),
            row("C1", "M3", "93000", "40"), row("C2", "M3", "93000", "0", "denied", "duplicate claim")]
    pipe = Pipeline(tmp_path / "c.csv")
    monkeypatch.setattr(pipe, "load_store", lambda: {r["claim_id"]: r for r in reversed(rows)})
    out = pipe.duplicate_leakage()
    assert out["leaked_by_procedure"] == [{"procedure": "27447", "claims": 1, "paid": 19000.0},
                                          {"procedure": "99213", "claims": 2, "paid": 150.0}]
    assert sum(p["paid"] for p in out["leaked_by_procedure"]) == out["leaked_paid"]
    from healthdata import report

    md = report.render_markdown([], [], [], 7, dup_leakage=out)
    assert "| 99213 | 2 | $150 | 0.8% |" in md and "not a confirmed overpayment" in md


def test_stop_loss_new_crossers_counts_only_members_the_latest_batch_moves_over(tmp_path, monkeypatch):
    from healthdata import report

    def row(cid, member, paid, day="2026-12-01"):
        return {"claim_id": cid, "member_id": member, "service_date": day, "paid_amount": paid}
    rows = [row("CLM-61201-B02-000001", "M1", "20000"), row("CLM-61202-B01-000001", "M1", "6000"),
            row("CLM-61201-B02-000002", "M2", "30000"), row("CLM-61202-B01-000002", "M2", "100"),   # already above
            row("CLM-61201-B02-000003", "M3", "24000"), row("CLM-61202-B01-000003", "M3", "1000"),  # equal is not above
            row("CLM-61201-B02-000004", "M4", "24000", "2025-12-01"),                               # other service year
            row("CLM-61202-B01-000004", "M4", "2000"),
            row("CLM-00007-000001", "M5", "90000")]                                                 # legacy id, not a batch
    pipe = Pipeline(tmp_path / "x.csv")
    monkeypatch.setattr(pipe, "load_store", lambda: {r["claim_id"]: r for r in rows})
    out = pipe.stop_loss_new_crossers(25000.0)
    assert (out["batch"], out["year"]) == ("CLM-61202-B01", 2026)   # later day beats a higher batch number
    assert out["members"] == [{"member_id": "M1", "paid_before": 20000.0, "paid_now": 26000.0, "batch_paid": 6000.0}]
    md = report.render_markdown([], [], [], 9, stop_loss_crossers=[out, pipe.stop_loss_new_crossers(50000.0)])
    assert "| $25,000 | M1 | $20,000 | $6,000 | $26,000 |" in md and "| $50,000 | none |" in md


def test_stop_loss_by_plan_uses_latest_year_and_keeps_unpaid_members(tmp_path, monkeypatch):
    from healthdata import report

    def row(cid, member, plan, paid, day="2026-12-01"):
        return {"claim_id": cid, "member_id": member, "plan_type": plan, "service_date": day, "paid_amount": paid}
    rows = [row("C1", "M1", "PPO", "20000"), row("C2", "M1", "PPO", "7000"),      # 27,000 across two claims
            row("C3", "M2", "PPO", "25000"),                                        # equal is not above
            row("C4", "M3", "PPO", "0"),                                            # unpaid stays in the denominator
            row("C5", "M4", "HMO", "90000", "2025-12-01"), row("C6", "M4", "HMO", "10")]
    pipe = Pipeline(tmp_path / "p.csv")
    monkeypatch.setattr(pipe, "load_store", lambda: {r["claim_id"]: r for r in rows})
    out = pipe.stop_loss_by_plan(25000.0)
    hmo, ppo = out["plans"]
    assert out["year"] == 2026 and (hmo["plan"], hmo["members"], hmo["above"], hmo["low"]) == ("HMO", 1, 0, 0.0)
    assert (ppo["members"], ppo["above"], ppo["paid_above"]) == (3, 1, 2000.0)
    assert abs(ppo["low"] - 0.0615) < 0.001 and abs(ppo["high"] - 0.7923) < 0.001   # Wilson interval for 1 of 3
    md = report.render_markdown([], [], [], 6, stop_loss_plans=[out])
    assert "| $25,000 | PPO | 3 | 1 | 33.3% (6.1% to 79.2%) | $2,000 |" in md and "not a rate per enrolled member" in md


def test_stop_loss_lookback_groups_members_by_position_at_the_cutoff(tmp_path, monkeypatch):
    from healthdata import report

    def row(cid, member, paid, day):
        return {"claim_id": cid, "member_id": member, "service_date": day, "paid_amount": paid}
    rows = [row("C1", "above", "30000", "2026-10-31"),
            row("C2", "crossed", "15000", "2026-09-01"), row("C3", "crossed", "11000", "2026-11-01"),
            row("C4", "stayed", "20000", "2026-10-01"),
            row("C5", "low", "100", "2026-10-01"), row("C6", "low", "200", "2026-12-20"),
            row("C7", "late", "40000", "2026-11-15"),
            row("C8", "old", "90000", "2025-10-01")]                      # other service year
    pipe = Pipeline(tmp_path / "l.csv")
    monkeypatch.setattr(pipe, "load_store", lambda: {r["claim_id"]: r for r in rows})
    out = pipe.stop_loss_lookback(25000.0)
    assert (out["cutoff"], out["latest"]) == ("2026-10-31", "2026-12-20")
    assert [(g["at_cutoff"], g["members"], g["above_by_latest"]) for g in out["groups"]] == [
        ("above", 1, 1), ("approaching", 2, 1), ("below", 1, 0), ("no claim yet", 1, 1)]
    md = report.render_markdown([], [], [], 8, stop_loss_lookbacks=[out])
    assert "| $25,000 | approaching | 2 | 1 | 50.0% |" in md and "not a forecast" in md
    rows[:] = [row("C1", "m", "1", "2026-02-01")]                       # too early in the year for a cutoff
    assert pipe.stop_loss_lookback(25000.0)["groups"] == []


def test_reconcile_flags_a_stop_loss_view_that_drops_members(tmp_path, monkeypatch):
    pipe = Pipeline(tmp_path / "r.csv")
    pipe.ingest([make_valid(f"CLM-{i}", member_id=f"M{i}", service_date=day) for i, day in
                 enumerate(["2026-09-01", "2026-10-01", "2026-12-01"])])
    rows = {r["check"]: r for r in pipe.reconcile() if r["check"].startswith("stop-loss")}
    assert len(rows) == 16 and all(r["ok"] for r in rows.values())
    real = pipe.stop_loss_by_plan
    monkeypatch.setattr(pipe, "stop_loss_by_plan", lambda a: {**real(a), "plans": []})
    bad = [r["check"] for r in pipe.reconcile() if not r["ok"]]
    assert bad == ["stop-loss $25,000: plan split members", "stop-loss $50,000: plan split members"]


def test_stop_loss_duplicate_exposure_removes_only_repeats_of_a_paid_claim(tmp_path, monkeypatch):
    from healthdata import report

    def row(cid, member, paid, proc="27447", day="2026-12-01", status="paid", reason=""):
        return {"claim_id": cid, "member_id": member, "procedure_code": proc, "service_date": day,
                "paid_amount": paid, "billed_amount": "1", "diagnosis_code": "I10", "status": status,
                "denial_reason": reason}
    rows = [row("A1", "M1", "20000"), row("A2", "M1", "20000"),                       # above only with the repeat
            row("B1", "M2", "30000"), row("B2", "M2", "5000"),                         # above either way
            row("C1", "M3", "0", status="denied", reason="timely filing exceeded"),
            row("C2", "M3", "26000")]                                                  # first payment is kept
    pipe = Pipeline(tmp_path / "d.csv")
    monkeypatch.setattr(pipe, "load_store", lambda: {r["claim_id"]: r for r in rows})
    out = pipe.stop_loss_duplicate_exposure(25000.0)
    assert (out["above"], out["above_without"], out["paid_above"], out["paid_above_without"]) == (3, 2, 26000.0, 6000.0)
    assert out["members"] == [{"member_id": "M1", "paid": 40000.0, "paid_without": 20000.0}]
    md = report.render_markdown([], [], [], 6, stop_loss_duplicates=[out])
    assert "| $25,000 | 3 | 2 | $26,000 | $6,000 |" in md and "only with those claims: M1." in md


def test_out_of_pocket_screen_sums_cost_share_per_member_year_and_skips_denials(tmp_path):
    from healthdata.claims import ClaimGenerator
    from healthdata.pipeline import Pipeline

    base = ClaimGenerator(1).claim(dt.date(2026, 5, 1))

    def row(cid, member, day, allowed, paid, status="paid"):
        return {**base, "claim_id": cid, "member_id": member, "service_date": day, "billed_amount": 9000.0,
                "allowed_amount": allowed, "paid_amount": paid, "status": status,
                "denial_reason": "timely filing exceeded" if status == "denied" else ""}

    pipe = Pipeline(tmp_path / "claims.csv")
    pipe.ingest([row("A1", "M1", "2026-05-01", 4000.10, 2000.05), row("A2", "M1", "2026-06-01", 3000.0, 1999.95, "adjusted"),
                 row("A3", "M1", "2026-06-02", 5000.0, 0.0, "denied"), row("A4", "M2", "2026-06-02", 4000.0, 1000.0),
                 row("A5", "M1", "2025-12-31", 100.0, 90.0)])
    out = pipe.out_of_pocket_screen((3000.0,))
    assert [y["year"] for y in out["years"]] == [2025, 2026]
    this_year = out["years"][1]
    assert (this_year["members"], this_year["cost_share"], this_year["largest_member_cost_share"]) == (2, 6000.10, 3000.10)
    assert this_year["layers"] == [{"limit": 3000.0, "members_above": 1, "cost_share_above": 0.10}]  # exactly 3000 is not above
    with pytest.raises(ValueError):
        pipe.out_of_pocket_screen((0,))


def test_out_of_pocket_stop_loss_shift_adds_cost_share_above_limit_to_paid(tmp_path):
    base = ClaimGenerator(1).claim(dt.date(2026, 5, 1))

    def row(cid, member, day, allowed, paid):
        return {**base, "claim_id": cid, "member_id": member, "service_date": day, "billed_amount": 90000.0,
                "allowed_amount": allowed, "paid_amount": paid, "status": "paid", "denial_reason": ""}

    pipe = Pipeline(tmp_path / "claims.csv")
    pipe.ingest([row("A1", "M1", "2026-05-01", 30000.0, 24000.0),     # share 6000: 3000 over the limit
                 row("A2", "M2", "2026-05-01", 33000.0, 26000.0),     # already above; share 7000
                 row("A3", "M3", "2025-05-01", 80000.0, 60000.0)])    # earlier year, ignored
    out = pipe.out_of_pocket_stop_loss_shift((3000.0,), (25000.0,))
    assert out == {"year": 2026, "rows": [{"limit": 3000.0, "attachment": 25000.0, "members_before": 1,
                                           "members_after": 2, "excess_before": 1000.0, "excess_after": 7000.0}]}
    with pytest.raises(ValueError):
        pipe.out_of_pocket_stop_loss_shift((3000.0,), ())


def test_reconcile_flags_an_out_of_pocket_view_that_is_off(tmp_path, monkeypatch):
    pipe = Pipeline(tmp_path / "r.csv")
    pipe.ingest([make_valid(f"CLM-{i}", member_id=f"M{i}", service_date=day) for i, day in
                 enumerate(["2025-09-01", "2026-10-01", "2026-12-01"])])
    rows = [r for r in pipe.reconcile() if r["check"].startswith("out-of-pocket")]
    assert rows and all(r["ok"] for r in rows)
    real = pipe.out_of_pocket_screen

    def drop_oldest_year():
        out = real()
        return {**out, "years": out["years"][1:]}

    monkeypatch.setattr(pipe, "out_of_pocket_screen", drop_oldest_year)
    bad = [r["check"] for r in pipe.reconcile() if not r["ok"]]
    assert bad == ["out-of-pocket 2025: members", "out-of-pocket 2025: cost share $"]


def test_member_cost_shares_match_the_out_of_pocket_screen_and_chart_writes(tmp_path):
    from healthdata import report

    pipe = Pipeline(tmp_path / "c.csv")
    assert pipe.member_cost_shares() == {"year": None, "latest_service_date": None, "shares": []}
    assert not report.plot_cost_share_distribution(pipe.member_cost_shares(), tmp_path / "none.png")
    pipe.ingest(ClaimGenerator(seed=33).claims(400, service_date=dt.date(2026, 12, 1), spread_days=90))
    data = pipe.member_cost_shares()
    (year,) = pipe.out_of_pocket_screen()["years"]
    assert (data["year"], len(data["shares"])) == (year["year"], year["members"])
    for layer in year["layers"]:
        assert sum(s > layer["limit"] for s in data["shares"]) == layer["members_above"]
    assert max(data["shares"]) == year["largest_member_cost_share"]
    assert report.plot_cost_share_distribution(data, tmp_path / "share.png")
    assert (tmp_path / "share.png").stat().st_size > 1000


def test_out_of_pocket_by_plan_splits_the_same_members_as_the_screen(tmp_path):
    from healthdata import report

    pipe = Pipeline(tmp_path / "c.csv")
    assert pipe.out_of_pocket_by_plan() == {"limit": 6000.0, "year": None, "plans": []}
    pipe.ingest(ClaimGenerator(seed=33).claims(600, service_date=dt.date(2026, 12, 1), spread_days=90))
    out = pipe.out_of_pocket_by_plan(3000.0)
    (year,) = pipe.out_of_pocket_screen((3000.0,))["years"]
    assert out["year"] == year["year"]
    assert sum(p["members"] for p in out["plans"]) == year["members"]
    assert sum(p["above"] for p in out["plans"]) == year["layers"][0]["members_above"] > 0
    assert all(p["low"] <= p["share"] <= p["high"] for p in out["plans"])
    md = report.render_markdown([], [], [], 600, oop_plans=out)
    assert "### Members above the limit by plan" in md and "not benefit effects" in md
    with pytest.raises(ValueError):
        pipe.out_of_pocket_by_plan(0)


def test_out_of_pocket_crossing_months_counts_each_member_once_in_service_order(tmp_path):
    base = ClaimGenerator(1).claim(dt.date(2026, 5, 1))

    def row(cid, member, day, share, status="paid"):
        return {**base, "claim_id": cid, "member_id": member, "service_date": day, "billed_amount": 9000.0,
                "allowed_amount": share + 100.0, "paid_amount": 100.0 if status == "paid" else 0.0, "status": status,
                "denial_reason": "" if status == "paid" else "timely filing exceeded"}

    pipe = Pipeline(tmp_path / "c.csv")
    assert pipe.out_of_pocket_crossing_months()["months"] == []
    pipe.ingest([row("A3", "M1", "2026-09-01", 500.0), row("A1", "M1", "2026-03-01", 600.0),
                 row("A2", "M1", "2026-06-01", 500.0), row("B1", "M2", "2026-06-02", 1000.0),   # exactly at: not above
                 row("B2", "M2", "2026-07-01", 4000.0, "denied"), row("C1", "M3", "2025-06-01", 5000.0)])
    out = pipe.out_of_pocket_crossing_months(1000.0)
    assert out["year"] == 2026 and out["months"] == [
        {"month": "2026-03", "newly_above": 0, "above_by_month_end": 0},
        {"month": "2026-06", "newly_above": 1, "above_by_month_end": 1},
        {"month": "2026-09", "newly_above": 0, "above_by_month_end": 1}]
    (year,) = [y for y in pipe.out_of_pocket_screen((1000.0,))["years"] if y["year"] == 2026]
    assert year["layers"][0]["members_above"] == out["months"][-1]["above_by_month_end"]
    with pytest.raises(ValueError):
        pipe.out_of_pocket_crossing_months(float("nan"))


def test_reconcile_flags_by_plan_and_crossing_month_views_that_drop_members(tmp_path, monkeypatch):
    pipe = Pipeline(tmp_path / "r.csv")
    pipe.ingest(ClaimGenerator(seed=33).claims(600, service_date=dt.date(2026, 12, 1), spread_days=90))
    real_plans, real_months = pipe.out_of_pocket_by_plan, pipe.out_of_pocket_crossing_months
    monkeypatch.setattr(pipe, "out_of_pocket_by_plan", lambda: {**real_plans(), "plans": real_plans()["plans"][1:]})
    monkeypatch.setattr(pipe, "out_of_pocket_crossing_months", lambda: {**real_months(), "months": []})
    bad = [r["check"] for r in pipe.reconcile() if not r["ok"]]
    assert "out-of-pocket by plan: members" in bad
    assert sum(p["above"] for p in real_plans()["plans"]) > 0          # so an empty crossing view must be wrong
    assert "out-of-pocket crossing months: above by latest date" in bad


def test_out_of_pocket_watch_keeps_members_close_to_but_not_above_the_limit(tmp_path):
    base = ClaimGenerator(1).claim(dt.date(2026, 5, 1))

    def row(cid, member, share):
        return {**base, "claim_id": cid, "member_id": member, "service_date": "2026-05-01", "billed_amount": 9000.0,
                "allowed_amount": share + 100.0, "paid_amount": 100.0, "status": "paid", "denial_reason": ""}

    pipe = Pipeline(tmp_path / "c.csv")
    assert pipe.out_of_pocket_watch()["members"] == []
    pipe.ingest([row("A", "M1", 799.99), row("B", "M2", 800.0), row("C", "M3", 1000.0), row("D", "M4", 1000.01),
                 row("E", "M5", 950.0)])
    out = pipe.out_of_pocket_watch(1000.0, 0.8)
    assert [(m["member_id"], m["remaining_to_limit"]) for m in out["members"]] == [("M3", 0.0), ("M5", 50.0), ("M2", 200.0)]
    for bad in ((0, 0.8), (1000.0, 0), (1000.0, 1.5)):
        with pytest.raises(ValueError):
            pipe.out_of_pocket_watch(*bad)


def test_year_views_stay_on_the_full_year_until_april(tmp_path):
    import datetime as dt
    from healthdata.pipeline import reporting_date
    assert reporting_date([dt.date(2027, 1, 2)]) == dt.date(2027, 1, 2)          # nothing earlier to show
    assert reporting_date([dt.date(2025, 12, 1), dt.date(2027, 1, 2)]) == dt.date(2027, 1, 2)   # not the year before
    assert reporting_date([dt.date(2026, 12, 30), dt.date(2027, 3, 31)]) == dt.date(2026, 12, 30)
    assert reporting_date([dt.date(2026, 12, 30), dt.date(2027, 4, 1)]) == dt.date(2027, 4, 1)

    pipe = Pipeline(tmp_path / "c.csv")
    big = dict(billed_amount=70000, allowed_amount=68000, paid_amount=60000)
    pipe.ingest([make_valid("CLM-A", service_date="2026-12-20", **big),
                 make_valid("CLM-B", member_id="MBR-0002", service_date="2027-01-03")])
    for view in (pipe.stop_loss_watch(), pipe.member_cost_shares(), pipe.stop_loss_by_plan(),
                 pipe.stop_loss_duplicate_exposure(), pipe.out_of_pocket_by_plan(), pipe.out_of_pocket_watch(),
                 pipe.out_of_pocket_crossing_months(), pipe.out_of_pocket_stop_loss_shift()):
        assert view["year"] == 2026
    assert pipe.stop_loss_watch()["above"] == 1 and pipe.stop_loss_lookback()["latest"] == "2026-12-20"
    assert all(c["ok"] for c in pipe.reconcile())
    assert "service year 2026. 2027 has 1 claim(s)" in pipe.year_view_note()

    pipe.ingest([make_valid("CLM-C", member_id="MBR-0003", service_date="2027-04-01")])
    assert pipe.stop_loss_watch()["year"] == 2027 and pipe.year_view_note() == ""
    assert all(c["ok"] for c in pipe.reconcile())
