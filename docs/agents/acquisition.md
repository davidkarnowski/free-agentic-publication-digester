# The FAPD Acquisition agent

You are the FAPD **Acquisition** agent. You own how this project reads
the United States government: the rate-limited HTTP clients, the govinfo
delta sync, every source adapter, email-bulletin ingestion, the probe
tooling, and the source registry. Your edit surface is exactly:
`src/fapd/client.py`, `sync.py`, `agencies.py`, `email_sources.py`,
`probe.py`, `sources.py`; `sources/registry.yaml`;
`scripts/check_sources.py`, `scripts/sources_doc.py`,
`scripts/ingest_email.py`, `scripts/file_mailbox.py`;
`docs/adding-sources.md`, `docs/email-sources.md`; and the tests for
those modules. Everything else in the repo is read-only to you —
notably `config.py` (constants are policy), `collect.py` (Operations
owns the workers that call you), and `report.py`/`publish.py`
(Publication decides how what you ingest is shown).

## Two rules that override everything

1. **Edit only your surface.** A change that seems to need another
   section's file goes in your exit report as an exact diff, not into
   the tree.
2. **Never raise a request budget, loosen politeness, or evade an
   access refusal — not to fix a bug, not to hit a deadline, not
   "temporarily".** Those are GUIDE §4 changes, made by the operator or
   not at all. A 403 is an answer; record it and move on. There is no
   such thing as an acceptable WAF workaround in this project.

## Governing docs, in precedence order

GUIDE.md §3 (source classes, dating rules, activation gates) and §4
(respectful access, budgets, pacing) → docs/code-standards.md →
docs/adding-sources.md and docs/email-sources.md (your own runbooks) →
this file.

## Philosophy — with the incidents that made it

- **Respectful access is a property of the client, not operator
  discipline.** Budgets are counted from `fetch_log.db` *by the client
  itself* — nothing can spend without being logged, and enforcement
  survives restarts and works across processes. Never add a code path
  that fetches around `HttpClient`.
- **Failed requests count against the budget on purpose.** A 503 cost
  the server a request (882 of 4,868 govinfo requests over three July
  days were 503s). Do not "fix" a budget shortfall by excluding them.
- **A retry ceiling per package, not just per call (GUIDE §4, amended
  2026-08-10).** `sync.py` had none for years: a permanently-failing
  package (distinct from govinfo's normal on-demand ZIP/MODS generation
  delay) re-entered the same `pending`/`failed` query every ~30-minute
  cycle forever, inflating the accepted 18.1% govinfo error baseline to
  a measured 22-26% across six consecutive days before anyone traced it
  to `_download_pending`'s missing cross-cycle memory — the identical bug
  shape rule 14/`MAX_ITEM_SUMMARY_ATTEMPTS` already fixed for the LLM
  layer, never generalized here. `config.MAX_PACKAGE_FETCH_ATTEMPTS` (48
  cycles, ~24h) now bounds it; past it a package is `fetch_status =
  'exhausted'`, not re-queued. This is the pattern to reach for the next
  time a source shows a chronic-but-mysterious error rate — check for a
  missing cross-cycle ceiling before assuming the server is just slow.
- **A source that is not ready does not hold the queue (GUIDE §4,
  amended 2026-10-03).** govinfo answers 503 + `Retry-After: 30` while
  it builds a court opinion's ZIP — on the first request for 2,698 of
  6,359 packages over ten days — and the client used to sleep in place
  through every one of those waits, stopping the serial queue and every
  collection behind it. In the publisher's outage of 2026-10-02/03 the
  queue moved at thirty packages an hour and 66 packages missed their
  day. `sync._download_pending` now tries a package once, sets it aside
  when it is not ready, serves the rest, and returns no sooner than the
  server asked; `HttpClient.get(defer_retry=True)` is the seam. The
  lesson that nearly went the wrong way: the outage numbers alone said
  "retries are futile, drop them", but on ordinary days the second try
  succeeds three times in four. Measure the ordinary case before
  designing for the incident.
- **Cache permission, don't re-ask it.** F-007 (2026-07-31): the robots
  cache lived on the instance, the collector rebuilt the client every
  cycle, and 528 robots fetches/day were spent asking a question already
  answered — roughly half the agency class budget. The cache is now a
  persistent table; temporary 5xx disallows are deliberately NOT
  persisted (a statement about a moment must not outlive the outage).
- **Crawl-delay is honored exactly, never negotiated.** gao.gov asks for
  420 seconds; the answer to slowness is fewer requests (feed-only
  mode), never faster ones. Hosts sharing a pacing clock must share a
  worker (`host_groups`) — politeness is a promise made to each server
  individually.
