"""A source's request to slow down is obeyed at once, and its changes are
reported (GUIDE §4, amended 2026-12-20).

The incident these pin: NIH's news-release feed answered 429 on 2026-12-15
and 2026-12-17, when the client retried in place four times in 30 seconds;
from 2026-12-18 every poll was refused with 403, and the host's collector
row read 0 errors throughout. No network: sessions are faked and every
database goes to a tmp path."""

import contextlib
import datetime as dt
import json
import types

import pytest
import requests

from fapd import agencies, collect, config, db, insight
from fapd.client import AgencyClient, GovinfoClient, RetryLaterError, SlowDownError


class Resp:
    def __init__(self, status=200, headers=None, body=b""):
        self.status_code = status
        self.headers = headers or {}
        self.content = body

    @property
    def text(self):
        return self.content.decode("utf-8", errors="replace")

    def raise_for_status(self):
        if self.status_code >= 400:
            raise requests.HTTPError(f"HTTP {self.status_code}", response=self)


class Routes:
    """A session that answers by URL; a list answers in turn, then repeats
    its last entry."""

    def __init__(self, routes):
        self.routes = {k: (v if isinstance(v, list) else [v]) for k, v in routes.items()}
        self.calls = []

    def get(self, url, params=None, headers=None, timeout=None):
        self.calls.append(url)
        answers = self.routes[url]
        return answers.pop(0) if len(answers) > 1 else answers[0]

    def close(self):
        pass


ALLOW = Resp(200, body=b"User-agent: *\nAllow: /\n")
FEED = "https://news.example.gov/feed.xml"
ROBOTS = "https://news.example.gov/robots.txt"
RSS = (b'<?xml version="1.0"?><rss version="2.0"><channel><title>t</title>'
       b"</channel></rss>")


@pytest.fixture(autouse=True)
def _notices(tmp_path, monkeypatch):
    folder = tmp_path / "notices"
    folder.mkdir()
    monkeypatch.setattr(config, "NOTICE_DIR", str(folder))
    monkeypatch.setenv("GOVINFO_API_KEY", "TESTKEY-abc123")
    return folder


def notices_written(folder):
    return sorted(json.loads(p.read_text())["event"] for p in folder.glob("*.json"))


def agency(tmp_path, session, cls=AgencyClient):
    return cls(db_path=tmp_path / "fetch_log.db", session=session,
               sleep=lambda s: None, monotonic=lambda: 0.0)


def pace_row(client, host="news.example.gov"):
    return client.host_pace(host)


def events(client):
    return [r[0] for r in client._db.execute(
        "SELECT kind FROM source_events ORDER BY id")]


# -- a 429 is never retried in place -----------------------------------------


def test_a_429_is_asked_once_and_slows_the_whole_host(tmp_path, _notices):
    session = Routes({ROBOTS: ALLOW, FEED: Resp(429)})
    client = agency(tmp_path, session)
    with pytest.raises(SlowDownError) as exc:
        client.get(FEED)
    assert session.calls.count(FEED) == 1          # no in-place retry
    assert exc.value.status == 429 and exc.value.requested
    pace = pace_row(client)
    assert pace["factor"] == 2
    expected = dt.datetime.now(dt.UTC) + dt.timedelta(minutes=2 * config.AGENCY_POLL_INTERVAL_MIN)
    got = dt.datetime.fromisoformat(pace["not_before"])
    assert abs((got - expected).total_seconds()) < 60
    assert events(client) == ["slowdown"]
    assert notices_written(_notices) == ["source.slowdown"]


def test_nothing_more_goes_to_a_slowed_host_from_any_client(tmp_path):
    session = Routes({ROBOTS: ALLOW, FEED: Resp(429),
                      "https://news.example.gov/other": Resp(200)})
    with pytest.raises(SlowDownError):
        agency(tmp_path, session).get(FEED)
    before = len(session.calls)
    # A new client, as the next cycle or another process would build.
    with pytest.raises(SlowDownError) as exc:
        agency(tmp_path, session).get("https://news.example.gov/other")
    assert exc.value.requested is False
    assert len(session.calls) == before             # not one request


