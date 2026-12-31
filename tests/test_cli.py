import json

from healthdata import cli
from healthdata.pipeline import Pipeline


def make_valid(claim_id, **overrides):
    claim = {
        "claim_id": claim_id, "member_id": "MBR-0001", "plan_type": "PPO",
        "age_band": "30-44", "service_date": "2026-11-01",
        "procedure_code": "99213", "diagnosis_code": "I10",
        "billed_amount": 100.0, "allowed_amount": 80.0,
        "paid_amount": 60.0, "status": "paid", "denial_reason": "",
    }
    claim.update(overrides)
    return claim


def store(tmp_path):
    path = tmp_path / "c.csv"
    Pipeline(path).ingest([
        make_valid("CLM-A", member_id="MBR-0001", plan_type="PPO", billed_amount=100,
                   allowed_amount=80, paid_amount=60),
        make_valid("CLM-B", member_id="MBR-0001", plan_type="PPO", billed_amount=200,
                   allowed_amount=0, paid_amount=0, status="denied",
                   denial_reason="duplicate claim"),
        make_valid("CLM-C", member_id="MBR-0002", plan_type="HMO"),
    ])
    return path


def test_member_summary_totals(tmp_path):
    out = cli.member_summary(Pipeline(store(tmp_path)), "MBR-0001")
    assert out["claims"] == 2 and out["denied"] == 1
    assert out["billed"] == 300.0 and out["paid"] == 60.0
    assert out["claim_ids"] == ["CLM-A", "CLM-B"]
    assert cli.member_summary(Pipeline(store(tmp_path)), "NOPE") is None


def test_claim_and_plan_lookup_case_insensitive(tmp_path):
    pipe = Pipeline(store(tmp_path))
    assert cli.lookup_claim(pipe, "CLM-C")["plan_type"] == "HMO"
    assert cli.lookup_claim(pipe, "missing") is None
    assert cli.plan_summary(pipe, "ppo")["claims"] == 2


def test_main_prints_json_and_exit_codes(tmp_path, capsys):
    path = store(tmp_path)
    assert cli.main(["member", "MBR-0001"], store=path) == 0
    assert json.loads(capsys.readouterr().out)["claims"] == 2
    assert cli.main(["claim", "nope"], store=path) == 1
    assert "no claim found" in capsys.readouterr().out


def test_procedure_summary_math_and_reasons(tmp_path):
    out = cli.procedure_summary(Pipeline(store(tmp_path)), "99213")
    assert out["claims"] == 3 and out["denial_rate"] == 0.3333
    assert out["avg_billed"] == 133.33 and out["avg_paid_non_denied"] == 60.0
    assert out["denial_reasons"] == {"duplicate claim": 1}
    assert cli.procedure_summary(Pipeline(store(tmp_path)), "00000") is None


def test_diagnosis_summary_case_insensitive_and_all_denied(tmp_path):
    path = tmp_path / "d.csv"
    Pipeline(path).ingest([make_valid("CLM-X", diagnosis_code="E11.9", status="denied",
                                      paid_amount=0, allowed_amount=0, denial_reason="timely filing exceeded")])
    out = cli.diagnosis_summary(Pipeline(path), "e11.9")
    assert out["denial_rate"] == 1.0 and out["avg_paid_non_denied"] == 0.0  # no divide-by-zero
    assert out["denial_reasons"] == {"timely filing exceeded": 1}


def test_main_procedure_and_diagnosis_commands(tmp_path, capsys):
    path = store(tmp_path)
    assert cli.main(["procedure", "99213"], store=path) == 0
    assert json.loads(capsys.readouterr().out)["claims"] == 3
    assert cli.main(["diagnosis", "ZZZ"], store=path) == 1
    assert "no diagnosis found" in capsys.readouterr().out


def test_whole_store_commands_and_reconcile_exit_code(tmp_path, capsys):
    path = store(tmp_path)
    assert cli.main(["reconcile"], store=path) == 0
    rows = json.loads(capsys.readouterr().out)
    assert len(rows) == 74 and all(r["ok"] for r in rows)
    assert cli.main(["origins"], store=path) == 0
    n = len(Pipeline(path).load_store())
    assert json.loads(capsys.readouterr().out) == {"generated": n}
    assert cli.main(["bands"], store=path) == 0
    assert sum(b["claims"] for b in json.loads(capsys.readouterr().out)) == n
    # break the store: a blank plan makes the plan views drop that row, so exit code is 2
    import csv
    from healthdata.pipeline import FIELDNAMES
    rows_in = list(Pipeline(path).load_store().values())
    rows_in[0]["plan_type"] = ""
    with path.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=FIELDNAMES); w.writeheader(); w.writerows(rows_in)
    assert cli.main(["reconcile"], store=path) == 2


def test_summary_command(tmp_path, capsys):
    assert cli.main(["summary"], store=store(tmp_path)) == 0
    out = json.loads(capsys.readouterr().out)
    assert out["claims"] == len(Pipeline(store_path := None or (tmp_path / "c.csv")).load_store())
    assert out["denial_rate"] > 0 and "generated" in out["origins"]


def test_months_command_prints_distribution(tmp_path, capsys):
    import json
    from healthdata.cli import main
    from healthdata.pipeline import Pipeline
    store = tmp_path / "c.csv"
    Pipeline(store).ingest([make_valid("A-1", service_date="2026-10-01")])
    assert main(["months"], store=store) == 0
    assert json.loads(capsys.readouterr().out)[0]["month"] == "2026-10"


def test_gates_command_reports_each_check_and_exit_code(tmp_path, capsys):
    import json
    from healthdata.cli import main
    from healthdata.pipeline import Pipeline
    store = tmp_path / "g.csv"
    Pipeline(store).ingest([make_valid("A-1", service_date="2026-10-01")])
    assert main(["gates"], store=store) == 0
    out = json.loads(capsys.readouterr().out)
    assert len(out) == 15 and all(g["ok"] for g in out) and out[0]["check"] == "amount consistency"
    # corrupt a row: paid above allowed
    import csv
    rows = list(csv.DictReader(store.open()))
    rows[0]["paid_amount"] = str(float(rows[0]["allowed_amount"]) + 50)
    with store.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=rows[0].keys()); w.writeheader(); w.writerows(rows)
    assert main(["gates"], store=store) == 2
    bad = [g for g in json.loads(capsys.readouterr().out) if not g["ok"]]
    assert bad[0]["check"] == "amount consistency" and bad[0]["issues"] == 1
    assert main(["gates"], store=tmp_path / "missing.csv") == 2


def test_denials_command_combines_category_and_plan_views(tmp_path, capsys):
    path = store(tmp_path)
    assert cli.main(["denials"], store=path) == 0
    out = json.loads(capsys.readouterr().out)
    assert [r["category"] for r in out["by_category"]] == ["billing error"]
    assert out["by_category"][0]["claims"] == 1 and out["by_category"][0]["share"] == 1.0
    plans = {r["plan"]: r for r in out["by_plan"]}
    assert plans["PPO"]["denied_billed"] == 200.0 and plans["HMO"]["denied_billed"] == 0.0
    assert "synthetic" in out["note"]
    assert cli.main(["denials"], store=tmp_path / "missing.csv") == 0     # empty store: empty views, not a crash
    assert json.loads(capsys.readouterr().out)["by_category"] == []


def test_profile_command_reports_blanks_distinct_and_numeric_range(tmp_path, capsys):
    path = store(tmp_path)
    assert cli.main(["profile"], store=path) == 0
    cols = {c["column"]: c for c in json.loads(capsys.readouterr().out)}
    assert cols["claim_id"]["distinct"] == 3 and cols["claim_id"]["blank"] == 0
    assert cols["billed_amount"]["min"] == 100.0 and cols["billed_amount"]["max"] == 200.0
    assert cols["denial_reason"]["blank"] == 2 and cols["denial_reason"]["distinct"] == 1
    assert "min" not in cols["status"]                       # text column: no numeric range
    assert cli.main(["profile"], store=tmp_path / "missing.csv") == 0
    assert json.loads(capsys.readouterr().out) == []


def test_batches_command_groups_by_batch_marker(tmp_path, capsys):
    path = tmp_path / "c.csv"
    Pipeline(path).ingest([make_valid("CLM-001", member_id="MBR-0001"),
                           make_valid("CLM-61127-B01-000001", member_id="MBR-0002"),
                           make_valid("CLM-61127-B01-000002", member_id="MBR-0003", status="denied", allowed_amount=0,
                                      paid_amount=0, denial_reason="timely filing exceeded"),
                           make_valid("CLM-61127-B02-000001", member_id="MBR-0004")])
    assert cli.main(["batches"], store=path) == 0
    out = json.loads(capsys.readouterr().out)
    assert out == [{"batch": "initial", "claims": 1, "denial_rate": 0.0},
                   {"batch": "61127-B01", "claims": 2, "denial_rate": 0.5},
                   {"batch": "61127-B02", "claims": 1, "denial_rate": 0.0}]
    assert cli.main(["batches"], store=tmp_path / "missing.csv") == 0
    assert json.loads(capsys.readouterr().out) == []


def test_dollar_waterfall_splits_and_reconciles(tmp_path, capsys):
    from healthdata import report
    path = tmp_path / "w.csv"
    pipe = Pipeline(path)
    pipe.ingest([
        make_valid("CLM-1", billed_amount=100, allowed_amount=80, paid_amount=60),
        make_valid("CLM-2", billed_amount=200, allowed_amount=10, paid_amount=0, status="denied",
                   denial_reason="duplicate claim"),
        make_valid("CLM-3", billed_amount=50, allowed_amount=40, paid_amount=40),
    ])
    w = pipe.dollar_waterfall()
    assert (w["billed"], w["denied_billed"], w["network_discount"], w["member_share"], w["plan_paid"]) == \
        (350.0, 200.0, 30.0, 20.0, 100.0)
    assert w["unreconciled"] == 0.0 and w["shares"]["denied_billed"] == round(200 / 350, 4)
    assert cli.main(["waterfall"], store=path) == 0
    assert json.loads(capsys.readouterr().out)["plan_paid"] == 100.0
    md = report.render_markdown([], [], [], 3, waterfall=w)
    assert "| Denied billed | $200.00 | 57.1% |" in md and "Unreconciled difference: $0.00." in md
    empty = Pipeline(tmp_path / "e.csv").dollar_waterfall()
    assert empty["billed"] == 0.0 and empty["shares"]["plan_paid"] == 0.0


def test_billed_percentiles_interpolate_skip_small_plans_and_render(tmp_path):
    from healthdata import report
    pipe = Pipeline(tmp_path / "p.csv")
    claims = [make_valid(f"CLM-{i}", billed_amount=float(i), allowed_amount=1, paid_amount=1) for i in range(1, 101)]
    claims += [make_valid("CLM-S1", plan_type="EPO", billed_amount=5)]
    pipe.ingest(claims)
    out = pipe.billed_percentiles()
    assert [r["plan"] for r in out] == ["PPO"]                       # EPO has 1 claim, skipped
    assert (out[0]["claims"], out[0]["p50"], out[0]["p90"], out[0]["p99"]) == (100, 50.5, 90.1, 99.01)
    assert Pipeline(tmp_path / "e.csv").billed_percentiles() == []
    md = report.render_markdown([], [], [], 100, percentiles=out)
    assert "| PPO | 100 | $50.50 | $90.10 | $99.01 |" in md


