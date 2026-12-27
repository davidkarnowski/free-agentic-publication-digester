"""Rate-limited HTTP clients with persistent accountability (GUIDE §4).

`HttpClient` is the shared base: request pacing, a per-client persistent
daily budget (counted from fetch_log.db so restarts can't reset it),
per-attempt logging with secret redaction, Retry-After obedience (integer
and HTTP-date forms), exponential backoff, and honest User-Agent.

Two rules added 2026-10-03 (GUIDE §4 amendment of that date) keep one
server's bad hour from holding everything behind it. A caller with a
queue may ask with `defer_retry=True`: the request is made once, and a
"not ready" answer comes back as `RetryLaterError` carrying the wait the
server asked for, so the caller can serve the rest of its queue and
return afterwards — never sooner than asked. And no worker waits in
place longer than `config.MAX_RETRY_WAIT_SECONDS` on a server's say-so;
a longer Retry-After is honored by not asking again this cycle.

`GovinfoClient` adds govinfo specifics: api.data.gov key injection (and
its redaction), API-base URL resolution, nextPage pagination, and the
server-remaining halt floor.

`AgencyClient` (GUIDE §3 agency newsrooms) adds robots.txt enforcement —
robots files are fetched through the client itself (paced, budgeted,
logged), parsed with protego (RFC 9309), 4xx treated as allow and 5xx as
temporary disallow; crawl-delay is honored when longer than our own
pacing. No WAF evasion of any kind.

A request to slow down is obeyed at once, by the whole host (GUIDE §4,
amended 2026-12-20). A 429 from any host, or a 503 with Retry-After from
an agency host, is never retried in place: it raises `SlowDownError`, and
the client records a hold for the host in its own database (`host_pace`),
which every later request to that host checks first, from any process.
A source whose feed refuses us twice in a row is held to one try a day
(`source_access`), and every change is written to `source_events` and
sent to the operator as a notice, once per change.

A source whose feed cannot be read (a server error, no answer, a body that
is not a feed) is recorded the same way (amended 2026-12-27): its host is
asked once per request instead of five times until it answers, and two
failed polls in a row are a notice.

`ProbeClient` is AgencyClient under the 'probe' fetch-log label, so
source statistics can tell probe traffic from real collection; its spend
is still agency-class spend (same budget, counted across both labels).
"""

import datetime as dt
import email.utils
import logging
import re
import sqlite3
import time
from urllib.parse import urlencode, urlsplit

import requests
from protego import Protego

from . import config, notices

logger = logging.getLogger("fapd.client")

#: Query parameters whose VALUE is a secret and must never reach a log
#: line, a database column, or an exception message. `api_key` is
#: govinfo and api.data.gov; `key` is Google's older query-string form.
SECRET_QUERY_PARAMS = ("api_key", "key")

_SECRET_RE = re.compile(
    r"\b(" + "|".join(SECRET_QUERY_PARAMS) + r")=[^&\s\"'`)>\]]+",
    re.IGNORECASE,
)


def redact_secrets(text):
    """Strip secret query-parameter values out of an arbitrary string.

    `HttpClient._redacted_params` governs what this module *formats*.
    This governs what it *repeats* — and the difference is where the key
    actually leaked. `requests` embeds the full request URL in the
    message of `HTTPError` **and** `ConnectionError`, and those strings
    are stored verbatim by five different callers (the fetch log,
    `collector_state.last_result`, `packages.fetch_error`,
    `extracted_texts`, the probe report). None of them formatted a URL;
    all of them recorded one.

    So the rule is applied at both ends: where an exception is raised
    (`_raise_for_status`) and where any exception text is persisted.
    Belt and braces on purpose — the raise-site fix cannot cover an
    exception type we have not met yet, and the next one will also
    arrive with `resp.url` inside it.

    Idempotent, and safe on None/non-str.
    """
    if not text:
        return text
    return _SECRET_RE.sub(lambda m: f"{m.group(1)}=REDACTED", str(text))


# Distinguishes "nothing cached" from a cached "this host has no robots.txt",
# which is a real verdict (RFC 9309: 4xx means allow).
_MISS = object()

_SCHEMA = """
CREATE TABLE IF NOT EXISTS fetch_log (
    id INTEGER PRIMARY KEY,
    ts_utc TEXT NOT NULL,
    url TEXT NOT NULL,
    status INTEGER,
    bytes INTEGER NOT NULL DEFAULT 0,
    elapsed_ms INTEGER,
    attempt INTEGER NOT NULL,
    error TEXT
);
CREATE TABLE IF NOT EXISTS robots_cache (
    host       TEXT PRIMARY KEY,
    body       TEXT,          -- NULL: no robots.txt / 4xx -> allow (RFC 9309)
    fetched_at REAL NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_fetch_log_ts ON fetch_log (ts_utc);

-- Source behaviour (GUIDE §4, amended 2026-12-20). The client keeps its own
-- record of who asked it to slow down or refused it, so every process that
-- reaches a host obeys the same hold, the finalizer and probes included.
CREATE TABLE IF NOT EXISTS host_pace (
    host           TEXT PRIMARY KEY,
    factor         INTEGER NOT NULL DEFAULT 1,  -- polling-interval multiplier; 1 = normal
    not_before     TEXT,                        -- UTC: no request to the host before this
    clean_polls    INTEGER NOT NULL DEFAULT 0,  -- clean polls in a row since the last signal
    last_status    INTEGER,
    last_signal_at TEXT,
    since          TEXT                         -- when this slow-down began
);
CREATE TABLE IF NOT EXISTS source_access (
    source_id       TEXT PRIMARY KEY,
    host            TEXT,
    last_status     INTEGER,                    -- NULL: no answer (network failure)
    last_ok_at      TEXT,
    last_try_at     TEXT,
    refusals_in_row INTEGER NOT NULL DEFAULT 0,
    held_since      TEXT,                       -- set: polled at most once a day
    failures_in_row INTEGER NOT NULL DEFAULT 0, -- unreadable polls in a row, refusals aside
    failing_since   TEXT                        -- set while failures_in_row > 0
);
CREATE TABLE IF NOT EXISTS source_events (
    id        INTEGER PRIMARY KEY,
    ts_utc    TEXT NOT NULL,
    kind      TEXT NOT NULL,  -- slowdown | refused | held | failing | robots_changed | recovered
    host      TEXT,
    source_id TEXT,
    status    INTEGER,
    detail    TEXT
);
CREATE INDEX IF NOT EXISTS idx_source_events_ts ON source_events (ts_utc);
"""


