import datetime as dt

from healthdata.cli import service_year_summary


def claim(member, day, paid="60", status="paid"):
    return {"member_id": member, "service_date": day, "billed_amount": "100", "allowed_amount": "80" if paid != "0" else "0",
            "paid_amount": paid, "status": status}


def test_totals_by_calendar_year_and_open_flag():
    rows = [claim("A", "2025-12-31"), claim("A", "2026-01-01"), claim("B", "2026-03-05", paid="0", status="denied")]
    old, new = service_year_summary(rows, dt.date(2027, 1, 1))
    assert (old["service_year"], old["claims"], old["paid"], old["can_still_gain_claims"]) == (2025, 1, 60.0, False)
    assert (new["claims"], new["members"], new["billed"], new["allowed"], new["paid"]) == (2, 2, 200.0, 80.0, 60.0)
    assert (new["denied_claims"], new["denial_rate"], new["months_with_claims"]) == (1, 0.5, 2)
    assert new["can_still_gain_claims"]
    assert not service_year_summary(rows, dt.date(2027, 6, 1))[1]["can_still_gain_claims"]