def test_age_band_denial_independence_detects_dependence_and_renders(tmp_path):
    from healthdata import report
    pipe = Pipeline(tmp_path / "a.csv")
    rows = []
    for i in range(40):   # band 0-17 never denied, 60-74 always denied: strongly dependent
        rows.append(make_valid(f"CLM-Y{i}", age_band="0-17"))
        rows.append(make_valid(f"CLM-O{i}", age_band="60-74", status="denied", denial_reason="duplicate claim",
                               allowed_amount=0, paid_amount=0))
    pipe.ingest(rows)
    out = pipe.age_band_denial_independence()
    assert out["bands"] == 2 and out["df"] == 1 and out["chi2"] == 80.0 and out["p_value"] < 0.001
    md = report.render_markdown([], [], [], 80, age_independence=out)
    assert "## Age band vs denial: independence test" in md and "chi2 = 80.0" in md
    one = Pipeline(tmp_path / "b.csv")
    one.ingest([make_valid("CLM-Z1")])
    assert one.age_band_denial_independence() == {"bands": 1}


def test_stats_command_bundles_percentiles_and_both_independence_tests(tmp_path, capsys):
    path = tmp_path / "s.csv"
    Pipeline(path).ingest([make_valid(f"CLM-{i}", billed_amount=float(i), allowed_amount=float(i) / 2, paid_amount=0 if i % 5 == 0 else float(i) / 4, plan_type="PPO" if i % 2 else "EPO",
                                      age_band="30-44" if i % 3 else "45-59", status="denied" if i % 5 == 0 else "paid",
                                      denial_reason="duplicate claim" if i % 5 == 0 else "")
                           for i in range(1, 61)])
    assert cli.main(["stats"], store=path) == 0
    out = json.loads(capsys.readouterr().out)
    assert set(out) == {"billed_percentiles", "plan_denial_independence", "age_band_denial_independence", "note"}
    assert {r["plan"] for r in out["billed_percentiles"]} == {"PPO", "EPO"}
    assert out["plan_denial_independence"]["df"] == 1 and "chi2" in out["age_band_denial_independence"]


def test_costshare_command_has_plan_and_age_views_and_note(tmp_path, capsys):
    path = store(tmp_path)
    assert cli.main(["costshare"], store=path) == 0
    out = json.loads(capsys.readouterr().out)
    assert {r["plan"] for r in out["by_plan"]} == {"PPO", "HMO"}
    assert out["by_age_band"][0]["age_band"] == "30-44"      # denied claim excluded, others share a band
    assert "say nothing about real groups" in out["note"]


def _conc_store(tmp_path, paids):
    path = tmp_path / f"k{len(list(tmp_path.glob('k*.csv')))}.csv"
    Pipeline(path).ingest([make_valid(f"CLM-{i}", member_id=f"MBR-{i:04d}", billed_amount=1000,
                                      allowed_amount=900, paid_amount=p, status="paid" if p else "denied",
                                      denial_reason="" if p else "timely filing exceeded") for i, p in enumerate(paids)])
    return Pipeline(path)


def test_paid_concentration_equal_and_skewed(tmp_path):
    eq = _conc_store(tmp_path, [100] * 10).member_paid_concentration()
    assert eq["members"] == 10 and eq["top_members"] == 1 and eq["top_share_of_paid"] == 0.1 and eq["gini"] == 0.0
    sk = _conc_store(tmp_path, [0] * 9 + [500]).member_paid_concentration()
    assert sk["top_share_of_paid"] == 1.0 and sk["gini"] == 0.9     # one of ten holds everything: (n-1)/n


def test_paid_concentration_guards_small_or_unpaid(tmp_path):
    assert _conc_store(tmp_path, [100] * 3).member_paid_concentration() == {"members": 3}
    assert _conc_store(tmp_path, [0] * 12).member_paid_concentration() == {"members": 12}


def test_concentration_command_has_note(tmp_path, capsys):
    path = _conc_store(tmp_path, [100] * 10).store_path
    assert cli.main(["memberconc"], store=path) == 0
    out = json.loads(capsys.readouterr().out)
    assert out["members"] == 10 and "not a statement about any real population" in out["note"]


def test_denials_by_weekday_counts_and_low_volume(tmp_path):
    path = tmp_path / "w.csv"
    pipe = Pipeline(path)
    pipe.ingest([
        make_valid("CLM-W1", service_date="2026-11-02"),                       # Monday
        make_valid("CLM-W2", service_date="2026-11-09", billed_amount=200, allowed_amount=0, paid_amount=0,
                   status="denied", denial_reason="duplicate claim"),           # Monday
        make_valid("CLM-W3", service_date="2026-11-07"),                       # Saturday
    ])
    rows = {r["weekday"]: r for r in pipe.denials_by_weekday(min_claims=2)}
    assert list(rows) == ["Monday", "Saturday"]                                # Monday first, empty days omitted
    assert rows["Monday"]["claims"] == 2 and rows["Monday"]["denied"] == 1 and rows["Monday"]["denial_rate"] == 0.5
    assert rows["Monday"]["low_volume"] is False and rows["Saturday"]["low_volume"] is True


def test_weekday_command_has_note(tmp_path, capsys):
    path = tmp_path / "w2.csv"
    Pipeline(path).ingest([make_valid("CLM-W1", service_date="2026-11-02")])
    assert cli.main(["weekday"], store=path) == 0
    out = json.loads(capsys.readouterr().out)
    assert out["by_weekday"][0]["weekday"] == "Monday" and "no weekday effect" in out["note"]


def test_allowed_variation_by_procedure_spread_and_guards(tmp_path):
    pipe = Pipeline(tmp_path / "r.csv")
    rows = [make_valid(f"CLM-R{i}", procedure_code="99213", plan_type="PPO", billed_amount=300, allowed_amount=100, paid_amount=80) for i in range(3)]
    rows += [make_valid(f"CLM-H{i}", procedure_code="99213", plan_type="HMO", billed_amount=300, allowed_amount=150, paid_amount=120) for i in range(3)]
    rows += [make_valid(f"CLM-S{i}", procedure_code="99214", plan_type="PPO", billed_amount=300, allowed_amount=100, paid_amount=80) for i in range(3)]
    pipe.ingest(rows)
    out = pipe.allowed_variation_by_procedure(min_claims=3)
    assert len(out) == 1 and out[0]["procedure_code"] == "99213"           # 99214 has one plan only
    assert out[0]["plan_means"] == {"HMO": 150.0, "PPO": 100.0} and out[0]["spread_pct"] == 50.0
    assert pipe.allowed_variation_by_procedure(min_claims=4) == []         # plans below the minimum are dropped


def test_ratespread_command_has_note(tmp_path, capsys):
    path = tmp_path / "r2.csv"
    Pipeline(path).ingest([make_valid("CLM-X1")])
    assert cli.main(["ratespread"], store=path) == 0
    out = json.loads(capsys.readouterr().out)
    assert out["procedures"] == [] and "not negotiated prices" in out["note"]


def test_diagnosis_denial_intervals_wilson_and_min_claims(tmp_path):
    pipe = Pipeline(tmp_path / "dx.csv")
    rows = [make_valid(f"CLM-A{i}", diagnosis_code="I10") for i in range(40)]
    rows += [make_valid(f"CLM-B{i}", diagnosis_code="E11.9", billed_amount=200, allowed_amount=0, paid_amount=0,
                        status="denied", denial_reason="duplicate claim") for i in range(40)]
    rows += [make_valid(f"CLM-C{i}", diagnosis_code="J45.909") for i in range(5)]
    pipe.ingest(rows)
    out = {r["code"]: r for r in pipe.diagnosis_denial_intervals(min_claims=30)}
    assert set(out) == {"I10", "E11.9"}                                   # 5-claim code dropped
    assert out["E11.9"]["denial_rate"] == 1.0 and out["I10"]["denial_rate"] == 0.0
    assert 0.9 < out["E11.9"]["low"] < 1.0 and out["E11.9"]["high"] == 1.0 and out["E11.9"]["differs_from_overall"]
    assert out["I10"]["low"] == 0.0 and 0 < out["I10"]["high"] < 0.1


def test_dxintervals_command_has_note(tmp_path, capsys):
    path = tmp_path / "dx2.csv"
    Pipeline(path).ingest([make_valid("CLM-1")])
    assert cli.main(["dxintervals"], store=path) == 0
    out = json.loads(capsys.readouterr().out)
    assert out["diagnoses"] == [] and "prompt to look" in out["note"]


def test_paid_per_active_member_by_month_math_and_guards(tmp_path):
    pipe = Pipeline(tmp_path / "pam.csv")
    pipe.ingest([
        make_valid("CLM-P1", member_id="MBR-0001", service_date="2026-10-03", paid_amount=60),
        make_valid("CLM-P2", member_id="MBR-0001", service_date="2026-10-20", paid_amount=40),
        make_valid("CLM-P3", member_id="MBR-0002", service_date="2026-10-21", paid_amount=20),
        make_valid("CLM-P4", member_id="MBR-0002", service_date="2026-09-01", paid_amount=30),
    ])
    out = pipe.paid_per_active_member_by_month(min_members=2)
    assert [r["month"] for r in out] == ["2026-09", "2026-10"]
    oct_ = out[1]
    assert oct_["active_members"] == 2 and oct_["claims"] == 3 and oct_["paid"] == 120.0
    assert oct_["paid_per_active_member"] == 60.0 and oct_["low_volume"] is False and out[0]["low_volume"] is True


def test_pam_command_has_not_pmpm_note(tmp_path, capsys):
    path = tmp_path / "pam2.csv"
    Pipeline(path).ingest([make_valid("CLM-1")])
    assert cli.main(["pam"], store=path) == 0
    assert "not true PMPM" in json.loads(capsys.readouterr().out)["note"]


def test_denied_dollars_pareto_shares_cumulative_and_ties(tmp_path):
    pipe = Pipeline(tmp_path / "par.csv")
    den = lambda i, code, amt: make_valid(f"CLM-D{i}", procedure_code=code, billed_amount=amt, allowed_amount=0,
                                          paid_amount=0, status="denied", denial_reason="duplicate claim")
    pipe.ingest([den(1, "99213", 300), den(2, "99213", 100), den(3, "80053", 400), den(4, "71046", 200),
                 make_valid("CLM-OK", procedure_code="99214", billed_amount=9999, allowed_amount=800, paid_amount=700)])
    out = pipe.denied_dollars_pareto(top=2)
    assert out["codes_with_denials"] == 3 and out["denied_billed_total"] == 1000.0
    assert [r["code"] for r in out["top"]] == ["80053", "99213"]          # 400 vs 400 tie: lower code first
    assert out["top"][0]["share"] == 0.4 and out["top"][1]["cumulative_share"] == 0.8


def test_pareto_empty_and_command(tmp_path, capsys):
    path = tmp_path / "par2.csv"
    Pipeline(path).ingest([make_valid("CLM-1")])
    assert Pipeline(path).denied_dollars_pareto() == {"codes_with_denials": 0, "denied_billed_total": 0.0, "top": []}
    assert cli.main(["pareto"], store=path) == 0
    assert "not money lost" in json.loads(capsys.readouterr().out)["note"]


def test_denial_rate_matrix_cells_thin_hidden_and_gap(tmp_path):
    pipe = Pipeline(tmp_path / "dm.csv")
    rows = []
    def add(prefix, plan, band, n, denied):
        for i in range(n):
            if i < denied:
                rows.append(make_valid(f"CLM-{prefix}{i}", plan_type=plan, age_band=band, billed_amount=200,
                                       allowed_amount=0, paid_amount=0, status="denied", denial_reason="duplicate claim"))
            else:
                rows.append(make_valid(f"CLM-{prefix}{i}", plan_type=plan, age_band=band))
    add("A", "PPO", "30-44", 40, 4)      # 10%
    add("B", "HMO", "30-44", 40, 12)     # 30%
    add("C", "HMO", "45-59", 5, 5)       # thin: hidden
    pipe.ingest(rows)
    out = pipe.denial_rate_matrix(min_claims=30)
    cell = {(r["plan"], b): c for r in out["rows"] for b, c in zip(out["bands"], r["cells"])}
    assert cell[("PPO", "30-44")] == {"claims": 40, "denial_rate": 0.1}
    assert cell[("HMO", "45-59")] == {"claims": 5, "denial_rate": None}
    assert out["max_gap_pp"] == 20.0 and out["overall_rate"] == round(21 / 85, 4)