class BudgetExceededError(RuntimeError):
    """The self-imposed daily request budget (GUIDE.md §4) would be exceeded."""


class RateLimitFloorError(RuntimeError):
    """Server-reported remaining quota fell below MIN_SERVER_REMAINING."""


class RobotsDisallowedError(RuntimeError):
    """robots.txt disallows this URL for our user agent (GUIDE §3)."""


class RetryLaterError(RuntimeError):
    """A request made with `defer_retry=True` was answered 429 or 5xx, or
    never connected. Nothing was retried and nothing slept: the caller
    owns the decision to come back (GUIDE §4, amended 2026-10-03).

    `retry_after` is the number of seconds the server asked for in its
    `Retry-After` header, or our own backoff when it named none. It is a
    floor: a caller may return later than that, never sooner. `status` is
    the HTTP status, or None when no response arrived."""

    def __init__(self, message, retry_after, status=None):
        super().__init__(message)
        self.retry_after = float(retry_after)
        self.status = status


class SlowDownError(RuntimeError):
    """A host asked us to slow down (GUIDE §4, amended 2026-12-20): a 429
    from any host, or a 503 with Retry-After from a client that treats it
    the same way. Nothing was retried, and the rest of the cycle must not
    ask that host again: the client refuses to, from its own record.

    `requested` is False when no request was made at all because the host
    is still inside an earlier slow-down. `not_before` is the UTC time
    before which nothing goes to the host. Not an HTTP error on purpose: a
    caller that catches `requests.RequestException` per item must not
    swallow it and move on to the next item on the same host."""

    def __init__(self, message, host, *, status=None, retry_after=None,
                 not_before=None, requested=True):
        super().__init__(message)
        self.host = host
        self.status = status
        self.retry_after = retry_after
        self.not_before = not_before
        self.requested = requested


def _utc_stamp(when=None):
    return (when or dt.datetime.now(dt.UTC)).strftime("%Y-%m-%dT%H:%M:%SZ")


def read_host_pace(host, db_path=None):
    """The host's pace record without building a client: `factor` (1 =
    normal) and `not_before` (UTC stamp or None). Read by the collector to
    size a host worker's wait. A database without the table yet reads as
    normal."""
    try:
        con = sqlite3.connect(db_path or config.FETCH_LOG_DB)
        try:
            con.execute("PRAGMA busy_timeout = 30000")
            row = con.execute(
                "SELECT factor, not_before FROM host_pace WHERE host = ?",
                (host.lower(),)).fetchone()
        finally:
            con.close()
    except sqlite3.Error:
        return {"factor": 1, "not_before": None}
    if not row:
        return {"factor": 1, "not_before": None}
    return {"factor": max(1, int(row[0] or 1)), "not_before": row[1]}


