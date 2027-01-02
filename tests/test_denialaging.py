import datetime as dt

from healthdata.cli import denial_aging


def claim(day, status="denied", reason="coding error", billed="100"):
    return {"service_date": day, "status": status, "denial_reason": reason, "billed_amount": billed}


def test_bucket_edges_and_exclusions():
    as_of = dt.date(2027, 1, 1)
    days_ago = lambda n: (as_of - dt.timedelta(days=n)).isoformat()
    rows = [claim(days_ago(n)) for n in (0, 30, 31, 90, 91, 180, 181)]
    rows += [claim(days_ago(-1)), claim(days_ago(5), status="paid", reason="")]
    cells = {c["age_days"]: (c["claims"], c["billed"]) for c in denial_aging(rows, as_of)}
    assert cells == {"0-30": (2, 200.0), "31-60": (1, 100.0), "61-90": (1, 100.0), "91-180": (2, 200.0),
                     "over 180": (1, 100.0)}
    assert denial_aging([], as_of) == []