def test_denial_matrix_gap_none_with_one_cell_and_command(tmp_path, capsys):
    path = tmp_path / "dm2.csv"
    Pipeline(path).ingest([make_valid("CLM-1")])
    assert Pipeline(path).denial_rate_matrix(min_claims=1)["max_gap_pp"] is None
    assert cli.main(["denialmatrix"], store=path) == 0
    assert "prompt to look" in json.loads(capsys.readouterr().out)["note"]


def test_service_date_gaps_runs_busiest_and_empty(tmp_path):
    pipe = Pipeline(tmp_path / "g.csv")
    pipe.ingest([make_valid("CLM-G1", service_date="2026-10-01"), make_valid("CLM-G2", service_date="2026-10-01"),
                 make_valid("CLM-G3", service_date="2026-10-04"),      # Oct 2-3 empty (2 days)
                 make_valid("CLM-G4", service_date="2026-10-10")])     # Oct 5-9 empty (5 days)
    out = pipe.service_date_gaps()
    assert out["first"] == "2026-10-01" and out["last"] == "2026-10-10" and out["days_covered"] == 10
    assert out["days_with_claims"] == 3
    assert out["gaps"] == [{"start": "2026-10-05", "end": "2026-10-09", "days": 5},
                           {"start": "2026-10-02", "end": "2026-10-03", "days": 2}]
    assert out["busiest_day"] == {"day": "2026-10-01", "claims": 2}
    capped = pipe.service_date_gaps(top=1)
    assert len(capped["gaps"]) == 1 and capped["gaps"][0]["days"] == 5
    assert capped["days_without_claims"] == 7 and capped["claims_without_valid_service_date"] == 0


def test_service_date_gaps_empty_store_and_command(tmp_path, capsys):
    path = tmp_path / "g2.csv"
    pipe = Pipeline(path)
    assert pipe.service_date_gaps() == {"days_covered": 0, "days_with_claims": 0, "days_without_claims": 0,
                                        "claims_without_valid_service_date": 0, "gaps": [], "busiest_day": None}
    pipe.ingest([make_valid("CLM-1", service_date="2026-10-01")])
    assert cli.main(["gaps"], store=path) == 0
    assert "not enrollment or proof of completeness" in json.loads(capsys.readouterr().out)["note"]


def test_repeat_denial_clustering_counts_and_expectation(tmp_path, capsys):
    pipe = Pipeline(tmp_path / "rep.csv")
    den = lambda i, m: make_valid(f"CLM-R{i}", member_id=m, status="denied", allowed_amount=0, paid_amount=0,
                                  denial_reason="duplicate claim")
    pipe.ingest([den(1, "MBR-0001"), den(2, "MBR-0001"), den(3, "MBR-0002"),
                 make_valid("CLM-R4", member_id="MBR-0002"), make_valid("CLM-R5", member_id="MBR-0003")])
    out = pipe.repeat_denial_clustering()
    assert out["members"] == 3 and out["with_denial"] == 2 and out["repeat_members"] == 1
    assert out["repeat_denial_share"] == round(2 / 3, 4) and out["denial_rate"] == 0.6
    # P(>=2 denials) at p=.6: n=2 -> .36, n=2 -> .36, n=1 -> 0
    assert out["expected_repeat_members"] == 0.7
    assert cli.main(["repeatdenials"], store=tmp_path / "rep.csv") == 0
    assert "independence benchmark" in json.loads(capsys.readouterr().out)["note"]


def test_repeat_denial_clustering_empty_store(tmp_path):
    assert Pipeline(tmp_path / "e.csv").repeat_denial_clustering()["members"] == 0


def test_denial_reason_mix_independence_math_and_guards(tmp_path, capsys):
    pipe = Pipeline(tmp_path / "mix.csv")
    den = lambda i, plan, reason: make_valid(f"CLM-M{i}", plan_type=plan, status="denied", allowed_amount=0,
                                             paid_amount=0, denial_reason=reason)
    # 2x2 table: PPO 30 dup / 10 auth, HMO 10 dup / 30 auth -> chi2 = 20, V = sqrt(20/80) = 0.5
    rows = [den(i, "PPO", "duplicate claim") for i in range(30)] + [den(100 + i, "PPO", "no prior authorization") for i in range(10)]
    rows += [den(200 + i, "HMO", "duplicate claim") for i in range(10)] + [den(300 + i, "HMO", "no prior authorization") for i in range(30)]
    pipe.ingest(rows)
    out = pipe.denial_reason_mix_independence()
    assert out["df"] == 1 and out["chi2"] == 20.0 and out["cramers_v"] == 0.5 and out["denied_claims"] == 80
    assert out["min_expected"] == 20.0 and out["small_cells"] is False and out["p_value"] < 0.001
    assert cli.main(["reasonmix"], store=tmp_path / "mix.csv") == 0
    assert "not evidence of fairness" in json.loads(capsys.readouterr().out)["note"]


def test_denial_reason_mix_needs_two_plans_and_two_reasons(tmp_path):
    pipe = Pipeline(tmp_path / "mix2.csv")
    assert pipe.denial_reason_mix_independence() == {"plans": 0, "reasons": 0}
    pipe.ingest([make_valid("CLM-X1", status="denied", allowed_amount=0, paid_amount=0, denial_reason="duplicate claim")])
    assert "chi2" not in pipe.denial_reason_mix_independence()


def test_batch_denial_homogeneity_flags_a_shifted_batch_and_skips_small_ones(tmp_path, capsys):
    pipe = Pipeline(tmp_path / "bh.csv")
    def batch(tag, n, denied):
        return [make_valid(f"CLM-{tag}-{i:06d}", member_id=f"MBR-{i:04d}",
                           **({"status": "denied", "allowed_amount": 0, "paid_amount": 0, "denial_reason": "duplicate claim"}
                              if i < denied else {})) for i in range(n)]
    pipe.ingest(batch("00001-B01", 100, 10) + batch("00001-B02", 100, 10) + batch("00001-B03", 100, 40) + batch("00001-B04", 10, 10))
    out = pipe.batch_denial_homogeneity()
    assert out["batches"] == 3 and out["claims"] == 300 and out["pooled_rate"] == 0.2     # tiny B04 excluded
    assert out["chi2"] == 37.5 and out["df"] == 2 and out["p_value"] < 0.001 and out["small_cells"] is False
    assert [f["batch"] for f in out["flagged"]] == ["00001-B01", "00001-B02", "00001-B03"]   # all beyond 2 SE of the pooled 0.2
    assert out["flagged"][2]["z"] == 5.0
    assert cli.main(["batchdrift"], store=tmp_path / "bh.csv") == 0
    assert "prompt to look" in json.loads(capsys.readouterr().out)["note"]


def test_batch_denial_homogeneity_needs_two_batches(tmp_path):
    pipe = Pipeline(tmp_path / "bh2.csv")
    assert pipe.batch_denial_homogeneity() == {"batches": 0}


def test_denial_trend_test_detects_a_rising_rate_and_reports_slope(tmp_path, capsys):
    pipe = Pipeline(tmp_path / "tr.csv")
    rows = []
    for mi, denied in enumerate([5, 15, 25, 35]):            # 100 claims a month: 5%, 15%, 25%, 35%
        for i in range(100):
            rows.append(make_valid(f"CLM-T{mi}{i:03d}", member_id=f"MBR-{i:04d}", service_date=f"2026-0{mi + 1}-10",
                                   **({"status": "denied", "allowed_amount": 0, "paid_amount": 0,
                                       "denial_reason": "duplicate claim"} if i < denied else {})))
    pipe.ingest(rows)
    out = pipe.denial_trend_test()
    assert out["months"] == 4 and out["claims"] == 400 and out["pooled_rate"] == 0.2
    assert out["slope_pp_per_month"] == 10.0 and out["z"] > 5 and out["p_value"] < 0.001
    assert (out["first"], out["last"]) == ("2026-01", "2026-04")
    assert cli.main(["trendtest"], store=tmp_path / "tr.csv") == 0
    assert "batch mix" in json.loads(capsys.readouterr().out)["note"]


def test_denial_trend_test_flat_series_and_guards(tmp_path):
    pipe = Pipeline(tmp_path / "tr2.csv")
    assert pipe.denial_trend_test() == {"months": 0}
    rows = [make_valid(f"CLM-F{m}{i:03d}", member_id=f"MBR-{i:04d}", service_date=f"2026-0{m}-10",
                       **({"status": "denied", "allowed_amount": 0, "paid_amount": 0, "denial_reason": "duplicate claim"} if i < 10 else {}))
            for m in (1, 2, 3) for i in range(50)]
    pipe.ingest(rows)
    out = pipe.denial_trend_test()
    assert out["z"] == 0.0 and out["p_value"] == 1.0 and out["slope_pp_per_month"] == 0.0
    assert pipe.denial_trend_test(min_claims=60) == {"months": 0}      # every month under the floor


def _confounded_store(tmp_path):
    """Early months are all 'regenerated' at 7% denied, later months all 'generated' at 14%.
    Neither family has any trend, but pooled over months the rate rises."""
    from healthdata.pipeline import Pipeline
    pipe = Pipeline(tmp_path / "cf.csv")
    rows = []
    for mi in range(1, 7):
        fam, rate = ("regenerated-2026-11-21", 7) if mi <= 3 else ("generated", 14)
        for i in range(100):
            rows.append(make_valid(f"CLM-C{mi}{i:03d}", member_id=f"MBR-{i:04d}", service_date=f"2026-0{mi}-10", data_origin=fam,
                                   **({"status": "denied", "allowed_amount": 0, "paid_amount": 0,
                                       "denial_reason": "duplicate claim"} if i < rate else {})))
    pipe.ingest(rows)
    return pipe


def test_pooled_trend_is_batch_mix_and_vanishes_within_origin_families(tmp_path):
    pipe = _confounded_store(tmp_path)
    out = pipe.denial_trend_stratified()
    assert out["pooled"]["p_value"] < 0.05 and out["pooled"]["slope_pp_per_month"] > 1       # looks like a time trend
    assert out["origin_mixed"] is True
    for fam in ("generated", "regenerated"):
        assert out["by_family"][fam]["slope_pp_per_month"] == 0.0 and out["by_family"][fam]["p_value"] == 1.0
    mix = pipe.origin_mix_by_month()
    assert mix["mixed"] and mix["months"][0]["families"] == {"regenerated": {"claims": 100, "share": 1.0, "denial_rate": 0.07}}
    assert mix["months"][-1]["families"]["generated"]["denial_rate"] == 0.14


def test_origin_family_mapping_and_unmixed_store(tmp_path):
    from healthdata.pipeline import Pipeline
    f = Pipeline.origin_family
    assert [f(None), f(""), f("generated"), f("regenerated-2026-11-21+2026-11-22"), f("x")] == \
        ["generated", "generated", "generated", "regenerated", "other"]
    pipe = Pipeline(tmp_path / "um.csv")
    assert pipe.origin_mix_by_month() == {"months": [], "mixed": False, "min_claims": 30,
                                          "excluded_outcome_selected": 0, "excluded_invalid_service_date": 0,
                                          "excluded_below_month_volume": 0}
    pipe.ingest([make_valid(f"CLM-U{i:03d}", member_id=f"MBR-{i:04d}", service_date="2026-10-10") for i in range(40)])
    assert pipe.origin_mix_by_month()["mixed"] is False