def test_a_retry_after_longer_than_the_doubled_interval_is_honored(tmp_path):
    session = Routes({ROBOTS: ALLOW, FEED: Resp(429, {"Retry-After": "86400"})})
    client = agency(tmp_path, session)
    with pytest.raises(SlowDownError):
        client.get(FEED)
    got = dt.datetime.fromisoformat(pace_row(client)["not_before"])
    assert got - dt.datetime.now(dt.UTC) > dt.timedelta(hours=23, minutes=58)


def test_each_further_signal_doubles_up_to_a_day_and_notifies_once(tmp_path, _notices):
    client = agency(tmp_path, Routes({ROBOTS: ALLOW}))
    for _ in range(8):
        client._slowed_down("news.example.gov", Resp(429), FEED)
    assert pace_row(client)["factor"] == 24 * 60 // config.AGENCY_POLL_INTERVAL_MIN
    assert events(client).count("slowdown") == 8
    assert notices_written(_notices) == ["source.slowdown"]


def test_three_clean_polls_halve_and_the_return_is_reported(tmp_path, _notices):
    client = agency(tmp_path, Routes({ROBOTS: ALLOW}))
    client._slowed_down("news.example.gov", Resp(429), FEED)
    client._slowed_down("news.example.gov", Resp(429), FEED)
    assert pace_row(client)["factor"] == 4
    for _ in range(3):
        client.record_clean_poll("news.example.gov")
    assert pace_row(client)["factor"] == 2
    for _ in range(2):
        client.record_clean_poll("news.example.gov")
    assert pace_row(client)["factor"] == 2
    client.record_clean_poll("news.example.gov")
    pace = pace_row(client)
    assert pace["factor"] == 1 and pace["not_before"] is None
    assert events(client)[-1] == "recovered"
    assert notices_written(_notices) == ["source.recovered", "source.slowdown"]


def test_an_agency_503_with_retry_after_is_a_slow_down(tmp_path):
    session = Routes({ROBOTS: ALLOW, FEED: Resp(503, {"Retry-After": "30"})})
    client = agency(tmp_path, session)
    with pytest.raises(SlowDownError):
        client.get(FEED)
    assert session.calls.count(FEED) == 1


def test_an_agency_503_without_retry_after_keeps_its_backoff(tmp_path):
    session = Routes({ROBOTS: ALLOW, FEED: [Resp(503), Resp(200, body=RSS)]})
    assert agency(tmp_path, session).get(FEED).status_code == 200
    assert session.calls.count(FEED) == 2


def test_govinfo_not_ready_keeps_its_set_aside_but_a_429_stops(tmp_path):
    url = "https://api.govinfo.gov/packages/X/xml"
    session = Routes({url: Resp(503, {"Retry-After": "30"})})
    gov = GovinfoClient(db_path=tmp_path / "fetch_log.db", session=session,
                        sleep=lambda s: None, monotonic=lambda: 0.0)
    with pytest.raises(RetryLaterError):
        gov.get(url, defer_retry=True)
    session.routes[url] = [Resp(429)]
    with pytest.raises(SlowDownError):
        gov.get(url, defer_retry=True)
    assert gov.host_pace("api.govinfo.gov")["factor"] == 2


# -- a new refusal holds its source ------------------------------------------


def test_two_refusals_in_a_row_hold_the_source_and_one_ok_releases_it(tmp_path, _notices):
    client = agency(tmp_path, Routes({}))
    client.record_source_answer("nih-news", "www.nih.gov", 200)
    client.record_source_answer("nih-news", "www.nih.gov", 403)
    assert client.source_due("nih-news") == (True, None)
    assert notices_written(_notices) == ["source.refused"]
    client.record_source_answer("nih-news", "www.nih.gov", 403)
    due, held = client.source_due("nih-news")
    assert not due and held
    client.record_source_answer("nih-news", "www.nih.gov", 403)   # no new notice
    assert notices_written(_notices) == ["source.held", "source.refused"]
    client.record_source_answer("nih-news", "www.nih.gov", 200)
    assert client.source_due("nih-news") == (True, None)
    assert events(client) == ["refused", "held", "recovered"]


