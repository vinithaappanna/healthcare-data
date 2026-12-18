"""End-to-end smoke test of an update round in a temporary project root."""
import csv
import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "daily_update.py"


def load_script():
    spec = importlib.util.spec_from_file_location("daily_update_under_test", SCRIPT)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_two_rounds_add_batches_and_write_full_report(tmp_path, capsys):
    mod = load_script()
    assert mod.main(root=tmp_path) == 0
    assert mod.main(root=tmp_path) == 0
    out = capsys.readouterr().out
    assert "batch B01" in out and "batch B02" in out          # each round adds a new batch
    with (tmp_path / "data" / "claims.csv").open() as fh:
        rows = list(csv.DictReader(fh))
        assert len(rows) == 2 * mod.BATCH_SIZE
    md = (tmp_path / "reports" / "claims_report.md").read_text()
    for section in ("## Monthly financials", "## Data quality gates", "## Cost sharing by plan",
                    "## Paid-amount concentration", "## Procedures behind the top denial reasons"):
        assert section in md
    denied = sum(r["status"] == "denied" for r in rows)
    assert f"denied {denied} overall" in md
    assert "synthetic" in md.lower()
    assert (tmp_path / "reports" / "monthly_financials.png").exists()


def test_corrupted_store_fails_the_round(tmp_path, capsys):
    mod = load_script()
    assert mod.main(root=tmp_path) == 0
    store = tmp_path / "data" / "claims.csv"
    rows = list(csv.DictReader(store.open()))
    fields = list(rows[0])
    rows[0]["paid_amount"] = str(float(rows[0]["allowed_amount"]) + 500)   # paid over allowed
    with store.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    capsys.readouterr()
    assert mod.main(root=tmp_path) == 1
    assert "QUALITY ISSUE" in capsys.readouterr().out
    assert "FAIL" in (tmp_path / "reports" / "claims_report.md").read_text()


def test_report_only_is_repeat_safe_and_adds_no_batch(tmp_path):
    mod = load_script()
    assert mod.main(root=tmp_path) == 0
    store = (tmp_path / "data" / "claims.csv")
    before = store.read_bytes()
    assert mod.main(root=tmp_path, report_only=True) == 0
    assert mod.main(root=tmp_path, report_only=True) == 0
    assert store.read_bytes() == before                      # store untouched
    assert (tmp_path / "reports" / "claims_report.md").exists()


def test_report_only_without_store_fails_cleanly(tmp_path):
    assert load_script().main(root=tmp_path, report_only=True) == 1


def test_guard_turns_a_repeat_run_into_report_only(tmp_path, capsys):
    import datetime as dt
    mod = load_script()
    t0 = dt.datetime(2026, 12, 3, 18, 0)
    assert mod.main(root=tmp_path, min_hours=4, now=t0) == 0
    store = tmp_path / "data" / "claims.csv"
    before = store.read_bytes()
    assert mod.main(root=tmp_path, min_hours=4, now=t0 + dt.timedelta(minutes=30)) == 0     # accidental repeat
    out = capsys.readouterr().out
    assert "GUARD" in out and "report-only" in out and store.read_bytes() == before
    assert out.count("ingested") == 1
    # after the window a real round adds the next batch; force overrides inside it
    assert mod.main(root=tmp_path, min_hours=4, now=t0 + dt.timedelta(hours=5)) == 0
    assert "batch B02" in capsys.readouterr().out
    assert mod.main(root=tmp_path, min_hours=0, now=t0 + dt.timedelta(hours=5, minutes=1)) == 0     # force
    assert "batch B03" in capsys.readouterr().out
    with store.open() as fh:
        assert len(list(csv.DictReader(fh))) == 3 * mod.BATCH_SIZE


def test_guard_handles_missing_or_corrupt_round_logs(tmp_path):
    import datetime as dt
    mod = load_script()
    now = dt.datetime(2026, 12, 3, 20, 0)
    log = tmp_path / "log.json"
    assert mod.recent_batch_age_hours(log, now) is None
    import pytest
    log.write_text("not json")
    with pytest.raises(ValueError, match="round log is unreadable"):
        mod.recent_batch_age_hours(log, now)
    log.write_text('{"last_batch_at": "2026-12-03T18:00:00"}')
    assert mod.recent_batch_age_hours(log, now) == 2.0


def test_cli_applies_guard_by_default_and_force_overrides(tmp_path, capsys):
    import datetime as dt
    mod = load_script()
    t0 = dt.datetime(2026, 12, 3, 20, 0)
    assert mod.cli([], root=tmp_path, now=t0) == 0
    assert mod.cli([], root=tmp_path, now=t0 + dt.timedelta(minutes=10)) == 0      # blocked: report-only
    out = capsys.readouterr().out
    assert out.count("ingested") == 1 and "GUARD" in out
    assert mod.cli(["--force"], root=tmp_path, now=t0 + dt.timedelta(minutes=20)) == 0
    assert "batch B02" in capsys.readouterr().out
    assert mod.cli(["--report-only"], root=tmp_path, now=t0 + dt.timedelta(hours=9)) == 0
    assert "no batch added" in capsys.readouterr().out