def test_temporal_commands_and_report_carry_the_batch_mix_caveat(tmp_path, capsys):
    from healthdata import report
    pipe = _confounded_store(tmp_path)
    for cmd in ("trendtest", "originmix", "pam"):
        assert cli.main([cmd], store=tmp_path / "cf.csv") == 0
        note = json.loads(capsys.readouterr().out)["note"]
        assert "data origins" in note and "not a time effect" in note.replace("does not show a time effect", "not a time effect")
    assert "descriptive, not a time effect" in report.MONTH_NOTE
    md = report.render_markdown([], [], [], 0, origin_mix=pipe.origin_mix_by_month())
    assert "## Service months by data origin" in md and "The mix shifts a lot" in md and "| 2026-01 | regenerated | 100 |" in md


def test_origin_family_rates_intervals_test_and_guards(tmp_path, capsys):
    pipe = _confounded_store(tmp_path)
    out = pipe.origin_family_rates()
    rows = {r["family"]: r for r in out["rows"]}
    assert rows["regenerated"]["denial_rate"] == 0.07 and rows["generated"]["denial_rate"] == 0.14
    lo, hi = rows["generated"]["ci95"]
    assert lo < 0.14 < hi and 0.09 < lo and hi < 0.2          # Wilson interval for 42/300
    assert out["df"] == 1 and out["p_value"] < 0.01
    assert cli.main(["originrates"], store=tmp_path / "cf.csv") == 0
    assert "base rate" in json.loads(capsys.readouterr().out)["note"]
    from healthdata.pipeline import Pipeline
    one = Pipeline(tmp_path / "one.csv")
    one.ingest([make_valid(f"CLM-O{i:03d}", member_id=f"MBR-{i:04d}") for i in range(40)])
    assert "chi2" not in one.origin_family_rates() and one.origin_family_rates()["families"] == 1


def test_origin_rates_exact_separates_regenerations_the_family_lumps(tmp_path, capsys):
    from healthdata.pipeline import Pipeline
    pipe = Pipeline(tmp_path / "ex.csv")
    rows = []
    for tag, rate in (("regenerated-2026-11-21", 5), ("regenerated-2026-11-23", 20), ("generated", 10)):
        for i in range(100):
            rows.append(make_valid(f"CLM-{tag[-2:]}{rate:02d}{i:03d}", member_id=f"MBR-{i:04d}", data_origin=tag,
                                   **({"status": "denied", "allowed_amount": 0, "paid_amount": 0,
                                       "denial_reason": "duplicate claim"} if i < rate else {})))
    pipe.ingest(rows)
    fam = {r["family"]: r["denial_rate"] for r in pipe.origin_family_rates()["rows"]}
    assert fam == {"generated": 0.1, "regenerated": 0.125}                       # family split hides the 5% vs 20% gap
    ex = pipe.origin_family_rates(exact=True)
    tags = {r["family"]: r["denial_rate"] for r in ex["rows"]}
    assert tags == {"generated": 0.1, "regenerated-2026-11-21": 0.05, "regenerated-2026-11-23": 0.2}
    assert ex["df"] == 2 and ex["p_value"] < 0.01
    assert cli.main(["originrates", "--exact"], store=tmp_path / "ex.csv") == 0
    assert len(json.loads(capsys.readouterr().out)["rows"]) == 3


def test_outcome_selected_tags_are_excluded_from_origin_rate_comparisons(tmp_path):
    from healthdata.pipeline import Pipeline
    f = Pipeline.outcome_selected
    assert [f("regenerated-2026-11-22"), f("regenerated-2026-11-21+2026-11-22"), f("regenerated-2026-11-22+2026-11-23"),
            f("regenerated-2026-11-21"), f("generated"), f(None)] == [True, True, True, False, False, False]
    pipe = Pipeline(tmp_path / "os.csv")
    rows = []
    for i in range(100):
        rows.append(make_valid(f"CLM-N{i:03d}", member_id=f"MBR-{i:04d}", data_origin="generated",
                               **({"status": "denied", "allowed_amount": 0, "paid_amount": 0, "denial_reason": "duplicate claim"} if i < 10 else {})))
        rows.append(make_valid(f"CLM-S{i:03d}", member_id=f"MBR-{i:04d}", data_origin="regenerated-2026-11-21+2026-11-22",
                               status="denied", allowed_amount=0, paid_amount=0, denial_reason="not covered"))
    pipe.ingest(rows)
    for out in (pipe.origin_family_rates(), pipe.origin_family_rates(exact=True)):
        assert [r["family"] for r in out["rows"]] == ["generated"] and out["excluded_outcome_selected"] == 100
    mix = pipe.origin_mix_by_month()
    assert mix["excluded_outcome_selected"] == 100 and list(mix["months"][0]["families"]) == ["generated"]


def test_stop_loss_view_counts_only_dollars_above_attachment(tmp_path):
    import pytest
    from healthdata.pipeline import Pipeline
    pipe = Pipeline(tmp_path / "s.csv")
    rows = []
    for m, amounts in (("MBR-0001", [600, 700]), ("MBR-0002", [400]), ("MBR-0003", [3000]), ("MBR-0004", [0])):
        for i, a in enumerate(amounts):
            rows.append(make_valid(f"CLM-{m[-1]}{i:05d}", member_id=m, billed_amount=a + 50, allowed_amount=a + 10, paid_amount=a, status="paid" if a else "denied",
                                   denial_reason="" if a else "timely filing exceeded"))
    pipe.ingest(rows)
    out = pipe.stop_loss_view(1000, min_members=2)
    assert out["members"] == 4 and out["members_above"] == 2           # MBR-0001 1300, MBR-0003 3000
    assert out["excess_paid"] == 300 + 2000 and out["largest_excess"] == 2000
    assert out["share_of_paid_above"] == round(2300 / 4700, 4) and out["share_members_above"] == 0.5
    assert pipe.stop_loss_view(5000, min_members=2)["members_above"] == 0
    assert pipe.stop_loss_view(0, min_members=2)["excess_paid"] == 4700
    assert pipe.stop_loss_view(1000)["members"] == 4 and "excess_paid" not in pipe.stop_loss_view(1000)   # under min_members
    with pytest.raises(ValueError):
        pipe.stop_loss_view(-1)


def test_independence_notes_no_longer_claim_a_large_p_is_expected(capsys):
    import json
    from healthdata import cli, report
    for cmd in ("stats", "reasonmix", "batchdrift"):
        cli.main([cmd])
        note = json.loads(capsys.readouterr().out)["note"]
        assert "is expected" not in note and "regenerated" in note
    import inspect
    assert "is the expected result" not in inspect.getsource(report)


def test_appeal_scenario_applies_rates_to_denied_billed_and_honors_exclusions(tmp_path, capsys):
    import json as _json
    import pytest
    from healthdata import cli
    from healthdata.pipeline import Pipeline
    store = tmp_path / "a.csv"
    pipe = Pipeline(store)
    den = {"status": "denied", "allowed_amount": 0, "paid_amount": 0}
    pipe.ingest([make_valid("CLM-00001-000001", billed_amount=100, **den, denial_reason="Duplicate claim"),
                 make_valid("CLM-00002-000001", billed_amount=300, **den, denial_reason="Coding error"),
                 make_valid("CLM-00003-000001", billed_amount=999)])      # paid claim: out of scope
    out = pipe.appeal_scenario((0.5, 0.1))
    assert out["denied_claims_in_scope"] == 2 and out["denied_billed_in_scope"] == 400.0
    assert [s["overturn_rate"] for s in out["scenarios"]] == [0.1, 0.5]
    assert out["scenarios"][1] == {"overturn_rate": 0.5, "claims_touched": 1.0, "billed_touched": 200.0}
    ex = pipe.appeal_scenario((0.5,), ("Duplicate claim",))
    assert ex["denied_billed_in_scope"] == 300.0 and ex["excluded_reasons"] == ["Duplicate claim"]
    with pytest.raises(ValueError):
        pipe.appeal_scenario((1.5,))
    assert cli.main(["appealscenario", "--rates", "0.2", "--exclude", "Coding error"], store=store) == 0
    o = _json.loads(capsys.readouterr().out)
    assert o["denied_billed_in_scope"] == 100.0 and "assumptions, not predictions" in o["note"]
    assert cli.main(["appealscenario", "--rates", "2"], store=store) == 2


def test_repeat_denial_clustering_z_and_caveat(tmp_path, capsys):
    import json as _json
    from healthdata import cli
    from healthdata.pipeline import Pipeline
    store = tmp_path / "z.csv"
    pipe = Pipeline(store)
    den = {"status": "denied", "allowed_amount": 0, "paid_amount": 0, "denial_reason": "coding error"}
    rows = []
    for i, m in enumerate(("MBR-0001", "MBR-0002", "MBR-0003", "MBR-0004")):
        for j in range(2):
            rows.append(make_valid(f"CLM-{i + 1:05d}-{j:06d}", member_id=m, **(den if i == 0 else {})))
    pipe.ingest(rows)
    out = pipe.repeat_denial_clustering()
    assert out["repeat_members"] == 1 and out["expected_repeat_members"] == 0.2   # 4 * 0.25**2
    assert out["z"] == 1.55                                                        # (1 - 0.25) / sqrt(4 * 0.0625 * 0.9375)
    assert cli.main(["repeatdenials"], store=store) == 0
    note = _json.loads(capsys.readouterr().out)["note"]
    assert "positive z is a prompt to look" in note and "originrates" in note
    assert Pipeline(tmp_path / "empty.csv").repeat_denial_clustering()["members"] == 0


def test_utilization_distribution_buckets_and_command(tmp_path, capsys):
    path = tmp_path / "u.csv"
    pipe = Pipeline(path)
    assert pipe.utilization_distribution()["members"] == 0
    rows = [make_valid(f"CLM-U{i}", member_id="MBR-A") for i in range(5)]
    rows += [make_valid(f"CLM-V{i}", member_id="MBR-B") for i in range(2)]
    rows += [make_valid("CLM-W1", member_id="MBR-C")]
    pipe.ingest(rows)
    out = pipe.utilization_distribution()
    assert out["members"] == 3 and out["claims"] == 8 and out["max"] == 5 and out["median"] == 2
    assert out["buckets"] == {"1": 1, "2": 1, "3-4": 0, "5+": 1}
    assert out["mean"] == round(8 / 3, 3) and out["top_decile_claim_share"] == round(5 / 8, 4)
    assert cli.main(["utilization"], store=path) == 0
    assert "enrollment" in json.loads(capsys.readouterr().out)["note"]


def _whole_store_commands():
    """Command names read from cli.py itself, so a newly added view is swept automatically."""
    import re
    from pathlib import Path
    src = (Path(cli.__file__)).read_text()
    names = set(re.findall(r'add_parser\("(\w+)"\)', src))
    for block in re.findall(r'for name in \(([^)]*)\)', src):
        names |= set(re.findall(r'"(\w+)"', block))
    return sorted(names - {"claim", "member", "plan", "procedure", "diagnosis"})   # keyed commands take an id


