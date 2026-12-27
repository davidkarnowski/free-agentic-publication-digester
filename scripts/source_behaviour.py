"""What sources told us lately: requests to slow down, refusals, holds,
failing feeds and robots.txt changes (GUIDE §4, amended 2026-12-20 and
2026-12-27). Read-only.

    uv run python scripts/source_behaviour.py            # last 48 hours
    uv run python scripts/source_behaviour.py --hours 24

Reads the fetch log the client writes (`config.FETCH_LOG_DB`). Expected
output on a normal day: no events, nothing slowed, nothing held, and no
refusal counts. Anything else is a finding to report first; the response is
never another path, client or identity (the operator rules on a held
source). Exit status 1 when anything is slowed, held or refusing, or a
source failed a poll in the window, so a health check can act on it.
"""

import argparse
import sqlite3
import sys
from urllib.parse import urlsplit

from fapd import config


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--hours", type=int, default=48)
    args = ap.parse_args(argv)
    since = f"-{args.hours} hours"
    con = sqlite3.connect(f"file:{config.FETCH_LOG_DB}?mode=ro", uri=True)
    try:
        try:
            events = con.execute(
                "SELECT ts_utc, kind, host, source_id, status, detail FROM source_events"
                " WHERE ts_utc >= strftime('%Y-%m-%dT%H:%M:%SZ', 'now', ?) ORDER BY id",
                (since,)).fetchall()
            slowed = con.execute(
                "SELECT host, factor, not_before, since FROM host_pace WHERE factor > 1"
                " ORDER BY host").fetchall()
            held = con.execute(
                "SELECT source_id, host, last_status, held_since FROM source_access"
                " WHERE held_since IS NOT NULL ORDER BY source_id").fetchall()
        except sqlite3.OperationalError:
            print("this fetch log predates the 2026-12-20 record; nothing to read")
            events, slowed, held = [], [], []
        try:
            failing = con.execute(
                "SELECT source_id, host, last_status, failures_in_row, failing_since"
                " FROM source_access WHERE failures_in_row > 0 ORDER BY source_id").fetchall()
        except sqlite3.OperationalError:
            print("this fetch log predates the 2026-12-27 record of failing sources")
            failing = []
        refusals = {}
        for url, status in con.execute(
                "SELECT url, status FROM fetch_log WHERE status IN (429, 401, 403, 451)"
                # fetch_log stamps are ISO with a "T"; datetime() writes a
                # space, which sorts before "T" and would count the whole day.
                " AND ts_utc >= strftime('%Y-%m-%dT%H:%M:%S', 'now', ?)", (since,)):
            parts = urlsplit(url)
            if parts.path == "/robots.txt":
                continue  # a few hosts answer robots.txt 403 every day (routine)
            key = (parts.netloc, status)
            refusals[key] = refusals.get(key, 0) + 1
    finally:
        con.close()

    print(f"source events, last {args.hours} h: {len(events)}")
    for ts, kind, host, sid, status, detail in events:
        print(f"  {ts}  {kind:15} {host or '-':28} {sid or '-':24} {status or '-'}  {detail or ''}")
    print(f"hosts slowed now: {len(slowed)}")
    for host, factor, nb, began in slowed:
        print(f"  {host}: x{factor} since {began}, nothing before {nb}")
    print(f"sources held now: {len(held)}")
    for sid, host, status, hs in held:
        print(f"  {sid} ({host}): held since {hs}, last answer {status}")
    print(f"sources failing now: {len(failing)}")
    for sid, host, status, n, began in failing:
        print(f"  {sid} ({host}): {n} failed poll(s) in a row since {began},"
              f" last answer {status or 'none'}")
    print(f"429/401/403/451 answers, last {args.hours} h (robots.txt excluded): "
          f"{sum(refusals.values())}")
    for (host, status), n in sorted(refusals.items()):
        print(f"  {host} {status}: {n}")
    failed = failing or any(kind == "failing" for _, kind, *_ in events)
    return 1 if (slowed or held or refusals or failed) else 0


if __name__ == "__main__":
    sys.exit(main())