def test_a_held_source_is_due_again_after_a_day(tmp_path):
    client = agency(tmp_path, Routes({}))
    for _ in range(2):
        client.record_source_answer("s", "h", 403)
    old = (dt.datetime.now(dt.UTC) - dt.timedelta(hours=25)).strftime("%Y-%m-%dT%H:%M:%SZ")
    client._db.execute("UPDATE source_access SET last_try_at = ?", (old,))
    assert client.source_due("s")[0] is True


def test_a_404_or_a_network_failure_is_not_a_refusal(tmp_path, _notices):
    client = agency(tmp_path, Routes({}))
    for status in (404, None, 500):
        client.record_source_answer("s", "h", status)
    assert client.source_due("s") == (True, None)
    # Not a refusal and not a hold; since 2026-12-27 it is reported as failing.
    assert notices_written(_notices) == ["source.failing"]


# -- robots.txt changes are reported -----------------------------------------


def _expire_robots(client):
    client._db.execute("UPDATE robots_cache SET fetched_at = 0")
    client._db.commit()
    client._robots.clear()


def test_a_robots_txt_that_starts_refusing_is_reported(tmp_path, _notices):
    session = Routes({ROBOTS: [ALLOW, Resp(403)], FEED: Resp(200, body=RSS)})
    client = agency(tmp_path, session)
    client.get(FEED)
    assert events(client) == []                     # first sight is no change
    _expire_robots(client)
    client.get(FEED)
    assert events(client) == ["robots_changed"]
    assert notices_written(_notices) == ["source.robots_changed"]


def test_a_comment_only_change_is_not_a_change(tmp_path):
    session = Routes({ROBOTS: [Resp(200, body=b"# built 1\nUser-agent: *\nAllow: /\n"),
                               Resp(200, body=b"# built 2\nUser-agent: *\nAllow: /\n")],
                      FEED: Resp(200, body=RSS)})
    client = agency(tmp_path, session)
    client.get(FEED)
    _expire_robots(client)
    client.get(FEED)
    assert events(client) == []


# -- the poll and the host worker ---------------------------------------------


ENTRY = {"id": "test-news", "type": "rss", "urls": {"feed": FEED}, "status": "active"}


def host_worker(tmp_path, session):
    path = tmp_path / "meta.db"
    db.connect(path).close()
    sup = types.SimpleNamespace(
        agency_factory=lambda: agency(tmp_path, session),
        wayback_factory=lambda: contextlib.nullcontext(None),
        conn_factory=lambda: db.connect(path),
        agency_requests_today=lambda: 0,
        host_pace_reader=lambda host: {"factor": 1, "not_before": None},
    )
    return collect.AgencyHostWorker(sup, "news.example.gov", [ENTRY], 60), path


def host_row(path):
    with contextlib.closing(db.connect(path)) as conn:
        return conn.execute("SELECT consecutive_errors, last_result FROM collector_state"
                            " WHERE worker = 'host:news.example.gov'").fetchone()


def test_a_refusing_host_never_reads_clean(tmp_path):
    worker, path = host_worker(tmp_path, Routes({ROBOTS: ALLOW, FEED: Resp(403)}))
    for n in (1, 2):
        worker.run_cycle()
        row = host_row(path)
        assert row["consecutive_errors"] == n
    assert "test-news" in row["last_result"]


def test_a_held_source_is_not_asked_again_the_same_day(tmp_path):
    session = Routes({ROBOTS: ALLOW, FEED: Resp(403)})
    worker, _ = host_worker(tmp_path, session)
    for _ in range(4):
        worker.run_cycle()
    assert session.calls.count(FEED) == 2           # refused, refused, then held