def test_every_whole_store_command_survives_empty_and_single_claim_stores(tmp_path, capsys):
    """Sweep: no command may crash or print nothing on an empty store or a one-claim store."""
    cmds = _whole_store_commands()
    assert len(cmds) >= 25 and {"gates", "utilization", "stoploss", "appealscenario"} <= set(cmds)
    empty = tmp_path / "empty.csv"
    one = tmp_path / "one.csv"
    Pipeline(one).ingest([make_valid("CLM-1")])
    for store in (empty, one):
        for c in cmds:
            try:
                rc = cli.main([c], store=store)
            except SystemExit as e:                      # argparse exit means a required option is missing
                raise AssertionError(f"{c} exited with {e.code} on {store.name}")
            out = capsys.readouterr().out
            assert out.strip(), f"{c} printed nothing on {store.name} (rc {rc})"
            assert rc in (0, 1, 2), (c, rc)


def test_every_command_is_documented_in_the_cli_docstring_and_readme():
    """Doc-drift guard: a view added to the CLI must also appear in the module docstring and README."""
    from pathlib import Path
    readme = (Path(cli.__file__).resolve().parents[2] / "README.md").read_text()
    cmds = _whole_store_commands() + ["claim", "member", "plan", "procedure", "diagnosis"]
    missing_doc = [c for c in cmds if f"query.py {c}" not in cli.__doc__]
    missing_readme = [c for c in cmds if f"query.py {c}" not in readme]
    assert not missing_doc, f"add to the cli.py docstring: {missing_doc}"
    assert not missing_readme, f"add to README: {missing_readme}"


def test_stoploss_rejects_nan_and_inf_attachment_and_appeal_rejects_unknown_exclusion(tmp_path, capsys):
    """Regression: --attachment nan/inf was accepted and returned a plausible-looking all-zero
    view; --exclude with a misspelled reason silently excluded nothing."""
    path = store(tmp_path)
    for bad in ("nan", "inf", "-inf", "-1"):
        assert cli.main(["stoploss", f"--attachment={bad}"], store=path) == 2
        assert "finite non-negative" in capsys.readouterr().out
    assert cli.main(["appealscenario", "--exclude", "duplicate claimm"], store=path) == 2
    msg = capsys.readouterr().out
    assert "unknown denial reason" in msg and "duplicate claim" in msg
    assert cli.main(["appealscenario", "--exclude", "duplicate claim"], store=path) == 0
    assert '"denied_claims_in_scope": 0' in capsys.readouterr().out


def test_all_key_lookups_ignore_case_and_surrounding_spaces(tmp_path, capsys):
    """Regression: plan and code lookups were case-insensitive but claim and member were exact,
    and stray spaces failed everywhere. Output carries the stored spelling."""
    path = store(tmp_path)
    for argv, field, want in ((["claim", " clm-a "], "claim_id", "CLM-A"), (["member", "mbr-0001"], "member_id", "MBR-0001"),
                              (["plan", " ppo"], "plan", "PPO"), (["procedure", "99213 "], "procedure_code", "99213"),
                              (["diagnosis", "i10"], "diagnosis_code", "I10")):
        assert cli.main(argv, store=path) == 0, argv
        assert json.loads(capsys.readouterr().out)[field] == want
    assert cli.main(["claim", "CLM-"], store=path) == 1      # no prefix matching
    capsys.readouterr()


def test_dxbreadth_command_empty_and_populated(tmp_path, capsys):
    import json as _json
    from healthdata.pipeline import Pipeline
    from tests.test_pipeline import make_valid
    path = tmp_path / "claims.csv"
    assert cli.main(["dxbreadth"], store=path) == 0
    out = _json.loads(capsys.readouterr().out)
    assert out["members"] == 0 and "note" in out
    pipe = Pipeline(path)
    pipe.ingest([make_valid("CLM-A1", member_id="MBR-1", diagnosis_code="I10"),
                 make_valid("CLM-A2", member_id="MBR-1", diagnosis_code="E11")])
    assert cli.main(["dxbreadth"], store=path) == 0
    out = _json.loads(capsys.readouterr().out)
    assert out["members"] == 1
    assert {g["breadth"]: g["members"] for g in out["groups"]} == {"1 code": 0, "2 codes": 1, "3+ codes": 0}


def test_claim_paid_concentration_shares_skips_and_floor(tmp_path, capsys):
    path = tmp_path / "c.csv"
    pipe = Pipeline(path)
    claims = [make_valid(f"CLM-{i:03d}", member_id=f"MBR-{i:04d}", billed_amount=1000, allowed_amount=900, paid_amount=10)
              for i in range(98)]
    claims.append(make_valid("CLM-BIG", member_id="MBR-9000", billed_amount=1000, allowed_amount=900, paid_amount=900))
    claims.append(make_valid("CLM-DEN", member_id="MBR-9001", billed_amount=500, allowed_amount=0, paid_amount=0,
                             status="denied", denial_reason="duplicate claim"))
    pipe.ingest(claims)
    out = pipe.claim_paid_concentration()
    assert out["claims"] == 99                                   # the denied claim is skipped
    assert out["paid_total"] == 1880.0                           # 98 * 10 + 900
    assert out["largest_claim_share"] == round(900 / 1880, 4)
    top1 = out["tops"][0]
    assert top1["claims"] == 1 and top1["share_of_paid"] == round(900 / 1880, 4)
    assert out["tops"][2]["claims"] == 9 and out["tops"][2]["share_of_paid"] == round((900 + 80) / 1880, 4)
    assert Pipeline(tmp_path / "none.csv").claim_paid_concentration() == {"claims": 0}
    assert cli.main(["claimconc"], store=path) == 0
    assert "share_of_paid" in capsys.readouterr().out


def test_member_arrivals_by_month_new_vs_returning_and_skips(tmp_path, capsys):
    path = tmp_path / "c.csv"
    pipe = Pipeline(path)
    pipe.ingest([
        make_valid("CLM-1", member_id="MBR-0001", service_date="2026-09-05"),
        make_valid("CLM-2", member_id="MBR-0002", service_date="2026-09-20"),
        make_valid("CLM-3", member_id="MBR-0001", service_date="2026-10-02"),     # returning
        make_valid("CLM-4", member_id="MBR-0003", service_date="2026-10-03"),     # new
        make_valid("CLM-5", member_id="MBR-0003", service_date="2026-10-04"),     # same member, same month: counted once
        make_valid("CLM-6", member_id="MBR-0003", service_date="2026-11-01"),     # returning
        make_valid("CLM-7", member_id="MBR-0004", service_date="2026-11-09"),     # new
    ])
    out = pipe.member_arrivals_by_month()
    assert out["skipped_rows"] == 0
    got = [(r["month"], r["active_members"], r["new_members"], r["returning_members"], r["first_month"]) for r in out["months"]]
    assert got == [("2026-09", 2, 2, 0, True), ("2026-10", 2, 1, 1, False), ("2026-11", 2, 1, 1, False)]
    assert out["months"][1]["new_share"] == 0.5
    assert Pipeline(tmp_path / "none.csv").member_arrivals_by_month() == {"months": [], "skipped_rows": 0}
    assert cli.main(["arrivals"], store=path) == 0
    assert "not newly enrolled" in capsys.readouterr().out


def test_same_day_claims_counts_rates_duplicate_exclusion_and_skips(tmp_path, capsys):
    path = tmp_path / "c.csv"
    pipe = Pipeline(path)
    dup = dict(billed_amount=100, allowed_amount=0, paid_amount=0, status="denied")
    pipe.ingest([
        make_valid("CLM-1", member_id="MBR-0001", service_date="2026-11-01"),                       # single day
        make_valid("CLM-2", member_id="MBR-0002", service_date="2026-11-01", **dup, denial_reason="not covered"),  # single, denied
        make_valid("CLM-3", member_id="MBR-0003", service_date="2026-11-01"),                       # multi day pair
        make_valid("CLM-4", member_id="MBR-0003", service_date="2026-11-01", procedure_code="99214", **dup,
                   denial_reason="duplicate claim"),
        make_valid("CLM-5", member_id="MBR-0001", service_date="2026-11-02"),                       # same member, other day: single
    ])
    out = pipe.same_day_claims()
    assert (out["member_days"], out["multi_claim_days"], out["claims"], out["claims_on_multi_claim_days"]) == (4, 1, 5, 2)
    assert out["multi_claim_share_of_claims"] == 0.4 and out["max_claims_one_day"] == 2 and out["skipped_rows"] == 0
    a = out["all_denials"]
    assert (a["single_denied"], a["multi_denied"], a["single_rate"], a["multi_rate"]) == (1, 1, 0.3333, 0.5)
    e = out["excluding_duplicate_claim_denials"]
    assert (e["single_denied"], e["multi_denied"], e["multi_rate"]) == (1, 0, 0.0)
    assert 0 < a["p_value"] <= 1
    assert Pipeline(tmp_path / "none.csv").same_day_claims()["member_days"] == 0
    assert cli.main(["sameday"], store=path) == 0
    assert "multi_claim_days" in capsys.readouterr().out


def test_age_band_denial_intervals_wilson_order_flag_and_empty(tmp_path, capsys):
    path = tmp_path / "c.csv"
    pipe = Pipeline(path)
    assert pipe.age_band_denial_intervals() == []
    den = dict(billed_amount=100, allowed_amount=0, paid_amount=0, status="denied", denial_reason="not covered")
    claims = [make_valid(f"CLM-A{i}", age_band="0-17", **den) for i in range(100)]            # 100% denied
    claims += [make_valid(f"CLM-B{i}", age_band="75+") for i in range(90)]                    # none denied
    claims += [make_valid(f"CLM-C{i}", age_band="30-44") for i in range(5)]                   # thin band, none denied
    pipe.ingest(claims)
    out = pipe.age_band_denial_intervals()
    assert [r["age_band"] for r in out] == ["0-17", "30-44", "75+"]                            # AGE_BANDS order
    young = out[0]
    assert young["denial_rate"] == 1.0 and young["high"] == 1.0 and 0.96 < young["low"] < 0.97   # Wilson, 100 of 100
    assert young["differs_from_overall"] is True and out[2]["differs_from_overall"] is True
    thin = out[1]
    assert thin["claims"] == 5 and thin["denial_rate"] == 0.0 and thin["low"] == 0.0 and 0.43 < thin["high"] < 0.44
    assert thin["differs_from_overall"] is True            # upper bound 0.43 sits below the 0.51 overall rate (100 of 195)
    assert cli.main(["ageintervals"], store=path) == 0
    assert "Wilson" in capsys.readouterr().out


def test_denial_reason_mix_by_age_band_hand_computed_table_and_guards(tmp_path, capsys):
    path = tmp_path / "c.csv"
    pipe = Pipeline(path)
    assert pipe.denial_reason_mix_by_age_band() == {"age_bands": 0, "reasons": 0}
    claims = []
    for band, reason, n in (("0-17", "not medically necessary", 20), ("0-17", "missing prior authorization", 10),
                            ("75+", "not medically necessary", 10), ("75+", "missing prior authorization", 20)):
        for i in range(n):
            claims.append(make_valid(f"CLM-{band}-{reason[:3]}-{i}", age_band=band, billed_amount=100, allowed_amount=0,
                                     paid_amount=0, status="denied", denial_reason=reason))
    claims.append(make_valid("CLM-PAID", age_band="30-44"))                      # paid claims are not in the table
    pipe.ingest(claims)
    out = pipe.denial_reason_mix_by_age_band()
    # [[20, 10], [10, 20]]: expected 15 per cell, chi2 = 4 * 25 / 15 = 6.667, df 1, V = sqrt(6.667 / 60) = 1/3
    assert out["age_bands"] == 2 and out["reasons"] == 2 and out["denied_claims"] == 60
    assert out["chi2"] == 6.667 and out["df"] == 1 and out["cramers_v"] == 0.3333
    assert out["min_expected"] == 15.0 and out["small_cells"] is False and 0.009 < out["p_value"] < 0.011
    one = Pipeline(tmp_path / "one.csv")
    one.ingest([make_valid("CLM-1", age_band="0-17", billed_amount=100, allowed_amount=0, paid_amount=0, status="denied",
                           denial_reason="not covered")])
    assert one.denial_reason_mix_by_age_band() == {"age_bands": 1, "reasons": 1}
    assert pipe.denial_reason_mix_independence()["plans"] == 1                    # plan test unchanged by the refactor
    assert cli.main(["reasonage"], store=path) == 0
    assert "age band x reason" in capsys.readouterr().out