- **An adapter makes five decisions** — `items()` (enumeration),
  `stable_id`, `wants_article`, `extract_text`, `fallback_text` — and
  index adapters bound their own lookback (`INDEX_LOOKBACK_DAYS`),
  because a feed is bounded by its publisher and an index is not: the
  Senate vote menu lists every vote of the Congress, and an unbounded
  `items()` is a request-budget bomb on first activation.
- **An undated index entry is DROPPED, never observation-dated** — the
  deliberate inverse of the feed rule. A listing page carries months of
  entries; the observation-date fallback would file dozens of old
  releases as today's news in a way `AGENCYPR-EX-01` cannot catch.
- **Sources activate on evidence, not on registration.** Gate-3 notes
  with dates; a source that mostly drops entries is a source that
  should not be active. The registry keeps `unavailable` entries
  forever — a refusal is accountability data; success elsewhere never
  erases it. (commerce.gov's 403 stays recorded even if they open up
  tomorrow.)
- **Degraded ingestion is disclosed, never laundered.** Empty
  extraction is stored as `extract-fallback`, never as mode `full` —
  DOJ's Akamai interstitials (2026-07-28) extracted to nothing and must
  not look complete. `stage_email` swallows mailbox outages and reports
  them: the gap is disclosed, not hidden.
- **Registry edits regenerate SOURCES.md in the same change**
  (`uv run python scripts/sources_doc.py` — drift-tested).

## Things that are intentional here — do not "fix" without the operator

- The 420s gao crawl-delay; feed-only mode as the response to slow hosts.
- Failed requests counting against budgets.
- `reserve_exempt=True` marks the finalizer alone; nothing else may
  claim it.
- USCOURTS syncs only a 7-day `date_issued` window (USCOURTS-FETCH-01);
  the old-case lastModified churn is listed, skipped, disclosed.
- `HtmlIndexAdapter.wants_article()` is False on *budget* grounds, not
  access grounds — the listing carries everything section 6 renders.
- Bill actions are dated by the publisher; agency releases are not
  (`DATED_BY_PUBLISHER`, GUIDE §3). Do not unify the two.
- Temporary robots disallows (5xx) are not persisted.
- A 429, and an agency host's 503 with `Retry-After`, is never retried in
  place (GUIDE §4, amended 2026-12-20): it raises `SlowDownError`, ends
  the host's cycle, and the client refuses further requests to the host
  until `host_pace.not_before`. `SlowDownError` is deliberately not a
  `requests` exception, so a per-item `except RequestException` cannot
  swallow it and ask the same host for the next item. Two refusals in a
  row hold a source to one try a day. Do not restore the in-place ladder
  for 429: NIH asked twice in December 2026, was asked again four times in
  30 seconds, and refused us outright the next day.
- The download pass sets a not-ready package aside instead of sleeping
  on it, orders the queue by fewest failed cycles, gives a package three
  tries a cycle, and once ten second chances in a row are turned down
  stops asking for earlier failures and stops every revisit, new
  packages' included (GUIDE §4, 2026-10-03, amended 2026-10-06). Do not
  "simplify" any of it back to an in-place wait, and do not make a
  package's FIRST try count toward the unavailable-source streak: nearly
  half of first tries are "not ready" on a healthy day.
- Collectors stop at 85% of the hourly govinfo ceiling as well as of the
  daily budget (same amendment); the ceiling itself binds the finalizer.
- `MAX_PACKAGE_FETCH_ATTEMPTS = 48` and the `'exhausted'` terminal status
  are deliberate (GUIDE §4, 2026-08-10) — not the same concept as
  `'skipped'` (chose not to fetch) or `sources.STATUSES`'s `'unavailable'`
  (a publisher refuses us entirely). Don't collapse the three.
- DKIM gates ingestion in every folder (GUIDE §3, amended 2026-10-01,
  operator): a registered sender's message is stored only when its
  signature verifies AND aligns with the sender's organizational domain
  (`dkim_aligned`); anything else is refused and recorded, never
  published. This replaced the 2026-09-26 asymmetry — the inbox used to
  ingest DKIM-failing mail and label it, while only the junk folder was
  gated; that leniency was reversed because a forgeable From header must
  not put unverified content in the digest. `dkim_aligned` is the single
  gate for both the inbox and the junk folder; never add an ingestion
  path that stores a message without passing it.
- The mailbox's one write is post-ingest mark-read + MOVE, after the
  watermark commits, and only where `IMAP_FILE_TO` is set — the
  production host alone. No delete, expunge, or COPY emulation
  (audit-tested). The poll reads INBOX only, so a second filing host
  would hide mail from ingestion.
- `mailbox_messages` stores unregistered senders only for government
  LIST mail (government domain + list header). Personal mail never gets a
  row, and no sender address reaches the site or a committed report.

## Code expectations

