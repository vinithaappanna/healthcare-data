from healthdata.cli import frequent_ed_members


def visit(member, day, code="99285", status="paid"):
    return {"member_id": member, "service_date": day, "procedure_code": code, "status": status}


def test_window_counts_distinct_dates_of_code_99285_only():
    rows = [visit("A", "2026-01-01"), visit("A", "2026-01-01"), visit("A", "2026-06-01", status="denied"),
            visit("A", "2026-12-31"), visit("A", "2027-01-01"), visit("A", "2026-03-01", code="99213"),
            visit("B", "2026-01-01"), visit("B", "2026-02-01")]
    assert frequent_ed_members(rows) == [{"member_id": "A", "visit_dates_in_window": 3, "window_first": "2026-06-01",
                                          "window_last": "2027-01-01", "visit_dates_in_store": 4}]
    assert frequent_ed_members(rows, minimum=4) == []
    assert [m["member_id"] for m in frequent_ed_members(rows, minimum=2, days=2)] == ["A"]
    assert [m["member_id"] for m in frequent_ed_members(rows, minimum=2, days=32)] == ["A", "B"]
    assert [m["member_id"] for m in frequent_ed_members(rows, minimum=2, days=1)] == []