def test_every_whole_store_command_is_deterministic_on_a_generated_store(tmp_path, capsys):
    """Two runs of the same command over the same store must print byte-identical output.
    The sweep above proves nothing crashes; this catches output that depends on set or dict
    ordering, wall-clock time or randomness, which would make reports and CI diffs flaky."""
    from healthdata.claims import ClaimGenerator
    path = tmp_path / "gen.csv"
    pipe = Pipeline(path)
    pipe.ingest(ClaimGenerator(seed=2026, batch=1).claims(400) + ClaimGenerator(seed=2027, batch=2).claims(400))
    cmds = _whole_store_commands()
    assert len(cmds) >= 40
    unstable = []
    for c in cmds:
        outs = []
        for _ in range(2):
            rc = cli.main([c], store=path)
            outs.append((rc, capsys.readouterr().out))
        assert outs[0][1].strip(), f"{c} printed nothing on a generated store"
        if outs[0] != outs[1]:
            unstable.append(c)
    assert not unstable, f"output changed between two runs: {unstable}"


def test_planintervals_command_wording_and_no_expected_result_claim(tmp_path, capsys):
    import inspect
    from healthdata import pipeline, report
    path = store(tmp_path)
    assert cli.main(["planintervals"], store=path) == 0
    out = json.loads(capsys.readouterr().out)
    assert {p["plan"] for p in out["plans"]} == {"PPO", "HMO"} and all(0 <= p["low"] <= p["high"] <= 1 for p in out["plans"])
    assert "not evidence of fairness" in out["note"] and "narrower" in out["note"]
    # wording: overlap must never be called expected or the expected result
    for text in (inspect.getsource(report), inspect.getsource(pipeline.Pipeline.plan_denial_intervals)):
        assert "overlap with the overall rate is expected" not in text and "is the expected result" not in text


def test_procintervals_min_claims_thin_codes_flag_and_empty(tmp_path, capsys):
    path = tmp_path / "c.csv"
    pipe = Pipeline(path)
    assert pipe.procedure_denial_intervals()["procedures"] == []
    den = dict(billed_amount=100, allowed_amount=0, paid_amount=0, status="denied", denial_reason="not covered")
    claims = [make_valid(f"CLM-A{i}", procedure_code="99213", **den) for i in range(60)]     # all denied
    claims += [make_valid(f"CLM-B{i}", procedure_code="93000") for i in range(60)]            # none denied
    claims += [make_valid(f"CLM-C{i}", procedure_code="80053") for i in range(3)]             # thin
    pipe.ingest(claims)
    out = pipe.procedure_denial_intervals()
    assert out["codes_listed"] == 2 and out["codes_below_min"] == 1 and out["flagged"] == 2
    assert [r["procedure_code"] for r in out["procedures"]] == ["93000", "99213"]
    assert all(0 <= r["low"] <= r["denial_rate"] <= r["high"] <= 1 for r in out["procedures"])
    assert pipe.procedure_denial_intervals(min_claims=1)["codes_listed"] == 3
    assert cli.main(["procintervals"], store=path) == 0
    o = json.loads(capsys.readouterr().out)
    assert "not a finding" in o["note"] and o["overall_denial_rate"] == round(60 / 123, 4)


def test_reasonproc_known_table_degenerate_and_cli(tmp_path, capsys):
    path = tmp_path / "c.csv"
    pipe = Pipeline(path)
    den = dict(billed_amount=100, allowed_amount=0, paid_amount=0, status="denied")
    assert "p_value" not in pipe.denial_reason_mix_by_procedure()
    claims = [make_valid(f"CLM-A{i}", procedure_code="99213", denial_reason="not covered", **den) for i in range(20)]
    claims += [make_valid(f"CLM-B{i}", procedure_code="93000", denial_reason="duplicate", **den) for i in range(20)]
    pipe.ingest(claims)
    out = pipe.denial_reason_mix_by_procedure()
    assert out["procedures"] == 2 and out["reasons"] == 2 and out["denied_claims"] == 40
    assert out["chi2"] == 40.0 and out["df"] == 1 and out["cramers_v"] == 1.0 and out["p_value"] < 0.001   # perfectly separated
    assert out["min_expected"] == 10.0 and out["small_cells"] is False
    assert cli.main(["reasonproc"], store=path) == 0
    o = json.loads(capsys.readouterr().out)
    assert "not evidence the mix is the same" in o["note"]


def test_costproc_dollar_weighted_values_min_claims_and_denied_excluded(tmp_path, capsys):
    path = tmp_path / "c.csv"
    pipe = Pipeline(path)
    assert pipe.procedure_cost_sharing()["procedures"] == []
    claims = [make_valid(f"CLM-A{i}", procedure_code="99213", billed_amount=200, allowed_amount=100, paid_amount=80) for i in range(30)]
    claims += [make_valid(f"CLM-B{i}", procedure_code="93000", billed_amount=100, allowed_amount=100, paid_amount=100) for i in range(30)]
    claims += [make_valid(f"CLM-C{i}", procedure_code="80053", billed_amount=50, allowed_amount=40, paid_amount=40) for i in range(2)]   # thin
    claims += [make_valid(f"CLM-D{i}", procedure_code="99213", billed_amount=900, allowed_amount=0, paid_amount=0,
                          status="denied", denial_reason="not covered") for i in range(10)]                                          # excluded
    pipe.ingest(claims)
    out = pipe.procedure_cost_sharing()
    assert out["codes_listed"] == 2 and out["codes_below_min"] == 1
    a, b = out["procedures"]
    assert (a["procedure_code"], a["claims"], a["network_discount"], a["member_cost_share"], a["avg_allowed"]) == ("99213", 30, 0.5, 0.2, 100.0)
    assert (b["procedure_code"], b["member_cost_share"], b["network_discount"]) == ("93000", 0.0, 0.0)
    assert cli.main(["costproc"], store=path) == 0
    assert "Benefit design is not modeled" in capsys.readouterr().out


def test_gates_and_run_all_reject_empty_file_but_accept_header_only(tmp_path, capsys):
    from healthdata.pipeline import FIELDNAMES
    from healthdata.quality import run_all

    path = tmp_path / "claims.csv"
    path.write_text("")
    assert cli.main(["gates"], store=path) == 2
    error = json.loads(capsys.readouterr().out)["error"]
    assert "stored CSV header" in error
    assert run_all(path) == [error]
    path.write_text(",".join(FIELDNAMES) + "\n")
    assert cli.main(["gates"], store=path) == 0
    assert run_all(path) == []


def test_roundcheck_detects_id_substitution_even_with_the_correct_count(tmp_path, capsys):
    from healthdata.rounds import BATCH_SIZE, ROUND_LOG_NAME

    path = tmp_path / 'claims.csv'
    logged = 'CLM-61215-B05'
    log = tmp_path / ROUND_LOG_NAME
    log.write_text(json.dumps({'last_batch_at': '2026-12-16T04:06:00+00:00', 'batch': logged}))
    extra = f'{logged}-000000'
    pipe = Pipeline(path)
    pipe.ingest([make_valid(f'{logged}-{i:06d}') for i in range(BATCH_SIZE)])
    before = (path.read_bytes(), log.read_bytes())
    # The correct row count cannot hide ID 0 in place of the final sequence ID.
    assert cli.main(['roundcheck'], store=path) == 2
    bad = json.loads(capsys.readouterr().out)
    assert bad['observed_rows'] == bad['expected_rows'] == BATCH_SIZE
    assert bad['missing_ids'] == [f'{logged}-{BATCH_SIZE:06d}'] and bad['unexpected_ids'] == [extra]
    assert (path.read_bytes(), log.read_bytes()) == before
    path.unlink()
    pipe.ingest([make_valid(f'{logged}-{i:06d}') for i in range(1, BATCH_SIZE + 1)])
    assert cli.main(['roundcheck'], store=path) == 0
    assert json.loads(capsys.readouterr().out)['ok']


def test_roundcheck_rejects_wrong_log_date(tmp_path, capsys):
    from healthdata.rounds import ROUND_LOG_NAME

    path = tmp_path / 'claims.csv'
    log = tmp_path / ROUND_LOG_NAME
    log.write_text(json.dumps({'last_batch_at': '2026-12-16T04:06:00+00:00', 'batch': 'CLM-61216-B01'}))
    assert cli.main(['roundcheck'], store=path) == 2
    assert 'does not match the New York date' in json.loads(capsys.readouterr().out)['error']


def test_roundcheck_flags_stale_log_when_a_later_same_day_batch_already_exists(tmp_path, capsys):
    from healthdata.rounds import BATCH_SIZE, ROUND_LOG_NAME

    path = tmp_path / 'claims.csv'
    batch = 'CLM-61216-B09'
    (tmp_path / ROUND_LOG_NAME).write_text(json.dumps({'last_batch_at': '2026-12-16T12:00:00+00:00', 'batch': batch}))
    Pipeline(path).ingest([make_valid(f'{batch}-{i:06d}') for i in range(1, BATCH_SIZE + 1)] + [
        make_valid('CLM-61216-B08-000001'), make_valid('CLM-61216-B100-000001'),
        make_valid('CLM-61216-B10-000001'), make_valid('CLM-61215-B99-000001'),
    ])
    assert cli.main(['roundcheck'], store=path) == 2
    data = json.loads(capsys.readouterr().out)
    assert data['missing_ids'] == data['unexpected_ids'] == []
    assert data['later_same_day_batches'] == ['CLM-61216-B10', 'CLM-61216-B100']


def test_roundcheck_requires_a_time_even_with_exact_claim_ids(tmp_path, capsys):
    from healthdata.rounds import BATCH_SIZE, ROUND_LOG_NAME

    path = tmp_path / 'claims.csv'
    batch = 'CLM-61216-B01'
    log = tmp_path / ROUND_LOG_NAME
    Pipeline(path).ingest([make_valid(f'{batch}-{i:06d}') for i in range(1, BATCH_SIZE + 1)])
    for stamp in ('2026-12-16', '2026-W51-3X12:00', None):
        log.write_text(json.dumps({'last_batch_at': stamp, 'batch': batch}))
        assert cli.main(['roundcheck'], store=path) == 2
        assert 'invalid round log' in json.loads(capsys.readouterr().out)['error']
    for stamp in ('2026-12-16 09:00', '2026-12-16T14:00:00Z'):
        log.write_text(json.dumps({'last_batch_at': stamp, 'batch': batch}))
        assert cli.main(['roundcheck'], store=path) == 0
        assert json.loads(capsys.readouterr().out)['ok']


def test_service_date_gaps_counts_invalid_rows_and_handles_maximum_date(tmp_path, monkeypatch):
    pipe = Pipeline(tmp_path / "g.csv")
    dates = ["9999-12-29", "9999-12-31", "2026-02-30", "20261201", ""]
    monkeypatch.setattr(pipe, "load_store", lambda: {i: {"service_date": d} for i, d in enumerate(dates)})
    out = pipe.service_date_gaps()
    assert out["claims_without_valid_service_date"] == 3
    assert out["days_with_claims"] == 2 and out["days_without_claims"] == 1
    assert out["gaps"] == [{"start": "9999-12-30", "end": "9999-12-30", "days": 1}]
    assert out["busiest_day"] == {"day": "9999-12-29", "claims": 1}