class HttpClient:
    """Shared pacing/budget/logging base. Subclasses set CLIENT_NAME and
    may override _daily_budget, _redacted_params, and _post_response."""

    CLIENT_NAME = "http"
    #: An agency host's 503 with Retry-After is a request to come back later
    #: and is treated like a 429 (operator, 2026-12-20). govinfo's is the
    #: not-ready file signal and keeps its set-aside rule (2026-10-03).
    SLOWDOWN_ON_503_RETRY_AFTER = False

    def __init__(self, db_path=None, session=None, sleep=time.sleep,
                 monotonic=time.monotonic, reserve_exempt=False):
        # reserve_exempt: only the end-of-day finalizer sets this, so the
        # reserve it spends is the one the collectors were kept out of.
        self.reserve_exempt = reserve_exempt
        self._db_path = db_path or config.FETCH_LOG_DB
        self._db_path.parent.mkdir(parents=True, exist_ok=True)
        self._db = sqlite3.connect(self._db_path)
        self._db.execute("PRAGMA busy_timeout = 30000")  # one writer per host worker
        self._db.executescript(_SCHEMA)
        self._migrate()
        self._session = session or requests.Session()
        self._sleep = sleep
        self._monotonic = monotonic
        self._last_request_at = None
        self._halt_reason = None

    def _migrate(self):
        # Additive only: historical rows (client IS NULL) belong to govinfo.
        cols = {r[1] for r in self._db.execute("PRAGMA table_info(fetch_log)")}
        if "client" not in cols:
            self._db.execute("ALTER TABLE fetch_log ADD COLUMN client TEXT")
            self._db.commit()
        # 2026-12-27: failing sources. Every host worker builds a client in
        # the same minute after a deploy, so another one may add the column
        # between the check and the ALTER; that is the outcome we wanted.
        cols = {r[1] for r in self._db.execute("PRAGMA table_info(source_access)")}
        for name, decl in (("failures_in_row", "INTEGER NOT NULL DEFAULT 0"),
                           ("failing_since", "TEXT")):
            if name not in cols:
                try:
                    self._db.execute(f"ALTER TABLE source_access ADD COLUMN {name} {decl}")
                    self._db.commit()
                except sqlite3.OperationalError as exc:
                    if "duplicate column" not in str(exc):
                        raise

    # -- subclass hooks ------------------------------------------------------

    def _daily_budget(self):
        return config.MAX_REQUESTS_PER_DAY

    def _effective_daily_budget(self):
        """The budget THIS client may spend. Continuous collectors stop
        short of the full daily figure so the end-of-day finalizer always
        has requests left to sync the day it is finalizing; a client
        constructed with reserve_exempt=True (the finalizer) may spend it
        all. Added 2026-07-31 after collectors spent all 2,000 govinfo
        requests on backlog and the finalizer could not run."""
        budget = self._daily_budget()
        if self.reserve_exempt:
            return budget
        return int(budget * (1.0 - config.EOD_BUDGET_RESERVE_FRACTION))

    def _effective_hourly_ceiling(self):
        """The hourly ceiling THIS client may spend, or None for none.

        The same reserve as the daily budget, applied to the hour (GUIDE
        §4, amended 2026-10-03). The ceiling is the publisher's limit and
        binds everyone, the finalizer included; what is new is that the
        collectors stop short of it, so a collector cycle running when the
        day closes cannot leave the finalizer an empty hour. That is what
        happened on 2026-10-03: the two reached 800 together at 04:14 UTC
        and the finalizer's sync stopped after 113 downloads."""
        ceiling = self._hourly_ceiling()
        if ceiling is None or self.reserve_exempt:
            return ceiling
        return int(ceiling * (1.0 - config.EOD_BUDGET_RESERVE_FRACTION))

    def _budget_client_names(self):
        """The fetch_log `client` labels whose rows spend THIS client's
        budget. One label per client by default. AgencyClient widens it
        to include 'probe': the probe path logs under its own label so
        statistics can exclude it, but its spend is agency-class spend —
        the label identifies traffic, it never re-buckets the accounting
        (GUIDE §4: budgets are counted from the log by the client
        itself, and nothing forks that count)."""
        return (self.CLIENT_NAME,)

    def _raise_for_status(self, resp):
        """`resp.raise_for_status()` with the secret taken out of the
        message.

        requests builds the HTTPError text from `resp.url`, which still
        carries `?api_key=…` — and that string is what every caller then
        logs and stores. `_redacted_params` guarded what this class
        formats itself; the key escaped anyway, riding inside an
        exception nobody thought of as a log line. Found 2026-09-05 in
        a govinfo 502: the redacted ERROR line and the unredacted
        WARNING beneath it were the same request.

        Same exception type and the same `.response`/`.request`, so every
        `except requests.HTTPError` keeps working. Raised `from None`
        deliberately: chaining would print the original — key and all —
        in any traceback, which is the thing being prevented.
        """
        try:
            resp.raise_for_status()
        except requests.HTTPError as exc:
            raise requests.HTTPError(
                redact_secrets(str(exc)),
                response=exc.response, request=exc.request) from None

    def _redacted_params(self, params):
        """What the fetch log is allowed to record of a request's query.

        `api_key` is stripped for EVERY client, not just the ones that
        currently send one (GUIDE §4: nothing bypasses logging, and the
        key is never in the log). This lives in the base because the rule
        is about the secret, not about which subclass happens to carry
        it: the agency client began sending an api.data.gov key on
        2026-07-31 for Congress.gov, and a subclass-local redaction would
        have leaked it until someone remembered to override this."""
        return {k: v for k, v in (params or {}).items() if k != "api_key"}

    def _post_response(self, resp):
        """Called on non-retried responses before returning."""

    # -- public API ----------------------------------------------------------

    def get(self, url, params=None, headers=None, min_interval=None,
            defer_retry=False, attempt_no=1, max_attempts=None):
        """GET an absolute URL. Returns a 2xx/304 Response or raises.

        By default a 429/5xx or a connection failure is retried in place,
        up to `config.MAX_ATTEMPTS` tries, waiting what the server asks.
        `max_attempts` lowers that for one request (a host already failing
        is asked once a poll, GUIDE §4); it never raises it.

        With `defer_retry=True` the request is made exactly once and a
        "not ready" answer raises `RetryLaterError` instead of sleeping.
        This is for a caller that has other work queued — the wait still
        happens, but the caller spends it on the rest of its queue.
        `attempt_no` is then the ordinal the caller is on (1 for a first
        try, 2 for its first return, ...), so the fetch log keeps telling the
        truth about which try a row was. Budgets, the hourly ceiling,
        pacing and logging apply to that one request exactly as to any
        other: deferral changes who waits, never what is counted."""
        if self._halt_reason:
            raise RateLimitFloorError(self._halt_reason)
        qp = dict(params or {})
        shown_url = self._redacted_url(url, qp)
        host = urlsplit(url).netloc.lower()
        self._check_host_pace(host)
        req_headers = {"User-Agent": config.USER_AGENT}
        if headers:
            req_headers.update(headers)

        last = min(max_attempts or config.MAX_ATTEMPTS, config.MAX_ATTEMPTS)
        tries = (attempt_no,) if defer_retry else range(1, last + 1)
        for attempt in tries:
            self._check_daily_budget()
            self._check_hourly_ceiling()
            self._pace(min_interval)
            logger.debug("GET %s (attempt %d/%d)", shown_url, attempt, last)
            started = self._monotonic()
            try:
                resp = self._session.get(
                    url, params=qp, headers=req_headers, timeout=config.REQUEST_TIMEOUT,
                )
            except requests.RequestException as exc:
                # A connection/timeout error also carries the full URL —
                # key included — in its own message. Redact once, then
                # use that text for both the log and the ledger row.
                detail = redact_secrets(repr(exc))
                self._log(shown_url, None, 0, None, attempt, error=detail)
                if defer_retry:
                    # `from None`: the original carries the full URL, key
                    # and all, and would print it in any traceback.
                    raise RetryLaterError(
                        f"GET {shown_url} did not connect: {detail}",
                        self._backoff(attempt)) from None
                if attempt == last:
                    logger.error("GET %s failed after %d attempts: %s",
                                 shown_url, attempt, detail)
                    raise
                delay = self._backoff(attempt)
                logger.warning("GET %s: %s — backing off %.0fs before retry",
                               shown_url, detail, delay)
                self._sleep(delay)
                continue

            elapsed_ms = int((self._monotonic() - started) * 1000)
            nbytes = len(resp.content or b"")
            self._log(shown_url, resp.status_code, nbytes, elapsed_ms, attempt)
            logger.info(
                "GET %s -> %d (%d B, %d ms) [today/%s: %d/%d]",
                shown_url, resp.status_code, nbytes, elapsed_ms,
                self.CLIENT_NAME, self.requests_today(), self._daily_budget(),
            )

            if self._is_slowdown(resp):
                # Never retried in place (GUIDE §4, amended 2026-12-20).
                raise self._slowed_down(host, resp, shown_url)
            if resp.status_code == 429 or resp.status_code >= 500:
                delay = self._retry_delay(resp, attempt)
                source = "Retry-After" if "Retry-After" in resp.headers else "backoff"
                if defer_retry:
                    logger.debug(
                        "GET %s: HTTP %d — not ready; the caller returns in"
                        " %.0fs or later (%s)",
                        shown_url, resp.status_code, delay, source)
                    raise RetryLaterError(
                        f"HTTP {resp.status_code} from {shown_url}",
                        delay, status=resp.status_code)
                if attempt == last:
                    logger.error("GET %s: HTTP %d, out of attempts", shown_url, resp.status_code)
                    self._raise_for_status(resp)
                if delay > config.MAX_RETRY_WAIT_SECONDS:
                    # Review item D22: one header must not park a worker.
                    # Not asking again this cycle honors the request; the
                    # worker moves on to what it can still do.
                    logger.warning(
                        "GET %s: HTTP %d — the server asked for %.0fs (%s),"
                        " longer than a worker is held (%ds); giving up on"
                        " this request for now",
                        shown_url, resp.status_code, delay, source,
                        config.MAX_RETRY_WAIT_SECONDS)
                    self._raise_for_status(resp)
                logger.warning(
                    "GET %s: HTTP %d — waiting %.0fs (%s) before retry %d/%d",
                    shown_url, resp.status_code, delay, source,
                    attempt + 1, last,
                )
                self._sleep(delay)
                continue

            self._post_response(resp)
            if resp.status_code == 304:
                return resp  # conditional GET: not-modified is a success
            self._raise_for_status(resp)
            return resp

        raise RuntimeError("unreachable: retry loop exited without return or raise")

    def requests_today(self):
        return self._requests_since(self._utc_day_start())

    def monotonic(self):
        """The clock this client paces on. A caller that schedules its own
        return to a server (sync's set-aside downloads) reads this one, so
        the pacing and the schedule can never disagree — and a test drives
        both with the single fake it already injects."""
        return self._monotonic()

    def wait(self, seconds):
        """Sleep on this client's clock; a non-positive wait is no wait."""
        if seconds > 0:
            self._sleep(seconds)

    def close(self):
        self._db.close()
        self._session.close()

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.close()

    # -- internals -----------------------------------------------------------

    @staticmethod
    def _utc_day_start():
        return dt.datetime.now(dt.UTC).strftime("%Y-%m-%dT00:00:00")

    def requests_last_hour(self):
        since = (dt.datetime.now(dt.UTC)
                 - dt.timedelta(hours=1)).strftime("%Y-%m-%dT%H:%M:%S")
        return self._requests_since(since)

    def _requests_since(self, since):
        names = self._budget_client_names()
        placeholders = ", ".join("?" for _ in names)
        # Rows from before the client column existed belong to govinfo
        # (see _migrate); only its budget counts them.
        legacy = " OR client IS NULL" if "govinfo" in names else ""
        (n,) = self._db.execute(
            f"SELECT COUNT(*) FROM fetch_log WHERE ts_utc >= ?"
            f" AND (client IN ({placeholders}){legacy})",
            (since, *names),
        ).fetchone()
        return n

    def _hourly_ceiling(self):
        """The per-hour ceiling for this class, or None for no ceiling."""

    def _check_hourly_ceiling(self):
        ceiling = self._effective_hourly_ceiling()
        if ceiling is None:
            return
        n = self.requests_last_hour()
        if n >= ceiling:
            share = "" if self.reserve_exempt else " [collector share]"
            logger.error(
                "hourly %s ceiling reached: %d/%d in the last 60 minutes%s"
                " — refusing", self.CLIENT_NAME, n, ceiling, share)
            raise BudgetExceededError(
                f"{n} {self.CLIENT_NAME} requests in the last hour; the"
                f" hourly ceiling is {ceiling}{share} per GUIDE.md §4")

    def _check_daily_budget(self):
        n = self.requests_today()
        if n >= self._effective_daily_budget():
            logger.error(
                "daily %s budget exhausted: %d/%d requests (UTC day)%s — refusing",
                self.CLIENT_NAME, n, self._effective_daily_budget(),
                "" if self.reserve_exempt else " [collector share]",
            )
            raise BudgetExceededError(
                f"{n} {self.CLIENT_NAME} requests already made today (UTC);"
                f" budget is {self._effective_daily_budget()} per GUIDE.md §4"
            )

    def _pace(self, min_interval=None):
        interval = max(min_interval or 0.0, 1.0 / config.MAX_REQUESTS_PER_SECOND)
        if self._last_request_at is not None:
            elapsed = self._monotonic() - self._last_request_at
            if elapsed < interval:
                wait = interval - elapsed
                # long crawl-delay waits are operationally interesting; plain
                # 1 req/s pacing is noise
                logger.log(logging.INFO if wait >= 30 else logging.DEBUG,
                           "pacing: sleeping %.2fs%s", wait,
                           " (host crawl-delay)" if wait >= 30 else "")
                self._sleep(wait)
        self._last_request_at = self._monotonic()

    @staticmethod
    def _backoff(attempt):
        return config.BACKOFF_BASE_SECONDS * (2 ** (attempt - 1))

    @staticmethod
    def _retry_after_seconds(resp):
        """The wait a Retry-After header asks for, in seconds, or None when
        the answer names none (or none we can read)."""
        retry_after = (resp.headers.get("Retry-After") or "").strip()
        if retry_after.isdigit():
            return float(retry_after)
        if retry_after:  # HTTP-date form
            try:
                when = email.utils.parsedate_to_datetime(retry_after)
                delta = (when - dt.datetime.now(dt.UTC)).total_seconds()
                if delta > 0:
                    return delta
            except (TypeError, ValueError):
                pass
        return None

    def _retry_delay(self, resp, attempt):
        asked = self._retry_after_seconds(resp)
        return asked if asked is not None else self._backoff(attempt)

    # -- source behaviour (GUIDE §4, amended 2026-12-20) ----------------------

    def _pace_interval_min(self):
        """The polling interval a slow-down multiplies, in minutes."""
        return config.AGENCY_POLL_INTERVAL_MIN

    def _is_slowdown(self, resp):
        if resp.status_code == 429:
            return True
        return (resp.status_code == 503 and self.SLOWDOWN_ON_503_RETRY_AFTER
                and "Retry-After" in resp.headers)

    def _check_host_pace(self, host):
        """Refuse, without a request, to ask a host that is still inside a
        slow-down it asked for."""
        row = self._db.execute(
            "SELECT not_before FROM host_pace WHERE host = ?", (host,)).fetchone()
        if row and row[0] and row[0] > _utc_stamp():
            raise SlowDownError(
                f"{host} asked us to slow down; nothing goes to it before {row[0]}",
                host, not_before=row[0], requested=False)

    def _slowed_down(self, host, resp, shown_url):
        """Record the host's request to slow down and return the error to
        raise. The interval doubles per signal up to the daily cap, and
        nothing goes to the host before any Retry-After has passed."""
        status = resp.status_code
        retry_after = self._retry_after_seconds(resp)
        now = dt.datetime.now(dt.UTC)
        row = self._db.execute(
            "SELECT factor FROM host_pace WHERE host = ?", (host,)).fetchone()
        previous = max(1, int(row[0])) if row and row[0] else 1
        interval_min = self._pace_interval_min()
        cap = max(2, int(config.SLOWDOWN_MAX_INTERVAL_HOURS * 60 // interval_min))
        factor = min(cap, max(2, previous * 2))
        wait_s = max(retry_after or 0.0, interval_min * 60.0 * factor)
        not_before = _utc_stamp(now + dt.timedelta(seconds=wait_s))
        self._db.execute(
            "INSERT INTO host_pace (host, factor, not_before, clean_polls,"
            " last_status, last_signal_at, since) VALUES (?, ?, ?, 0, ?, ?, ?)"
            " ON CONFLICT (host) DO UPDATE SET factor = excluded.factor,"
            " not_before = excluded.not_before, clean_polls = 0,"
            " last_status = excluded.last_status,"
            " last_signal_at = excluded.last_signal_at,"
            " since = COALESCE(host_pace.since, excluded.since)",
            (host, factor, not_before, status, _utc_stamp(now), _utc_stamp(now)))
        self._db.commit()
        asked = f"Retry-After {retry_after:.0f}s" if retry_after is not None else "no Retry-After"
        self._record_event("slowdown", host=host, status=status,
                           detail=f"{asked}; interval x{factor}; nothing before {not_before}")
        logger.warning(
            "GET %s: HTTP %d — the host asked us to slow down (%s). Not retried;"
            " nothing more to %s this cycle, interval now x%d, next request no"
            " sooner than %s", shown_url, status, asked, host, factor, not_before)
        if previous == 1:
            notices.source_slowdown(host, status, retry_after, not_before, factor)
        return SlowDownError(
            f"HTTP {status} from {shown_url}: the host asked us to slow down",
            host, status=status, retry_after=retry_after, not_before=not_before)

    def host_pace(self, host):
        """The host's pace record: factor (1 = normal), not_before, clean_polls."""
        row = self._db.execute(
            "SELECT factor, not_before, clean_polls FROM host_pace WHERE host = ?",
            (host.lower(),)).fetchone()
        if not row:
            return {"factor": 1, "not_before": None, "clean_polls": 0}
        return {"factor": max(1, int(row[0] or 1)), "not_before": row[1],
                "clean_polls": int(row[2] or 0)}

    def record_clean_poll(self, host):
        """A poll of a slowed host went through without a new request to slow
        down. Every SLOWDOWN_CLEAN_POLLS in a row halve the interval factor;
        back at 1 the host is normal again, and the operator is told."""
        host = host.lower()
        pace = self.host_pace(host)
        if pace["factor"] <= 1:
            return
        clean = pace["clean_polls"] + 1
        factor = pace["factor"]
        if clean >= config.SLOWDOWN_CLEAN_POLLS:
            factor, clean = factor // 2, 0
        if factor <= 1:
            self._db.execute(
                "UPDATE host_pace SET factor = 1, not_before = NULL, clean_polls = 0,"
                " since = NULL WHERE host = ?", (host,))
            self._db.commit()
            self._record_event("recovered", host=host,
                               detail="back to the normal polling interval")
            notices.source_recovered(
                host, "The host answered normally for several polls in a row after"
                " asking us to slow down. FAPD is back to its normal polling interval.")
            return
        self._db.execute(
            "UPDATE host_pace SET factor = ?, clean_polls = ? WHERE host = ?",
            (factor, clean, host))
        self._db.commit()

    def source_due(self, source_id):
        """(due, held_since). A held source is due once its daily re-check
        has come round; every other source is always due."""
        row = self._db.execute(
            "SELECT held_since, last_try_at FROM source_access WHERE source_id = ?",
            (source_id,)).fetchone()
        if not row or not row[0]:
            return True, None
        recheck = dt.timedelta(hours=config.SOURCE_HOLD_RECHECK_HOURS)
        last = row[1]
        due = (not last
               or _utc_stamp(dt.datetime.now(dt.UTC) - recheck) >= last)
        return due, row[0]

    def host_failing(self, host):
        """Whether a source on this host failed its latest poll (GUIDE §4,
        amended 2026-12-27). Such a host is asked once per request, not
        retried in place: it is already struggling."""
        since = _utc_stamp(dt.datetime.now(dt.UTC)
                           - dt.timedelta(hours=config.SOURCE_FAILING_STALE_HOURS))
        return self._db.execute(
            "SELECT 1 FROM source_access WHERE host = ? AND failures_in_row > 0"
            " AND last_try_at >= ? LIMIT 1", (host.lower(), since)).fetchone() is not None

    def record_source_answer(self, source_id, host, status, problem=None):
        """What a source's feed or index URL answered (None: no answer).
        Two refusals in a row hold the source; a normal answer releases it.
        `problem` names a poll that failed for a reason the status does not
        show (a body that is not a feed, a robots.txt that could not be
        read). Each change is an event and a notice, once."""
        host = (host or "").lower()
        now = _utc_stamp()
        row = self._db.execute(
            "SELECT refusals_in_row, held_since, failures_in_row, failing_since"
            " FROM source_access WHERE source_id = ?", (source_id,)).fetchone()
        refusals, held = (int(row[0] or 0), row[1]) if row else (0, None)
        failures, failing_since = (int(row[2] or 0), row[3]) if row else (0, None)
        ok = (not problem and status is not None
              and (200 <= status < 300 or status == 304))
        if ok:
            self._db.execute(
                "INSERT INTO source_access (source_id, host, last_status, last_ok_at,"
                " last_try_at, refusals_in_row, held_since) VALUES (?, ?, ?, ?, ?, 0, NULL)"
                " ON CONFLICT (source_id) DO UPDATE SET host = excluded.host,"
                " last_status = excluded.last_status, last_ok_at = excluded.last_ok_at,"
                " last_try_at = excluded.last_try_at, refusals_in_row = 0, held_since = NULL,"
                " failures_in_row = 0, failing_since = NULL",
                (source_id, host, status, now, now))
            self._db.commit()
            if refusals or held:
                self._record_event("recovered", host=host, source_id=source_id,
                                   status=status, detail="answered normally again")
                notices.source_recovered(
                    source_id, "The source answered normally again after refusing us."
                    + (" Its hold is lifted." if held else ""))
            elif failures:
                self._record_event(
                    "recovered", host=host, source_id=source_id, status=status,
                    detail=f"readable again after {failures} failed poll(s) since"
                           f" {failing_since}")
                # Told of the return only if told of the failure.
                if failures >= config.SOURCE_FAILING_NOTICE_AFTER:
                    notices.source_recovered(
                        source_id, f"The source is readable again after {failures} failed"
                        f" polls in a row, since {failing_since}.")
            return
        if status in config.REFUSAL_STATUSES:
            refusals += 1
            newly_held = refusals >= config.SOURCE_HOLD_AFTER_REFUSALS and not held
            if newly_held:
                held = now
        else:
            failures += 1
            failing_since = failing_since or now
        self._db.execute(
            "INSERT INTO source_access (source_id, host, last_status, last_try_at,"
            " refusals_in_row, held_since, failures_in_row, failing_since)"
            " VALUES (?, ?, ?, ?, ?, ?, ?, ?)"
            " ON CONFLICT (source_id) DO UPDATE SET host = excluded.host,"
            " last_status = excluded.last_status, last_try_at = excluded.last_try_at,"
            " refusals_in_row = excluded.refusals_in_row, held_since = excluded.held_since,"
            " failures_in_row = excluded.failures_in_row,"
            " failing_since = excluded.failing_since",
            (source_id, host, status, now, refusals, held, failures, failing_since))
        self._db.commit()
        if status not in config.REFUSAL_STATUSES:
            what = problem or (f"HTTP {status}" if status else "no answer")
            if failures == 1:
                self._record_event("failing", host=host, source_id=source_id,
                                   status=status, detail=f"feed or index not readable: {what}")
            if failures == config.SOURCE_FAILING_NOTICE_AFTER:
                logger.warning("%s: %d failed polls in a row (%s) — one try a poll and"
                               " longer waits until it answers", source_id, failures, what)
                notices.source_failing(source_id, host, what, failures, failing_since)
            return
        if refusals == 1:
            self._record_event("refused", host=host, source_id=source_id, status=status,
                               detail="feed or index refused us")
            notices.source_refused(source_id, host, status)
        if newly_held:
            self._record_event("held", host=host, source_id=source_id, status=status,
                               detail=f"{refusals} refusals in a row; one try a day")
            logger.warning("%s: held after %d refusals in a row (HTTP %s) — one try a"
                           " day until the operator rules", source_id, refusals, status)
            notices.source_held(source_id, host, status, refusals)

    def _record_event(self, kind, *, host=None, source_id=None, status=None, detail=None):
        self._db.execute(
            "INSERT INTO source_events (ts_utc, kind, host, source_id, status, detail)"
            " VALUES (?, ?, ?, ?, ?, ?)",
            (_utc_stamp(), kind, host, source_id, status, detail))
        self._db.commit()

    def _redacted_url(self, url, params):
        shown = self._redacted_params(params)
        return url + (f"?{urlencode(shown)}" if shown else "")

    def _log(self, logged_url, status, nbytes, elapsed_ms, attempt, error=None):
        self._db.execute(
            "INSERT INTO fetch_log (ts_utc, url, status, bytes, elapsed_ms,"
            " attempt, error, client) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
            (
                dt.datetime.now(dt.UTC).isoformat(timespec="milliseconds"),
                logged_url, status, nbytes, elapsed_ms, attempt, error,
                self.CLIENT_NAME,
            ),
        )
        self._db.commit()


class GovinfoClient(HttpClient):
    CLIENT_NAME = "govinfo"

    def get(self, path, params=None, defer_retry=False, attempt_no=1):
        url = path if path.startswith("http") else f"{config.API_BASE}/{path.lstrip('/')}"
        qp = dict(params or {})
        qp["api_key"] = config.api_key()
        return super().get(url, qp, defer_retry=defer_retry, attempt_no=attempt_no)

    def get_json(self, path, params=None):
        return self.get(path, params).json()

    def paginate(self, path, params=None):
        """Yield parsed JSON pages, following the service's nextPage links."""
        params = dict(params or {})
        params.setdefault("offsetMark", "*")
        params.setdefault("pageSize", 100)
        while True:
            page = self.get_json(path, params)
            yield page
            next_url = page.get("nextPage")
            if not next_url:
                return
            from urllib.parse import parse_qsl

            parts = urlsplit(next_url)
            params = dict(parse_qsl(parts.query))
            params.pop("api_key", None)  # get() re-adds it; never trust echoed keys
            path = f"{parts.scheme}://{parts.netloc}{parts.path}"

    def _hourly_ceiling(self):
        return config.MAX_GOVINFO_REQUESTS_PER_HOUR

    def _pace_interval_min(self):
        return config.GOVINFO_POLL_INTERVAL_MIN

    def _post_response(self, resp):
        remaining = (resp.headers.get("X-RateLimit-Remaining") or "").strip()
        if remaining.isdigit() and int(remaining) < config.MIN_SERVER_REMAINING:
            self._halt_reason = (
                f"server reports only {remaining} requests remaining (floor:"
                f" {config.MIN_SERVER_REMAINING}); halting — our usage pattern"
                " should never get near the server limit"
            )
            logger.error("HALT: %s", self._halt_reason)


class AgencyClient(HttpClient):
    """Client for agency newsrooms (GUIDE §3): robots-enforced, conditional-
    GET capable, honestly identified. Never evades blocks."""

    CLIENT_NAME = "agency"
    ROBOTS_TTL_SECONDS = 24 * 3600
    SLOWDOWN_ON_503_RETRY_AFTER = True  # operator, 2026-12-20

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._robots = {}  # host -> (Protego|None(=allow)|False(=temp disallow), fetched_monotonic)
        self._delay_announced = set()  # hosts whose crawl-delay we've logged

    def _daily_budget(self):
        return config.MAX_AGENCY_REQUESTS_PER_DAY

    def _budget_client_names(self):
        # ProbeClient's rows are agency-class spend under a different
        # label (source-pages T1, 2026-08-03): both labels count against
        # this one budget, from either client's point of view.
        return (AgencyClient.CLIENT_NAME, ProbeClient.CLIENT_NAME)

    def _robots_from_db(self, host):
        """The cached parser, None for a known-absent robots.txt, or
        _MISS when we have nothing fresh enough to use."""
        row = self._db.execute(
            "SELECT body, fetched_at FROM robots_cache WHERE host = ?",
            (host,)).fetchone()
        if not row:
            return _MISS
        body, fetched_at = row
        if (time.time() - fetched_at) >= self.ROBOTS_TTL_SECONDS:
            return _MISS
        if body is None:
            return None
        try:
            return Protego.parse(body)
        except Exception:  # noqa: BLE001 — a corrupt cache re-fetches
            return _MISS

    def _store_robots(self, host, body):
        self._db.execute(
            "INSERT INTO robots_cache (host, body, fetched_at) VALUES (?, ?, ?)"
            " ON CONFLICT (host) DO UPDATE SET body = excluded.body,"
            " fetched_at = excluded.fetched_at",
            (host, body, time.time()))
        self._db.commit()

    def get(self, url, params=None, headers=None):
        verdict, crawl_delay = self._robots_verdict(url)
        if verdict is False:
            self._log(self._redacted_url(url, params), None, 0, None, 1,
                      error="robots disallowed")
            logger.info("robots.txt disallows %s — skipped, not fetched", url)
            raise RobotsDisallowedError(url)
        host = urlsplit(url).netloc
        if crawl_delay and crawl_delay > 1.0 and host not in self._delay_announced:
            self._delay_announced.add(host)
            logger.info("%s robots.txt sets crawl-delay %.0fs — honoring it"
                        " (one request per %.0fs to this host)",
                        host, crawl_delay, crawl_delay)
        return super().get(url, params, headers=headers, min_interval=crawl_delay,
                           max_attempts=self._attempts_for(host))

    def _attempts_for(self, host):
        """One try for a host that is already failing, else the default
        (GUIDE §4, amended 2026-12-27)."""
        return 1 if self.host_failing(host) else None

    def _robots_verdict(self, url):
        """(allowed, crawl_delay). Fail-open on 4xx per RFC 9309; fail-closed
        temporarily on 5xx/network errors.

        The cache is persisted (finding F-007). It used to live only on the
        instance, and the collector builds a fresh client every cycle — so
        the 24-hour TTL never survived one poll and every cycle re-asked
        permission it already had. At hourly polling across 22 hosts that
        is 528 robots fetches a day where 22 will do, roughly half of the
        class budget spent on a question already answered."""
        host = urlsplit(url).netloc
        cached = self._robots.get(host)
        if cached and (self._monotonic() - cached[1]) < self.ROBOTS_TTL_SECONDS:
            parser = cached[0]
        else:
            parser = self._robots_from_db(host)
            if parser is _MISS:
                previous = self._db.execute(
                    "SELECT body FROM robots_cache WHERE host = ?", (host,)).fetchone()
                parser, body = self._fetch_robots(host)
                # A temporary disallow (5xx/network) is deliberately not
                # persisted: it is a statement about this moment, not about
                # the host, and outliving the outage would be wrong.
                if parser is not False:
                    self._store_robots(host, body)
                    if previous is not None:
                        self._compare_robots(host, previous[0], body)
            self._robots[host] = (parser, self._monotonic())
        if parser is None:  # no robots.txt / 4xx: allow (RFC 9309)
            return True, None
        if parser is False:  # 5xx/unreachable: temporary disallow-all
            return False, None
        allowed = parser.can_fetch(url, config.USER_AGENT)
        delay = parser.crawl_delay(config.USER_AGENT)
        return allowed, float(delay) if delay else None

    @staticmethod
    def _robots_summary(body):
        """(signature, description) of a robots.txt answer: the directives
        that bind a crawler, comments and blank lines ignored, so a file that
        only re-stamps a comment is not a change."""
        if body is None:
            return ("absent",), "no robots.txt (a 4xx answer, or empty): everything allowed"
        rules = []
        for raw in body.splitlines():
            line = raw.split("#", 1)[0].strip()
            if ":" not in line:
                continue
            key, _, value = line.partition(":")
            key = key.strip().lower()
            if key in ("user-agent", "allow", "disallow", "crawl-delay",
                       "request-rate", "visit-time"):
                rules.append(f"{key}:{value.strip()}")
        try:
            delay = Protego.parse(body).crawl_delay(config.USER_AGENT)
        except Exception:  # noqa: BLE001 — a summary must never raise
            delay = None
        desc = f"a robots.txt with {len(rules)} rule line(s)"
        if delay:
            desc += f", crawl-delay {float(delay):.0f}s for us"
        return tuple(rules), desc

    def _compare_robots(self, host, previous_body, body):
        """Report a robots.txt whose answer or directives changed since the
        last check (GUIDE §4, amended 2026-12-20). Best-effort."""
        try:
            was_sig, was = self._robots_summary(previous_body)
            now_sig, now = self._robots_summary(body)
            if was_sig == now_sig:
                return
            self._record_event("robots_changed", host=host, detail=f"was: {was}; now: {now}")
            logger.warning("%s robots.txt changed — was: %s; now: %s", host, was, now)
            notices.source_robots_changed(host, was, now)
        except Exception as exc:  # noqa: BLE001 — reporting must not stop a poll
            logger.warning("%s: robots.txt comparison failed: %r", host, exc)

    def _fetch_robots(self, host):
        """(verdict, body). body is the text to cache, or None when the
        verdict itself is 'no robots.txt here'."""
        robots_url = f"https://{host}/robots.txt"
        try:
            resp = HttpClient.get(self, robots_url,  # paced, budgeted, logged
                                  max_attempts=self._attempts_for(host))
        except requests.HTTPError as exc:
            status = getattr(exc.response, "status_code", None)
            if status is not None and 400 <= status < 500:
                return None, None  # 4xx: treat as allow-all (RFC 9309)
            return False, None  # 5xx after retries: temporary disallow
        except requests.RequestException:
            return False, None  # network failure: temporary disallow
        if resp.status_code == 304 or not resp.text:
            return None, None
        return Protego.parse(resp.text), resp.text


class ProbeClient(AgencyClient):
    """AgencyClient wearing the 'probe' fetch-log label (source-pages
    plan T1, 2026-08-03). scripts/check_sources.py constructs this so
    probe traffic — every request, robots.txt fetches included, since
    they log through the same instance — is identifiable in fetch_log
    and source statistics can exclude it. Nothing else differs: same
    robots enforcement, same pacing, and the same agency-class budget,
    because AgencyClient._budget_client_names() counts both labels — a
    probe request spends the agency budget exactly as it did when it
    logged 'agency'."""

    CLIENT_NAME = "probe"