def test_a_slow_down_ends_the_cycle_and_fails_it(tmp_path):
    worker, path = host_worker(tmp_path, Routes({ROBOTS: ALLOW, FEED: Resp(429)}))
    stats = worker.run_cycle()
    assert "asked us to slow down" in stats["degraded"]
    assert host_row(path)["consecutive_errors"] == 1


def test_poll_source_records_a_normal_answer(tmp_path):
    client = agency(tmp_path, Routes({ROBOTS: ALLOW, FEED: Resp(200, body=RSS)}))
    with contextlib.closing(db.connect(tmp_path / "meta.db")) as conn:
        agencies.poll_source(client, None, conn, ENTRY)
    row = client._db.execute("SELECT last_status, last_ok_at FROM source_access").fetchone()
    assert row[0] == 200 and row[1]


def test_the_wait_honors_the_recorded_not_before():
    later = (dt.datetime.now(dt.UTC) + dt.timedelta(hours=3)).strftime("%Y-%m-%dT%H:%M:%SZ")
    assert collect._seconds_until(later) > 3 * 3600 - 5
    assert collect._seconds_until(None) == 0.0


# -- the nightly report opens with what changed --------------------------------


def test_the_report_opens_with_source_behaviour():
    m = {"digest_date": "2026-12-19", "window_start_utc": "a", "window_end_utc": "b",
         "requests": [], "source_events": [], "hosts_slowed": [], "sources_held": [],
         "coverage": [], "collectors": [], "llm": {"total_in": 0, "total_out": 0}}
    empty = "\n".join(insight.render_source_behaviour(m))
    assert "None — no host asked us to slow down" in empty
    m["source_events"] = [{"ts_utc": "2026-12-17T02:35:55Z", "kind": "slowdown",
                           "host": "www.nih.gov", "source_id": None, "status": 429,
                           "detail": "no Retry-After; interval x2"}]
    m["sources_held"] = [{"source_id": "nih-news", "host": "www.nih.gov",
                          "last_status": 403, "held_since": "2026-12-18T04:05:00Z"}]
    text = "\n".join(insight.render_source_behaviour(m))
    assert "| slowdown | www.nih.gov |" in text
    assert "nih-news (www.nih.gov): held since" in text


