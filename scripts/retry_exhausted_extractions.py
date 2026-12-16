"""One-shot: give packages that ran out of extraction attempts another try.

A package whose raw file could not be parsed stops being pending once
`packages.extract_attempts` reaches `config.MAX_PACKAGE_EXTRACT_ATTEMPTS`,
and neither a later parser fix nor an `EXTRACTOR_VERSION` bump brings it
back (docs/agents/corpus.md). After a parser fix, this script clears the
counter for the packages the fix covers, so the next extraction pass reads
them. It fetches nothing and parses nothing itself.

Written for the 2026-12-16 fix: bills stored as a package ZIP were handed
to the XML parser and failed five times each.

It never touches a package whose raw file was pruned (GUIDE §5: re-fetching
is a budgeted operator action). Re-extracted text for a day already
published changes no frozen digest; the analyze layer works only on the
current publication day and the one before it (GUIDE §6 r13).

Dry run by default.

Usage:
  uv run python scripts/retry_exhausted_extractions.py --collection BILLS --format zip
  uv run python scripts/retry_exhausted_extractions.py --collection BILLS --format zip --apply
"""

import argparse
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))

from fapd import config, db


def exhausted(conn, collection, fmt=None):
    """Packages of one collection at the extraction ceiling, raw file kept."""
    sql = (
        "SELECT package_id, digest_day, download_format, extract_error FROM packages"
        " WHERE collection = ? AND fetch_status = 'fetched'"
        " AND extract_attempts >= ? AND raw_pruned_at IS NULL"
    )
    params = [collection, config.MAX_PACKAGE_EXTRACT_ATTEMPTS]
    if fmt:
        sql += " AND download_format = ?"
        params.append(fmt)
    return conn.execute(sql + " ORDER BY digest_day, package_id", params).fetchall()


def reset(conn, package_ids):
    """Clear the attempt counter. The last error text stays until a parse
    succeeds or fails again, so the record of why it stopped is not lost."""
    conn.executemany(
        "UPDATE packages SET extract_attempts = 0 WHERE package_id = ?",
        [(p,) for p in package_ids],
    )
    conn.commit()
    return len(package_ids)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--collection", required=True, help="e.g. BILLS")
    ap.add_argument("--format", dest="fmt", help="only this download_format, e.g. zip")
    ap.add_argument("--apply", action="store_true", help="write (default: list only)")
    args = ap.parse_args(argv)

    conn = db.connect()
    rows = exhausted(conn, args.collection, args.fmt)
    for r in rows:
        print(f"{r['package_id']}  day {r['digest_day']}  {r['download_format']}"
              f"  {(r['extract_error'] or '')[:70]}")
    if not args.apply:
        print(f"{len(rows)} package(s) would be retried (dry run; --apply to write)")
        return 0
    print(f"{reset(conn, [r['package_id'] for r in rows])} package(s) queued for extraction")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