def test_denial_trend_uses_calendar_spacing_and_ignores_invalid_dates(tmp_path, monkeypatch):
    pipe = Pipeline(tmp_path / 'gap.csv')
    # November to January crosses a year; months after November are 2 and 5 months later.
    # The rate rises 2 percentage points per calendar month in the kept months.
    buckets = [('2025-11-01', 100, 5), ('2025-12-01', 1, 1), ('2026-01-01', 100, 9),
               ('2026-04-01', 100, 15), ('2026-02-30', 100, 100)]
    rows = [{'service_date': month, 'status': 'denied' if i < denials else 'paid'}
            for month, n, denials in buckets for i in range(n)]
    monkeypatch.setattr(pipe, 'load_store', lambda: dict(enumerate(rows)))
    out = pipe.denial_trend_test()
    assert (out['months'], out['claims'], out['first'], out['last']) == (3, 300, '2025-11', '2026-04')
    assert out['slope_pp_per_month'] == 2.0
    assert out['z'] > 0


def test_origin_mix_exclusions_are_disjoint_and_explained(tmp_path, monkeypatch):
    from healthdata import report

    pipe = Pipeline(tmp_path / 'origins.csv')
    dates = [('2026-11-30', 'generated'), ('2026-11-30', 'generated'), ('2026-12-01', 'generated'),
             ('2026-11-30', 'regenerated-2026-11-22'), ('2026-11-31', 'regenerated-2026-11-22')]
    rows = {i: {'service_date': date, 'data_origin': tag, 'status': 'denied'} for i, (date, tag) in enumerate(dates)}
    monkeypatch.setattr(pipe, 'load_store', lambda: rows)
    mix = pipe.origin_mix_by_month(min_claims=2)
    assert [(r['month'], r['claims']) for r in mix['months']] == [('2026-11', 2)]
    assert [mix[k] for k in ('excluded_invalid_service_date', 'excluded_outcome_selected', 'excluded_below_month_volume')] == [1, 1, 1]
    note = '1 with invalid service dates, 1 tagged based on denial outcome, and 1 in months below the volume floor'
    md = report.render_markdown([], [], [], len(rows), origin_mix=mix)
    assert note in md and 'months under 2 claims omitted' in md
    assert 'Excluded claims:' in report.render_markdown([], [], [], len(rows), origin_mix=pipe.origin_mix_by_month())


def test_arrivals_splits_returning_members_at_real_calendar_boundaries(tmp_path, monkeypatch):
    pipe = Pipeline(tmp_path / 'arrivals.csv')
    claims = [('A', '2026-11-30'), ('B', '2026-12-15'), ('B', '2027-01-05'), ('A', '2027-01-06'),
              ('C', '2027-01-07'), ('C', '2026-11-31'), ('D', '20261205'), ('C', '2027-03-07')]
    rows = dict(enumerate({'member_id': member, 'service_date': day} for member, day in claims))
    monkeypatch.setattr(pipe, 'load_store', lambda: dict(reversed(list(rows.items()))))
    out = pipe.member_arrivals_by_month()
    assert out['skipped_rows'] == 2
    results = {r['month']: r for r in out['months']}
    assert results['2027-01']['active_members'] == 3 and results['2027-01']['new_members'] == 1
    assert (results['2027-01']['also_seen_previous_month'], results['2027-01']['returning_after_gap']) == (1, 1)
    # February contains no claims at all, so January is not March's preceding calendar month.
    assert (results['2027-03']['also_seen_previous_month'], results['2027-03']['returning_after_gap']) == (0, 1)
    assert all(r['also_seen_previous_month'] + r['returning_after_gap'] == r['returning_members'] for r in results.values())


def test_claim_concentration_shows_real_tier_size_and_payments_tied_at_cutoff(tmp_path, monkeypatch):
    import pytest

    pipe = Pipeline(tmp_path / 'claims.csv')
    rows = [{'paid_amount': x, 'status': 'paid'} for x in [100, 10, 10, 10, 10, 1, 1]]
    monkeypatch.setattr(pipe, 'load_store', lambda: dict(enumerate(rows)))
    out = pipe.claim_paid_concentration((.01, .5, 1), min_claims=1)
    assert out['tops'][0] == {'top_fraction': .01, 'claims': 1, 'actual_fraction': .142857,
                              'minimum_paid_in_tier': 100, 'cutoff_ties_excluded': 0, 'share_of_paid': .7042}
    middle, full = out['tops'][1:]
    assert (middle['claims'], middle['actual_fraction'], middle['minimum_paid_in_tier'], middle['cutoff_ties_excluded']) == (3, .428571, 10, 2)
    assert full['claims'] == 7 and full['cutoff_ties_excluded'] == 0 and full['share_of_paid'] == 1
    for invalid in (0, 1.01, float('nan'), True, '0.5'):
        with pytest.raises(ValueError, match='top fractions'):
            pipe.claim_paid_concentration((invalid,))
    many = {i: {'paid_amount': 2, 'status': 'paid'} for i in range(100)}
    monkeypatch.setattr(pipe, 'load_store', lambda: many)
    tier, = pipe.claim_paid_concentration((.29,))['tops']
    assert tier['claims'] == 29  # binary floats can turn 100 * .29 into 28.999...


def test_same_day_denominators_are_fixed_and_empty_groups_have_no_rate(tmp_path, monkeypatch):
    pipe = Pipeline(tmp_path / 'days.csv')
    fixtures = [('2026-12-01', 'paid', ''), ('2026-12-01', 'denied', 'duplicate claim'),
                ('20261201', 'denied', 'not covered')]
    monkeypatch.setattr(pipe, 'load_store', lambda: dict(enumerate(
        {'member_id': 'M1', 'service_date': day, 'status': status, 'denial_reason': reason}
        for day, status, reason in fixtures)))
    result = pipe.same_day_claims()
    assert result['skipped_rows'] == 1
    overall = result['all_denials']
    no_dups = result['excluding_duplicate_claim_denials']
    assert (overall['multi_denied'], no_dups['multi_denied']) == (1, 0)
    for view in (overall, no_dups):
        assert (view['single_claims'], view['multi_claims']) == (0, 2)
        assert view['single_rate'] is None and view['p_value'] is None


def test_dupqueue_lists_unpaid_duplicate_denial_keys_only(tmp_path, capsys):
    path = tmp_path / "q.csv"
    dup = dict(status="denied", denial_reason="duplicate claim", paid_amount=0, allowed_amount=0)
    other = dict(status="denied", denial_reason="timely filing exceeded", paid_amount=0, allowed_amount=0)
    Pipeline(path).ingest([
        make_valid("CLM-A2", member_id="M1", **dup), make_valid("CLM-A1", member_id="M1", **other),
        make_valid("CLM-B1", member_id="M2", paid_amount=50), make_valid("CLM-B2", member_id="M2", **dup),
    ])
    assert cli.main(["dupqueue"], store=path) == 0
    out = json.loads(capsys.readouterr().out)
    assert out["count"] == 1 and out["groups"][0]["member_id"] == "M1"
    assert [c["claim_id"] for c in out["groups"][0]["claims"]] == ["CLM-A1", "CLM-A2"]
    assert Pipeline(path).duplicate_leakage()["nothing_paid_groups"] == 1


def test_dupqueue_csv_has_one_row_per_claim(tmp_path, capsys):
    import csv
    import io
    path = tmp_path / "qc.csv"
    d = dict(status="denied", paid_amount=0, allowed_amount=0)
    Pipeline(path).ingest([
        make_valid("CLM-A1", member_id="M1", billed_amount=120, denial_reason="timely filing exceeded", **d),
        make_valid("CLM-A2", member_id="M1", billed_amount=80.5, denial_reason="duplicate claim", **d),
    ])
    assert cli.main(["dupqueue", "--csv"], store=path) == 0
    rows = list(csv.DictReader(io.StringIO(capsys.readouterr().out)))
    assert [(r["group_rank"], r["claim_id"], r["billed_amount"]) for r in rows] == [
        ("1", "CLM-A1", "120.00"), ("1", "CLM-A2", "80.50")]


def test_stop_loss_by_service_year_accumulates_within_each_year(tmp_path):
    from healthdata.pipeline import Pipeline
    from healthdata import report

    pipe = Pipeline(tmp_path / "s.csv")
    spec = [("MBR-0001", "2025-12-30", 800), ("MBR-0001", "2026-01-02", 700), ("MBR-0002", "2026-03-01", 2500),
            ("MBR-0001", "2026-02-01", 600)]
    pipe.ingest([make_valid(f"CLM-9{i:05d}", member_id=m, service_date=d, billed_amount=a + 50,
                            allowed_amount=a + 10, paid_amount=a, status="paid", denial_reason="")
                 for i, (m, d, a) in enumerate(spec)])
    assert pipe.stop_loss_view(1000, min_members=2)["excess_paid"] == 1100 + 1500   # whole store pools both years
    out = pipe.stop_loss_by_service_year((1000.0,), min_members=2)
    y2025, y2026 = out["years"]
    assert y2025["layers"] == [] and y2025["members"] == 1                          # too few members
    assert y2026["layers"][0]["excess_paid"] == 300 + 1500 and y2026["layers"][0]["members_above"] == 2
    assert y2026["months_with_claims"] == 3 and y2026["latest_service_date"] == "2026-03-01"
    assert y2025["paid"] + y2026["paid"] == 4600 and out["claims_without_usable_date"] == 0
    md = report.render_markdown([], [], [], 4, stop_loss_years=out)
    assert "## Stop-loss sensitivity by service year" in md and "not shown (too few members" in md
    assert "| 2026 | 3 | 2026-03-01 | 2 | $1,000 | 2 | $1,800 | 47.4% |" in md


def test_stop_loss_watch_uses_latest_year_and_separates_above_from_approaching(tmp_path, capsys):
    import pytest
    from healthdata import cli, report
    from healthdata.pipeline import Pipeline

    path = tmp_path / "s.csv"
    pipe = Pipeline(path)
    spec = [("MBR-0001", "2025-11-01", 5000), ("MBR-0002", "2026-03-01", 600), ("MBR-0002", "2026-04-01", 500),
            ("MBR-0003", "2026-05-01", 1000), ("MBR-0004", "2026-06-01", 500), ("MBR-0005", "2026-07-01", 499)]
    pipe.ingest([make_valid(f"CLM-8{i:05d}", member_id=m, service_date=d, billed_amount=a + 50,
                            allowed_amount=a + 10, paid_amount=a, status="paid", denial_reason="")
                 for i, (m, d, a) in enumerate(spec)])
    out = pipe.stop_loss_watch(1000, 0.5)
    assert (out["year"], out["above"], out["approaching"]) == (2026, 1, 2)
    assert [(m["member_id"], m["status"], m["remaining_to_attachment"]) for m in out["members"]] == [
        ("MBR-0002", "above", 0), ("MBR-0003", "approaching", 0), ("MBR-0004", "approaching", 500)]
    assert cli.main(["stopwatch", "--attachment", "1000", "--csv"], store=path) == 0
    lines = capsys.readouterr().out.splitlines()
    assert lines[0].startswith("member_id,plan_type,status") and len(lines) == 4
    assert cli.main(["stopwatch", "--attachment", "0"], store=path) == 2
    assert cli.main(["stopwatch", "--share", "1.5"], store=path) == 2
    for bad in (float("nan"), -1.0):
        with pytest.raises(ValueError):
            pipe.stop_loss_watch(bad)
    md = report.render_markdown([], [], [], 6, stop_loss_watches=[out])
    assert "## Stop-loss watch list" in md and "| $1,000 | 1 | 2 |" in md