def test_the_health_script_reads_the_record_and_exits_1_on_a_finding(tmp_path, capsys):
    import importlib.util

    spec = importlib.util.spec_from_file_location(
        "source_behaviour", config.PROJECT_ROOT / "scripts" / "source_behaviour.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    client = agency(tmp_path, Routes({}))
    original = config.FETCH_LOG_DB
    config.FETCH_LOG_DB = tmp_path / "fetch_log.db"
    try:
        assert mod.main([]) == 0
        for _ in range(2):
            client.record_source_answer("nih-news", "www.nih.gov", 403)
        assert mod.main([]) == 1
    finally:
        config.FETCH_LOG_DB = original
    out = capsys.readouterr().out
    assert "nih-news (www.nih.gov): held since" in out


def test_one_refused_source_does_not_mark_its_host_siblings_degraded(tmp_path):
    other = {"id": "test-other", "type": "rss", "status": "active",
             "urls": {"feed": "https://news.example.gov/other.xml"}}
    session = Routes({ROBOTS: ALLOW, FEED: Resp(403),
                      "https://news.example.gov/other.xml": Resp(200, body=RSS)})
    worker, path = host_worker(tmp_path, session)
    worker.entries = [ENTRY, other]
    stats = worker.run_cycle()
    assert "degraded" not in stats and stats["refusals"] == ["test-news refused (HTTP 403)"]
    assert host_row(path)["consecutive_errors"] == 0


def test_the_health_script_window_does_not_count_the_whole_day(tmp_path):
    """Regression (2026-12-20): `datetime('now', ...)` writes a space where
    fetch_log stamps have a "T", so every row of the current day compared
    as inside a 3-hour window."""
    import importlib.util

    spec = importlib.util.spec_from_file_location(
        "source_behaviour", config.PROJECT_ROOT / "scripts" / "source_behaviour.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    client = agency(tmp_path, Routes({}))
    old = (dt.datetime.now(dt.UTC) - dt.timedelta(hours=5)).isoformat(timespec="milliseconds")
    client._db.execute("INSERT INTO fetch_log (ts_utc, url, status, bytes, attempt, client)"
                       " VALUES (?, ?, 403, 0, 1, 'agency')", (old, FEED))
    client._db.commit()
    original = config.FETCH_LOG_DB
    config.FETCH_LOG_DB = tmp_path / "fetch_log.db"
    try:
        assert mod.main(["--hours", "3"]) == 0
        assert mod.main(["--hours", "6"]) == 1
    finally:
        config.FETCH_LOG_DB = original


# -- a source that cannot be read (GUIDE §4, amended 2026-12-27) ---------------
# NOAA's feed answered 504 and 500 on 2026-12-27: five tries a poll, every
# hour, beside a host row that read 0 errors.


@pytest.mark.parametrize("bad", [Resp(504), Resp(404), Resp(200, body=b"<html>oops</html>")])
def test_a_source_that_cannot_be_read_never_reads_clean(tmp_path, bad):
    worker, path = host_worker(tmp_path, Routes({ROBOTS: ALLOW, FEED: bad}))
    for n in (1, 2):
        stats = worker.run_cycle()
        assert "test-news failing" in stats["degraded"]
        assert host_row(path)["consecutive_errors"] == n


def test_a_failing_host_is_asked_once_a_poll_after_its_first_failure(tmp_path):
    session = Routes({ROBOTS: ALLOW, FEED: Resp(504)})
    worker, _ = host_worker(tmp_path, session)
    worker.run_cycle()
    assert session.calls.count(FEED) == config.MAX_ATTEMPTS   # a blip still gets its retries
    for n in (1, 2, 3):
        worker.run_cycle()
        assert session.calls.count(FEED) == config.MAX_ATTEMPTS + n


def test_a_failure_is_reported_at_once_and_only_once_per_outage(tmp_path, _notices):
    client = agency(tmp_path, Routes({}))
    client.record_source_answer("noaa-news", "www.noaa.gov", 504)
    assert events(client) == ["failing"]
    assert notices_written(_notices) == ["source.failing"]
    for _ in range(3):
        client.record_source_answer("noaa-news", "www.noaa.gov", None)
    assert events(client) == ["failing"]
    assert notices_written(_notices) == ["source.failing"]      # once, not per poll
    client.record_source_answer("noaa-news", "www.noaa.gov", 200)
    assert events(client) == ["failing", "recovered"]
    assert notices_written(_notices) == ["source.failing", "source.recovered"]
    assert not client.host_failing("www.noaa.gov")


def test_a_failing_host_waits_less_than_a_refusing_one(tmp_path):
    failing, _ = host_worker(tmp_path, Routes({ROBOTS: ALLOW, FEED: Resp(504)}))
    stats = failing.run_cycle()
    assert [failing.error_multiplier(n, stats) for n in (0, 1, 2, 3, 9)] == [1, 2, 2, 2, 2]
    (tmp_path / "r").mkdir()
    refusing, _ = host_worker(tmp_path / "r", Routes({ROBOTS: ALLOW, FEED: Resp(403)}))
    stats = refusing.run_cycle()
    assert [refusing.error_multiplier(n, stats) for n in (1, 2, 3, 9)] == [2, 4, 8, 8]
    assert failing.error_multiplier(3, None) == 8       # a cycle that raised


def test_the_loop_uses_the_shorter_wait_for_a_failing_host(tmp_path, monkeypatch):
    import threading

    worker, _ = host_worker(tmp_path, Routes({ROBOTS: ALLOW, FEED: Resp(504)}))
    worker.sup.pause_event = threading.Event()
    monkeypatch.setattr(worker, "startup_spread_s", lambda: 0)
    monkeypatch.setattr(worker, "wait_seconds", lambda conn, minutes, now=None: minutes * 60)
    waits = []
    stop = types.SimpleNamespace(is_set=lambda: len(waits) >= 4, wait=waits.append)
    worker.loop(stop)
    assert waits == [2 * 60 * 60] * 4


def test_a_failing_source_leaves_its_siblings_clean_but_is_named(tmp_path):
    other = {"id": "test-other", "type": "rss", "status": "active",
             "urls": {"feed": "https://news.example.gov/other.xml"}}
    worker, path = host_worker(tmp_path, Routes({
        ROBOTS: ALLOW, FEED: Resp(500),
        "https://news.example.gov/other.xml": Resp(200, body=RSS)}))
    worker.entries = [ENTRY, other]
    stats = worker.run_cycle()
    assert stats["failing"] == ["test-news failing (HTTP 500)"] and "degraded" not in stats
    assert host_row(path)["consecutive_errors"] == 0


def test_an_unreadable_robots_txt_is_a_failed_poll(tmp_path):
    session = Routes({ROBOTS: Resp(503), FEED: Resp(200, body=RSS)})
    worker, path = host_worker(tmp_path, session)
    for _ in range(2):
        worker.run_cycle()
    assert session.calls.count(FEED) == 0
    assert session.calls.count(ROBOTS) == config.MAX_ATTEMPTS + 1
    assert host_row(path)["consecutive_errors"] == 2


def test_our_own_budget_is_not_the_publisher_failing(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "MAX_AGENCY_REQUESTS_PER_DAY", 0)
    worker, path = host_worker(tmp_path, Routes({ROBOTS: ALLOW, FEED: Resp(200, body=RSS)}))
    stats = worker.run_cycle()
    assert "failing" not in stats and host_row(path)["consecutive_errors"] == 0


def test_a_stale_failure_no_longer_limits_the_host(tmp_path):
    client = agency(tmp_path, Routes({}))
    client.record_source_answer("noaa-news", "www.noaa.gov", 504)
    assert client.host_failing("www.noaa.gov")
    client._db.execute("UPDATE source_access SET last_try_at = '2026-01-01T00:00:00Z'")
    assert not client.host_failing("www.noaa.gov")


def test_a_fetch_log_from_before_the_change_gains_the_columns(tmp_path):
    import sqlite3

    path = tmp_path / "fetch_log.db"
    with contextlib.closing(sqlite3.connect(path)) as con:
        con.execute("CREATE TABLE source_access (source_id TEXT PRIMARY KEY, host TEXT,"
                    " last_status INTEGER, last_ok_at TEXT, last_try_at TEXT,"
                    " refusals_in_row INTEGER NOT NULL DEFAULT 0, held_since TEXT)")
        con.execute("INSERT INTO source_access (source_id, host, refusals_in_row, held_since)"
                    " VALUES ('nih-news', 'www.nih.gov', 3, '2026-12-18T04:05:00Z')")
        con.commit()
    client = agency(tmp_path, Routes({}))
    assert client.source_due("nih-news")[1] == "2026-12-18T04:05:00Z"   # the hold survives
    client.record_source_answer("noaa-news", "www.noaa.gov", 504)
    assert client.host_failing("www.noaa.gov")


def test_the_report_and_the_health_script_name_a_failing_source(tmp_path, capsys):
    import importlib.util
    import sqlite3

    client = agency(tmp_path, Routes({}))
    client.record_source_answer("noaa-news", "www.noaa.gov", 504)
    with contextlib.closing(sqlite3.connect(tmp_path / "fetch_log.db")) as con:
        m = insight._source_behaviour(con, "2000-01-01", "2100-01-01")
    text = "\n".join(insight.render_source_behaviour(m))
    assert "| failing | www.noaa.gov |" in text and "noaa-news (www.noaa.gov): 1 failed" in text
    spec = importlib.util.spec_from_file_location(
        "source_behaviour", config.PROJECT_ROOT / "scripts" / "source_behaviour.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    original = config.FETCH_LOG_DB
    config.FETCH_LOG_DB = tmp_path / "fetch_log.db"
    try:
        assert mod.main([]) == 1
    finally:
        config.FETCH_LOG_DB = original
    assert "sources failing now: 1" in capsys.readouterr().out
