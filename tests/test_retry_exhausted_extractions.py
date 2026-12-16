"""The one-shot that gives exhausted extractions another try after a
parser fix (2026-12-16: bills stored as a package ZIP)."""

import shutil
from pathlib import Path

import pytest
import retry_exhausted_extractions as retry
from conftest import install_digest_day_default

from fapd import config, db, extract

FIXTURE = Path(__file__).resolve().parent / "fixtures" / "bills_zip" / "BILLS-108hconres430eh.zip"
CEILING = config.MAX_PACKAGE_EXTRACT_ATTEMPTS


@pytest.fixture
def conn(tmp_path):
    c = install_digest_day_default(db.connect(tmp_path / "meta.db"))
    yield c
    c.close()


def _add(conn, pid, raw_path, *, collection="BILLS", fmt="zip", attempts=CEILING, pruned=None):
    conn.execute(
        "INSERT INTO packages (package_id, collection, last_modified, first_seen_at,"
        " fetch_status, fetched_at, raw_path, download_format, extract_attempts,"
        " extract_error, raw_pruned_at)"
        " VALUES (?, ?, ?, ?, 'fetched', ?, ?, ?, ?, ?, ?)",
        (pid, collection, "2026-12-03T15:00:00Z", "2026-12-03T15:00:00Z",
         "2026-12-03T16:00:00Z", str(raw_path), fmt, attempts,
         "ParseError('not well-formed (invalid token): line 1, column 2')", pruned),
    )
    conn.commit()


def test_only_exhausted_unpruned_packages_of_the_named_kind_are_listed(conn):
    _add(conn, "BILLS-108hconres430eh", "a.zip")
    _add(conn, "BILLS-119hr1ih", "b.xml", fmt="xml")
    _add(conn, "BILLS-119hr2eh", "c.zip", attempts=CEILING - 1)
    _add(conn, "BILLS-119hr3eh", "d.zip", pruned="2026-12-10T00:00:00Z")
    _add(conn, "FR-1995-01-04", "e.zip", collection="FR")
    listed = [r["package_id"] for r in retry.exhausted(conn, "BILLS", "zip")]
    assert listed == ["BILLS-108hconres430eh"]
    assert {r["package_id"] for r in retry.exhausted(conn, "BILLS")} == {
        "BILLS-108hconres430eh", "BILLS-119hr1ih"}


def test_dry_run_writes_nothing(conn, monkeypatch, capsys):
    _add(conn, "BILLS-108hconres430eh", "a.zip")
    monkeypatch.setattr(retry.db, "connect", lambda: conn)
    assert retry.main(["--collection", "BILLS", "--format", "zip"]) == 0
    assert "would be retried" in capsys.readouterr().out
    assert extract.pending_packages(conn) == []


def test_a_reset_package_is_extracted_by_the_fixed_parser(conn, tmp_path, monkeypatch):
    """End to end: exhausted under the old parser, read under the new one."""
    raw = tmp_path / "BILLS-108hconres430eh.zip"
    shutil.copy(FIXTURE, raw)
    _add(conn, "BILLS-108hconres430eh", raw)
    assert extract.pending_packages(conn) == []

    assert retry.reset(conn, ["BILLS-108hconres430eh"]) == 1
    extract.run(conn, collections=["BILLS"])

    row = conn.execute(
        "SELECT doc_type, char_count FROM extracted_texts WHERE package_id = ?",
        ("BILLS-108hconres430eh",)).fetchone()
    assert row["doc_type"] == "eh" and row["char_count"] > 1500
    state = conn.execute(
        "SELECT extract_attempts, extract_error FROM packages WHERE package_id = ?",
        ("BILLS-108hconres430eh",)).fetchone()
    assert tuple(state) == (0, None)