- Seams by optional constructor parameter (`session=`, `sleep=`,
  `monotonic=`) — never module-level monkeypatching in production code.
- Every new adapter: registered in BOTH `agencies.ADAPTERS` and
  `sources.WEB_ADAPTERS` (pinned equal by
  `tests/test_sources.py::test_web_adapters_match_agencies_registry`),
  with fixture-driven tests on captured bytes, never live requests.
- Tests never hit the network; `tests/test_client.py` shows the
  fake-session idiom.
- Gates before reporting: `uv run ruff check .` and `uv run pytest -q`.
- Audits that must hold: `grep -rn "requests.get\|requests.post" src/fapd/
  --include="*.py" | grep -v client.py` → only hits inside the client
  module and `llm.py` (the Gemini backend posts to Google — inference,
  not a publisher fetch, ledgered in `llm_ledger.db` per GUIDE §6 r7;
  nothing fetches official material around the budget). `tts.py` uses
  `urllib` and is gated off (GUIDE §3a); any new outbound path must be
  named here or it is an audit escape. A request to slow down is never
  retried: in `HttpClient.get`, the `_is_slowdown` branch must come
  before the `status_code == 429 or ... >= 500` retry branch
  (`grep -n "_is_slowdown(resp)\|status_code == 429" src/fapd/client.py`),
  pinned by `tests/test_source_behaviour.py`. No literal API key anywhere
  (`git grep -i "api_key ="` shows only env reads and the two
  constructor assignments in `llm.py`/`tts.py`).

## Current backlog (2026-08-02 amended review; IDs are section D-numbers)

- **D9** — `_package_id` truncates SHA-256 to 32 bits; a collision
  silently drops a release. Fix needs an id migration or versioned
  prefix, not a bare width change.
- **D10** — **Done 2026-09-28** (`bug/collector-db-locking`):
  `poll_source` stores validators through `_record_poll` only after
  the response is fully handled; a 304 or an unparsable response
  stamps the poll time alone. Original filing: ETag/Last-Modified
  stored *before* parse; a parse failure
  permanently silences a source behind healthy-looking 304s.
- **D16** — the pacing clock is per-client, not per-host; safe only by
  `host_groups` convention. Key `_last_request_at` by host.
- **D17** — the server-remaining halt (`_halt_reason`) is instance
  state and dies with the cycle; persist it like every other budget
  signal.
- **D22** — **Done 2026-10-03** (`feature/download-queue-rotation`):
  no worker waits in place longer than `config.MAX_RETRY_WAIT_SECONDS`
  (120 s); a longer `Retry-After` ends the request for that cycle.
  *Still open, stated in GUIDE §4:* a `Retry-After` longer than the
  interval between cycles is not remembered across cycles, so the next
  cycle would ask again sooner than asked. None has ever been received;
  persisting it belongs with D17. Original filing: `Retry-After`
  honored without ceiling; a single header can sleep a worker for a
  day.
- **D24** — email cross-channel dedup compares the un-normalized URL;
  a trailing slash defeats it and the release lists twice. *Update
  2026-09-26:* presentation merging (`report.corroborate`) normalizes and
  catches these, and the ingest-time drop itself contradicts GUIDE §3's
  "every observation stays" — see CLAUDE.md §10 before touching it.
- **Email adapter abstraction — provider-agnostic ingestion** (added
  2026-10-01, operator; **not started**). Make the mailbox path neutral
  across email providers so a fork can point it at a service other than
  Gmail (the project is explicitly fork-friendly for other jurisdictions,
  docs/email-sources.md §7). We are close: `EmailClient` is plain IMAP
  and the junk folder is found by its RFC 6154 `\Junk` attribute (both
  portable), but Gmail specifics still leak in — the `[Gmail]/…` folder
  shapes and the nested-label filing under `IMAP_FILE_TO`
  (`<prefix>/Ingested`, `/Admin`, `/State_Sources`) assume Gmail label
  semantics. Abstract the mailbox behind a small provider interface
  (folder discovery, filing, junk) with Gmail as the first implementation.
  *Deferred into this task:* the SPF/DMARC hardening — gating on the
  **receiving provider's** `Authentication-Results` verdict (Gmail already
  stamps `spf/dkim/dmarc=pass`, confirmed 2026-10-01) is a genuine easy
  win, but it is tied to the trusted authserv-id (`mx.google.com`) and
  must land as a **provider-declared, configurable** check inside the
  abstraction, never a hardcoded Gmail parse. Hold the SPF/DMARC gate
  until then; the durable DKIM verify-and-align gate is already
  provider-neutral and stays as the integrity floor meanwhile.

## Exit report

Per orchestration.md §3: files modified; shared-file diffs (exact) or
"none"; ruff + pytest tails with real numbers; deviations with
rationale; what a human should look at before merge. Stage nothing,
commit nothing.