def test_batch_clock_handles_offsets_legacy_logs_and_dst(tmp_path):
    import datetime as dt
    mod = load_script()
    log = tmp_path / "log.json"
    # Spring-forward night: 00:30 EST to 04:30 EDT is three elapsed hours.
    log.write_text('{"last_batch_at": "2026-03-08T00:30:00"}')
    now = dt.datetime.fromisoformat("2026-03-08T04:30:00-04:00")
    assert mod.recent_batch_age_hours(log, now) == 3.0
    log.write_text('{"last_batch_at": "2026-03-08T05:30:00+00:00"}')
    assert mod.recent_batch_age_hours(log, now) == 3.0


def test_new_round_writes_utc_and_uses_new_york_batch_date(tmp_path):
    import datetime as dt
    import json
    mod = load_script()
    stamp = dt.datetime.fromisoformat("2026-12-12T02:30:00+00:00")
    assert mod.main(root=tmp_path, now=stamp) == 0
    log = json.loads((tmp_path / "data" / "round_log.json").read_text())
    assert log == {"last_batch_at": stamp.isoformat(), "batch": "CLM-61211-B01"}


def test_daily_report_and_exit_status_use_the_same_check_results(tmp_path, capsys, monkeypatch):
    mod = load_script()
    calls = {"gates": 0, "reconciliation": 0}

    def gates(rows, *, as_of):
        assert as_of.isoformat() == "2026-12-11"
        assert len(rows) == mod.BATCH_SIZE
        calls["gates"] += 1
        return [("test gate", ["synthetic fixture failure"])]

    def reconcile(_):
        calls["reconciliation"] += 1
        return [{"check": "test check", "view": 1, "store": 2, "ok": False}]

    monkeypatch.setattr(mod, "run_checks", gates)
    monkeypatch.setattr(mod.Pipeline, "reconcile", reconcile)
    assert mod.main(root=tmp_path, now=mod.dt.datetime.fromisoformat("2026-12-12T02:30:00+00:00")) == 1
    assert calls == {"gates": 1, "reconciliation": 1}
    out = capsys.readouterr().out
    assert "QUALITY ISSUE: test gate: synthetic fixture failure" in out
    assert "QUALITY ISSUE: reconciliation: test check view 1 != store 2" in out
    md = (tmp_path / "reports" / "claims_report.md").read_text()
    assert "| test gate | 1 | FAIL |" in md
    assert "| test check | 1 | 2 | **NO** |" in md


def test_cli_rejects_typos_and_conflicting_modes_before_writes(tmp_path, capsys):
    import pytest
    mod = load_script()
    for args in (["--report-onl"], ["--unknown"], ["--force", "--report-only"]):
        with pytest.raises(SystemExit) as err:
            mod.cli(args, root=tmp_path)
        assert err.value.code == 2
        assert not (tmp_path / "data").exists()
        assert not (tmp_path / "reports").exists()
    with pytest.raises(SystemExit) as err:
        mod.cli(["--help"], root=tmp_path)
    assert err.value.code == 0
    assert "--report-only" in capsys.readouterr().out
    assert not (tmp_path / "data").exists()


def test_partial_synthetic_batch_fails_even_if_store_checks_pass(tmp_path, capsys, monkeypatch):
    mod = load_script()
    original = mod.ClaimGenerator.claims

    def partial(generator, *args, **kwargs):
        rows = original(generator, *args, **kwargs)
        rows[-1]["status"] = "invalid"
        rows[-2] = rows[0].copy()
        return rows

    assert mod.main(root=tmp_path) == 0
    data = tmp_path / "data"
    before = {p.name: p.read_bytes() for p in data.iterdir()}
    capsys.readouterr()
    with monkeypatch.context() as patch:
        patch.setattr(mod.ClaimGenerator, "claims", partial)
        assert mod.main(root=tmp_path) == 1
    assert {p.name: p.read_bytes() for p in data.iterdir()} == before
    assert "accepted 58 of 60 expected claims (1 rejected, 1 duplicate ids); batch not written" in capsys.readouterr().out
    md = (tmp_path / "reports" / "claims_report.md").read_text()
    assert "| batch completeness | 1 | FAIL |" in md
    assert "Every view accounts for the whole store" in md

    assert mod.main(root=tmp_path) == 0
    assert "batch B02" in capsys.readouterr().out


