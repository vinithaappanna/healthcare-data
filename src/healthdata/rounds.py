"""Read-only integrity check for the batch named in the synthetic round log."""
from __future__ import annotations

import datetime as dt
import json
import re
from pathlib import Path
from tempfile import NamedTemporaryFile
from zoneinfo import ZoneInfo

from .pipeline import InvalidStoredClaims, Pipeline

BATCH_SIZE = 60
ROUND_TZ = ZoneInfo('America/New_York')
ROUND_LOG_NAME = 'round_log.json'


def day_prefix(day: dt.date) -> str:
    return f'CLM-{int(day.strftime("%Y%m%d")) % 100000:05d}'



def write_round_log(path: Path, stamp: dt.datetime, batch: str) -> None:
    """Replace the log only after the new JSON record has been written and closed."""
    payload = json.dumps({'last_batch_at': stamp.isoformat(timespec='seconds'), 'batch': batch}) + '\n'
    temp = None
    try:
        with NamedTemporaryFile(mode='w', encoding='utf-8', delete=False,
                                dir=path.parent, prefix=f'.{path.name}-') as fh:
            temp = Path(fh.name)
            fh.write(payload)
        temp.replace(path)
    finally:
        if temp is not None:
            temp.unlink(missing_ok=True)


def audit_logged_batch(store: Path) -> dict:
    """Check the log timestamp and exact batch IDs. Do not rewrite either file."""
    try:
        data = json.loads((store.parent / ROUND_LOG_NAME).read_text(encoding='utf-8'))
        stamp = dt.datetime.fromisoformat(data['last_batch_at'])
        batch = data['batch']
        if not isinstance(batch, str):
            raise TypeError
    except FileNotFoundError:
        return {'ok': False, 'error': 'round log not found'}
    except (OSError, UnicodeError, KeyError, ValueError, TypeError):
        return {'ok': False, 'error': 'invalid round log or missing timestamp and batch ID'}
    # Old round logs stored offset-free New York wall time.
    local = stamp.astimezone(ROUND_TZ) if stamp.tzinfo else stamp.replace(tzinfo=ROUND_TZ)
    if not re.fullmatch(r'CLM-[0-9]{5}-B(?:0[1-9]|[1-9][0-9]+)', batch):
        return {'ok': False, 'error': 'invalid batch ID in round log'}
    if batch.rsplit('-', 1)[0] != day_prefix(local.date()):
        return {'ok': False, 'error': 'logged batch ID does not match the New York date of the timestamp'}
    if not store.is_file():
        return {'ok': False, 'error': 'claims store not found'}
    try:
        observed = {claim_id for claim_id in Pipeline(store).load_store() if claim_id.startswith(batch + '-')}
    except (OSError, InvalidStoredClaims) as exc:
        return {'ok': False, 'error': str(exc)}
    expected = {f'{batch}-{i:06d}' for i in range(1, BATCH_SIZE + 1)}
    return {'ok': observed == expected, 'batch': batch, 'logged_at': stamp.isoformat(),
            'expected_rows': len(expected), 'observed_rows': len(observed),
            'missing_ids': sorted(expected - observed), 'unexpected_ids': sorted(observed - expected)}