def test_member_paid_chart_needs_paid_members_and_the_low_share_keeps_them_all(tmp_path):
    from healthdata import report
    from healthdata.pipeline import Pipeline

    pipe = Pipeline(tmp_path / "s.csv")
    spec = [("MBR-0001", 0.01), ("MBR-0002", 60000), ("MBR-0003", 0)]
    pipe.ingest([make_valid(f"CLM-7{i:05d}", member_id=m, service_date="2026-05-01", billed_amount=a + 50,
                            allowed_amount=a + 10, paid_amount=a, status="paid" if a else "denied",
                            denial_reason="" if a else "timely filing exceeded")
                 for i, (m, a) in enumerate(spec)])
    watch = pipe.stop_loss_watch(50000.0, 1e-7)
    assert watch["members_in_year"] == 3
    assert [m["member_id"] for m in watch["members"] if m["paid"] > 0] == ["MBR-0002", "MBR-0001"]
    out = tmp_path / "m.png"
    assert report.plot_member_paid_distribution(watch, out) and out.stat().st_size > 0
    empty = Pipeline(tmp_path / "e.csv").stop_loss_watch(50000.0, 1e-7)
    assert not report.plot_member_paid_distribution(empty, tmp_path / "none.png")


def test_denial_reason_shift_compares_the_two_latest_ended_months(tmp_path):
    from healthdata.pipeline import Pipeline
    from healthdata import report

    pipe = Pipeline(tmp_path / "s.csv")
    # month -> (claims, timely-filing denials); December is the latest stored month, so not ended
    spec = {"2026-10": (20, 2), "2026-11": (25, 10), "2026-12": (3, 3)}
    rows, i = [], 0
    for month, (n, d) in spec.items():
        for k in range(n):
            denied = k < d
            rows.append(make_valid(f"CLM-6{i:05d}", service_date=f"{month}-05", billed_amount=100,
                                   allowed_amount=80, paid_amount=0 if denied else 80,
                                   status="denied" if denied else "paid",
                                   denial_reason="timely filing exceeded" if denied else ""))
            i += 1
    pipe.ingest(rows)
    out = pipe.denial_reason_shift()
    assert (out["previous_month"], out["current_month"]) == ("2026-10", "2026-11")
    (row,) = out["rows"]
    assert (row["previous"], row["current"]) == (2, 10) and round(row["change"], 4) == 0.3
    assert 0 < row["low"] < row["change"] < row["high"] and row["excludes_zero"]
    md = report.render_markdown([], [], [], 48, reason_shift=out)
    assert "## Denial-reason shift" in md and "| 2 (10.00%) | 10 (40.00%) | +30.00 |" in md
    assert Pipeline(tmp_path / "empty.csv").denial_reason_shift() == {"rows": []}


def test_paid_change_bridge_parts_add_up_and_separate_volume_mix_and_rate(tmp_path):
    from healthdata.pipeline import Pipeline
    from healthdata import report

    pipe = Pipeline(tmp_path / "s.csv")
    # (month, procedure, paid); December is the latest stored month, so not ended
    spec = [("2026-10", "99213", 100), ("2026-10", "99213", 100), ("2026-10", "93000", 40), ("2026-10", "93000", 40),
            ("2026-11", "99213", 110), ("2026-11", "99213", 110), ("2026-11", "99213", 110), ("2026-11", "71046", 50),
            ("2026-12", "99213", 999)]
    pipe.ingest([make_valid(f"CLM-5{i:05d}", service_date=f"{m}-05", procedure_code=code, billed_amount=paid + 50,
                            allowed_amount=paid + 10, paid_amount=paid, status="paid", denial_reason="")
                 for i, (m, code, paid) in enumerate(spec)])
    out = pipe.paid_change_bridge()
    assert (out["previous_paid"], out["current_paid"], out["change"]) == (280, 380, 100)
    assert out["volume_effect"] == 0                      # four claims both months
    assert out["mix_effect"] == 70                        # 3x100 + 1x50 at old or new-code prices, less 280
    assert out["paid_per_claim_effect"] == 30             # 99213 up $10 on three claims
    md = report.render_markdown([], [], [], 9, paid_bridge=out)
    assert "## What moved paid dollars" in md and "| Procedure mix | $70 |" in md
    assert Pipeline(tmp_path / "empty.csv").paid_change_bridge() == {}


def test_stop_loss_drivers_splits_paid_by_procedure_for_members_above(tmp_path):
    from healthdata.pipeline import Pipeline
    from healthdata import report

    pipe = Pipeline(tmp_path / "s.csv")
    spec = [("MBR-0001", "27447", 900), ("MBR-0001", "99213", 200), ("MBR-0002", "99213", 300),
            ("MBR-0003", "27447", 100)]
    pipe.ingest([make_valid(f"CLM-4{i:05d}", member_id=m, procedure_code=c, service_date="2026-05-01",
                            billed_amount=a + 50, allowed_amount=a + 10, paid_amount=a, status="paid", denial_reason="")
                 for i, (m, c, a) in enumerate(spec)])
    out = pipe.stop_loss_drivers(1000)
    assert out["members_above"] == 1 and out["paid_above_group"] == 1100
    top, second = out["procedures"]
    assert (top["procedure"], top["paid_above_group"], top["members_above_with_it"]) == ("27447", 900, 1)
    assert round(top["share_above_group"], 4) == round(900 / 1100, 4) and top["share_rest"] == 0.25
    assert second["share_rest"] == 0.75
    md = report.render_markdown([], [], [], 4, stop_loss_drivers=out)
    assert "## What the dollars are for members above the attachment" in md and "| 27447 | $900 |" in md
    assert pipe.stop_loss_drivers(5000)["procedures"] == []


def test_duppaid_marks_whether_an_earlier_claim_on_the_key_paid(tmp_path, capsys):
    import csv
    import io
    path = tmp_path / "dp.csv"
    denied = dict(status="denied", paid_amount=0, allowed_amount=0, denial_reason="timely filing exceeded")
    Pipeline(path).ingest([
        # first denied, second is the key's first payment, third pays again
        make_valid("CLM-A1", member_id="M1", **denied),
        make_valid("CLM-A2", member_id="M1", paid_amount=30),
        make_valid("CLM-A3", member_id="M1", paid_amount=70),
        # caught duplicate and a lone claim stay off the list
        make_valid("CLM-B1", member_id="M2"),
        make_valid("CLM-B2", member_id="M2", **{**denied, "denial_reason": "duplicate claim"}),
        make_valid("CLM-C1", member_id="M3"),
    ])
    assert cli.main(["duppaid"], store=path) == 0
    out = json.loads(capsys.readouterr().out)
    assert [(c["claim_id"], c["earlier_claim_paid"]) for c in out["claims"]] == [("CLM-A3", True), ("CLM-A2", False)]
    assert out["paid_to_review"] == 100.0
    leak = Pipeline(path).duplicate_leakage()
    assert (leak["leaked_claims"], leak["leaked_paid"]) == (out["count"], out["paid_to_review"])
    assert leak["leaked_without_earlier_paid"] == {"claims": 1, "paid": 30.0}
    assert cli.main(["duppaid", "--csv"], store=path) == 0
    rows = list(csv.DictReader(io.StringIO(capsys.readouterr().out)))
    assert [(r["claim_id"], r["paid_amount"], r["first_claim_id"]) for r in rows] == [
        ("CLM-A3", "70.00", "CLM-A1"), ("CLM-A2", "30.00", "CLM-A1")]


def test_duppaid_billed_match_compares_with_earlier_paid_claims_only(tmp_path):
    from healthdata import report

    path = tmp_path / "bm.csv"
    unpaid = dict(status="denied", paid_amount=0, allowed_amount=0, denial_reason="timely filing exceeded")
    Pipeline(path).ingest([
        make_valid("CLM-A1", member_id="M1", billed_amount=200, **unpaid),   # unpaid: never a comparison
        make_valid("CLM-A2", member_id="M1", billed_amount=100),             # first payment
        make_valid("CLM-A3", member_id="M1", billed_amount=200),             # matches only the unpaid claim
        make_valid("CLM-A4", member_id="M1", billed_amount=100),             # matches A2
        make_valid("CLM-A5", member_id="M1", billed_amount=200, diagnosis_code="E11.9"),  # matches A3 billed only
    ])
    got = {c["claim_id"]: c["billed_match"] for c in Pipeline(path).duplicate_paid_queue()}
    assert got == {"CLM-A2": "", "CLM-A3": "different billed", "CLM-A4": "same billed and diagnosis",
                   "CLM-A5": "same billed only"}
    leak = Pipeline(path).duplicate_leakage()
    assert [(m["match"], m["claims"]) for m in leak["leaked_by_billed_match"]] == [
        ("same billed and diagnosis", 1), ("same billed only", 1), ("different billed", 1)]
    md = report.render_markdown([], [], [], 5, dup_leakage=leak)
    assert "| same billed only | 1 |" in md and "does not clear a claim" in md


def test_out_of_pocket_commands_take_custom_amounts_and_reject_bad_ones(tmp_path, capsys):
    path = store(tmp_path)
    assert cli.main(["oopscreen", "--limits", "10,20000"], store=path) == 0
    layers = json.loads(capsys.readouterr().out)["years"][0]["layers"]
    assert [x["limit"] for x in layers] == [10.0, 20000.0] and layers[0]["members_above"] >= 1
    assert cli.main(["oopshift", "--limits", "10", "--attachments", "50"], store=path) == 0
    (row,) = json.loads(capsys.readouterr().out)["rows"]
    assert (row["limit"], row["attachment"]) == (10.0, 50.0)
    assert cli.main(["oopplans", "--limit", "10"], store=path) == 0
    assert json.loads(capsys.readouterr().out)["limit"] == 10.0
    for bad in (["oopscreen", "--limits", "0"], ["oopscreen", "--limits", "abc"], ["oopshift", "--attachments", "nan"],
                ["oopplans", "--limit=-5"]):
        assert cli.main(bad, store=path) == 2
        assert "error" in json.loads(capsys.readouterr().out)


def test_denialqueue_sorts_matches_later_paid_and_rejects_unknown_reason(tmp_path, capsys):
    path = tmp_path / "c.csv"
    denied = dict(status="denied", denial_reason="missing prior authorization", allowed_amount=0, paid_amount=0)
    Pipeline(path).ingest([
        make_valid("CLM-A", billed_amount=200, service_date="2026-10-01", **denied),
        make_valid("CLM-B", billed_amount=900, service_date="2026-11-20", member_id="MBR-0002", **denied),
        make_valid("CLM-C", service_date="2026-10-01"),                      # same day, not later
        make_valid("CLM-D", service_date="2026-10-20"),
        make_valid("CLM-E", service_date="2026-10-09"),                      # earliest later paid
    ])
    assert cli.main(["denialqueue", "--reason", "Missing Prior Authorization"], store=path) == 0
    out = json.loads(capsys.readouterr().out)
    assert [(c["claim_id"], c["later_paid_claim_id"]) for c in out["claims"]] == [("CLM-B", ""), ("CLM-A", "CLM-E")]
    assert (out["count"], out["billed_total"], out["with_later_paid"]) == (2, 1100, 1)
    assert cli.main(["denialqueue", "--limit", "1", "--csv"], store=path) == 0
    lines = capsys.readouterr().out.splitlines()
    assert len(lines) == 2 and lines[1].startswith("CLM-B,") and ",900.00," in lines[1]
    assert cli.main(["denialqueue", "--reason", "nope"], store=path) == 2
    assert "missing prior authorization" in capsys.readouterr().err
    assert cli.main(["denialqueue", "--limit", "-1"], store=path) == 2