def test_update_refuses_duplicate_stored_rows_without_rewriting_files(tmp_path, capsys):
    mod = load_script()
    assert mod.main(root=tmp_path) == 0
    data = tmp_path / "data"
    store = data / "claims.csv"
    with store.open("ab") as file:
        file.write(store.read_bytes().splitlines(keepends=True)[1])
    watched = (store, data / "round_log.json", tmp_path / "reports" / "claims_report.md")
    before = [p.read_bytes() for p in watched]
    capsys.readouterr()
    assert mod.main(root=tmp_path) == 1
    assert mod.main(root=tmp_path, report_only=True) == 1
    assert "QUALITY ISSUE: duplicate claim id in stored CSV" in capsys.readouterr().out
    assert [p.read_bytes() for p in watched] == before
    assert any("duplicate claim id" in issue for _, issues in mod.run_checks(mod.load_rows(store)) for issue in issues)


def test_update_refuses_structurally_invalid_csv_before_writing(tmp_path, capsys):
    mod = load_script()
    assert mod.main(root=tmp_path) == 0
    data = tmp_path / "data"
    store = data / "claims.csv"
    valid = store.read_bytes()
    log = data / "round_log.json"
    report = tmp_path / "reports" / "claims_report.md"
    unchanged = log.read_bytes(), report.read_bytes()
    for broken, message in (
        (b"", "header must contain"),
        (valid.replace(b"data_origin\r\n", b"status\r\n", 1), "header must contain"),
        (valid + b"too,few\r\n", "wrong number of fields"),
        (valid + b'"unterminated', "could not be parsed"),
    ):
        store.write_bytes(broken)
        assert mod.main(root=tmp_path) == 1
        assert mod.main(root=tmp_path, report_only=True) == 1
        assert message in capsys.readouterr().out
        assert store.read_bytes() == broken
        assert (log.read_bytes(), report.read_bytes()) == unchanged


def test_failed_round_log_swap_preserves_previous_log_and_report(tmp_path, capsys, monkeypatch):
    import datetime as dt

    mod = load_script()
    t0 = dt.datetime(2026, 12, 16, 4, 10)
    assert mod.main(root=tmp_path, now=t0) == 0
    log = tmp_path / 'data' / 'round_log.json'
    store = log.with_name('claims.csv')
    report = tmp_path / 'reports' / 'claims_report.md'
    before = (log.read_bytes(), report.read_bytes())
    replace = Path.replace

    def fail_log_swap(self, target):
        if target == log:
            assert self.read_text().endswith('\n')
            raise OSError('test log replacement failure')
        return replace(self, target)

    monkeypatch.setattr(Path, 'replace', fail_log_swap)
    capsys.readouterr()
    assert mod.main(root=tmp_path, now=t0 + dt.timedelta(hours=5)) == 1
    assert (log.read_bytes(), report.read_bytes()) == before
    assert set(log.parent.iterdir()) == {log, store}
    assert len(mod.Pipeline(store).load_store()) == 2 * mod.BATCH_SIZE
    assert 'CLM-61216-B02 is in the store, but the round log could not be updated' in capsys.readouterr().out


def test_future_log_blocks_normal_and_forced_ingest_without_touching_outputs(tmp_path, capsys):
    import datetime as dt

    mod = load_script()
    t0 = dt.datetime.fromisoformat('2026-12-16T15:00:00+00:00')
    early = dt.datetime.fromisoformat('2026-12-16T09:59:00-05:00')
    assert mod.cli([], root=tmp_path, now=t0) == 0
    data = tmp_path / 'data'
    files = (data / 'claims.csv', data / 'round_log.json', tmp_path / 'reports' / 'claims_report.md')
    before = [p.read_bytes() for p in files]
    capsys.readouterr()
    for args in ([], ['--force']):
        assert mod.cli(args, root=tmp_path, now=early) == 1
        assert 'last logged batch is in the future' in capsys.readouterr().out
        assert [p.read_bytes() for p in files] == before
    assert mod.cli(['--report-only'], root=tmp_path, now=early) == 0
    assert [p.read_bytes() for p in files[:2]] == before[:2]


def test_corrupt_existing_round_log_blocks_ingest_but_not_report_only(tmp_path, capsys):
    import datetime as dt

    mod = load_script()
    t0 = dt.datetime(2026, 12, 16, 14, 0)
    assert mod.cli([], root=tmp_path, now=t0) == 0
    data = tmp_path / 'data'
    log = data / 'round_log.json'
    store = data / 'claims.csv'
    report = tmp_path / 'reports' / 'claims_report.md'
    later = t0 + dt.timedelta(hours=5)
    before = (store.read_bytes(), report.read_bytes())
    capsys.readouterr()
    for bad in ('not json', '{}', '{"last_batch_at":"2026-12-16"}',
                '{"last_batch_at":"2026-W51-3X12:00"}'):
        log.write_text(bad)
        assert mod.cli([], root=tmp_path, now=later) == 1
        assert mod.cli(['--force'], root=tmp_path, now=later) == 1
        assert 'round log is unreadable or lacks a valid' in capsys.readouterr().out
        assert (store.read_bytes(), report.read_bytes()) == before
        assert log.read_text() == bad
    assert mod.cli(['--report-only'], root=tmp_path, now=later) == 0
    assert store.read_bytes() == before[0] and log.read_text() == bad
