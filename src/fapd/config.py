"""Central configuration. Secrets come from .env; access-policy constants
are code, per GUIDE.md §4 — respectful access is a property of the client,
not operator discipline."""

import os
from pathlib import Path
from zoneinfo import ZoneInfo

from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = PROJECT_ROOT / "data"
RAW_DIR = DATA_DIR / "raw"
# GUIDE §5 (amended 2026-11-03): raw downloads are a working cache. A file is
# deleted once its text is extracted at the current extractor version and
# this many days have passed since it was fetched; its sha256 and size stay
# in `packages`. RAW_PRUNE_MAX_PER_CYCLE bounds one collector cycle's work.
RAW_RETENTION_DAYS = int(os.environ.get("FAPD_RAW_RETENTION_DAYS", "30"))
RAW_PRUNE_MAX_PER_CYCLE = int(os.environ.get("FAPD_RAW_PRUNE_MAX_PER_CYCLE", "2000"))
DIGEST_DIR = PROJECT_ROOT / "digests"
SITE_DIR = PROJECT_ROOT / "site"

# .env must load before any os.environ read below — a value set only in
# .env is otherwise silently ignored (bug found 2026-07-30: SITE_BASE_URL
# was read above this line and never saw .env).
load_dotenv(PROJECT_ROOT / ".env")

# Absolute base URL for published machine surfaces (sitemap <loc>, feed
# links, robots Sitemap directive, llms.txt) — e.g. "https://fapd.info".
# Empty (default) emits root-relative paths, correct for local viewing and
# domain-root hosting. Sitemaps and robots Sitemap directives formally
# require absolute URLs.
SITE_BASE_URL = os.environ.get("SITE_BASE_URL", "").rstrip("/")

API_BASE = "https://api.govinfo.gov"
BULKDATA_BASE = "https://www.govinfo.gov/bulkdata"

# GUIDE.md §4: ~1% of GPO's permitted rate. Do not raise without a GUIDE change.
MAX_REQUESTS_PER_SECOND = 1.0
# Raised 2,000 -> 6,000 on 2026-07-31 (operator-authorised, GUIDE §4
# amended with the evidence): api.data.gov documents 1,000 requests per
# HOUR per key and answers 429 above it; we have never received a 429, and
# at 2,000/day we averaged ~83/hour, about 8% of the allowance. The daily
# figure is bounded by MAX_GOVINFO_REQUESTS_PER_HOUR below, which is what
# actually keeps us away from the publisher's limit.
MAX_REQUESTS_PER_DAY = 6000

# GUIDE.md §4: a sync with no stored watermark must NOT walk open-ended history
# (BILLS alone is ~289k packages). First pull starts at now minus this window;
# anything older is a deliberate, throttled bulkdata backfill.
INITIAL_SYNC_LOOKBACK_DAYS = 3

# An index is not a feed (GUIDE §3): a feed is bounded by its publisher,
# an index can list an entire congressional session. Adapters reading an
# index bound themselves to this window before the per-item article
# fetch — otherwise first activation buys hundreds of requests' worth of
# items the dating rule then excludes as backfill.
INDEX_LOOKBACK_DAYS = 7

REQUEST_TIMEOUT = 30  # seconds
MAX_ATTEMPTS = 5  # total tries per request, including the first
BACKOFF_BASE_SECONDS = 2.0  # 2, 4, 8, 16 between retries
# If the server reports fewer remaining requests than this, something is very
# wrong with our usage pattern (our budget is ~1% of theirs) — halt the client.
MIN_SERVER_REMAINING = 1000

FETCH_LOG_DB = DATA_DIR / "fetch_log.db"
PIPELINE_DB = DATA_DIR / "fapd.db"
LOG_DIR = DATA_DIR / "logs"
CAPTURE_DIR = DATA_DIR / "captures"  # content-addressed raw bytes (gitignored)
MANIFEST_DIR = PROJECT_ROOT / "provenance" / "manifests"  # committed
SOURCES_REGISTRY = PROJECT_ROOT / "sources" / "registry.yaml"

# GUIDE §3/§4: agency newsrooms get their own daily request bucket so agency
# crawling can never consume the govinfo budget (or vice versa).
# Raised 500 -> 1500 on 2026-07-31 (operator-authorised: "at least hourly
# update cycles as long as we aren't violating any bot/server restraints
# set by source servers", GUIDE §4 amended with the evidence). Hourly
# across the active hosts is ~24 requests per host per day — one an hour.
# No publisher declares a daily cap: robots.txt has no such directive,
# and none of ours sets Request-rate or Visit-time. What they DO declare
# is crawl-delay, which is spacing, and which we honor exactly and
# separately (gao.gov 420s, fda.gov 30s, fema.gov 15s, justice.gov and
# odni.gov 10s, ftc.gov 5s). The raise was made only after removing the
# waste it would otherwise have paid for — see F-007, the robots cache.
#
# Raised 1500 -> 3000 on 2026-08-06 (operator-authorised, GUIDE §4
# amended with the evidence). Production reached 1,287 agency requests
# that day against a collector ceiling of 1,275 (85% of 1,500; the rest
# is the EOD reserve) and refused to poll three newly activated sources.
# Re-measured before raising: no host declares Request-rate or
# Visit-time — there is no publisher cap to approach — and across seven
# days each host received ~42-46 requests a day, about one every 33
# minutes. Zero 429s from any government host in the project's history
# (the 178 on record are all web.archive.org, its own budget). At ~29
# requests per source per day this carries ~88 sources against 27 still
# planned. Per-host pacing is unaffected: crawl-delay is enforced by the
# client per host, so a bigger daily number buys breadth, never speed.
MAX_AGENCY_REQUESTS_PER_DAY = 3000

# Hourly ceiling (GUIDE §4, added 2026-07-31). api.data.gov — the shared GSA
# service govinfo runs on — documents 1,000 requests per hour per key and
# answers 429 when it is exceeded. We have never seen a 429. This ceiling
# began as half of what the key permits, enforced from the fetch log so it
# holds across processes, and it is what makes a larger DAILY budget safe:
# the day can grow without any hour approaching the publisher's stated limit.
# Raised 500 -> 800 on 2026-09-18 (operator-authorised, GUIDE §4 amended
# with the evidence). api.data.gov documents 1,000 requests per hour per
# key; in 110,304 govinfo requests across the project's life we have had
# zero 429s, including one hour that reached 714. This is 80% of the
# documented allowance and is now the limit that actually governs — the
# per-cycle download cap below was binding before it, which cost the
# digest content it had already been told about.
MAX_GOVINFO_REQUESTS_PER_HOUR = 800
# Packages one collector cycle may download per collection. Raised 50 ->
# 350 on 2026-09-18 with the ceiling above. Federal courts publish in an
# evening burst: the highest demand ever seen in one 30-minute cycle is
# 346 packages (2026-09-12), against a cap of 50 that allowed about 100 an
# hour. The queue that left behind survived to midnight, where the
# finalizer drained it in bulk — 76% of the digest's wall time — and the
# day's listing was written before those rows were journaled, so a fifth
# of each day never appeared on the page at all.
#
# The cap is deliberately kept rather than removed: an unbounded drain is
# a request-volume bomb on a listing surge (USCOURTS listed 9,401 packages
# in one window during the first sync). It is simply set above observed
# demand, so MAX_GOVINFO_REQUESTS_PER_HOUR is what binds. A cycle that
# wants more than the ceiling allows is paced into the next one, which is
# hours before the day closes.
GOVINFO_DOWNLOADS_PER_CYCLE = 350
# A source that is not ready does not hold the queue (GUIDE §4, amended
# 2026-10-03, operator-authorised on evidence). govinfo builds a court
# opinion's ZIP on demand and answers 503 with Retry-After: 30 until the
# file exists. Over the ten days to 2026-10-03, 2,698 of 6,359 USCOURTS
# packages got that answer on the first request. The second request, 30
# seconds later, succeeded 74% of the time; the third, fourth and fifth
# succeeded 34%, 21% and 14%. The client used to sleep in place through
# every one of those waits, so each package that was not ready stopped the
# whole download queue behind it. In the publisher's outage of
# 2026-10-02/03 the second request succeeded 13 times in 303, the queue
# moved at about thirty packages an hour, and 66 packages arrived after
# their day's digest had frozen.
#
# A download is now tried once, set aside when the server says it is not
# ready, and revisited after the rest of the queue — never sooner than the
# server asked. Three tries per package per cycle, down from five: fewer
# requests, and the tries that carry the yield. A package still not ready
# after them is tried again next cycle, as before.
GOVINFO_DOWNLOAD_TRIES_PER_CYCLE = 3
# What "unavailable" means, as distinct from "still building a file": this
# many second chances in a row turned down. A second chance is any try
# after the first — a revisit this cycle, or the first try of a package
# that already failed an earlier cycle. On an ordinary day second chances
# succeed about three times in four, so ten refusals in a row is not bad
# luck (about one chance in a million); in the 2026-10-02/03 outage they
# failed nineteen times in twenty. When the streak is reached the pass
# stops for that collection and the queue waits for the next cycle, so an
# outage costs the publisher a handful of probes per cycle instead of
# several requests for every stuck package. A package's FIRST try never
# counts toward the streak and is never skipped because of it: a new
# document is always asked for once.
SOURCE_UNAVAILABLE_STREAK = 10
# The longest any worker waits in place because a server asked it to
# (Retry-After). A longer request is honored by not asking again this
# cycle. Every Retry-After on record is 30 seconds; the cap exists so that
# one header from one server can never park a worker — or the end-of-day
# run, which waits for every host — for an hour (review item D22).
MAX_RETRY_WAIT_SECONDS = 120
# A request to slow down is obeyed at once, by the whole host (GUIDE §4,
# amended 2026-12-20, operator). A 429, or an agency host's 503 with
# Retry-After, is never retried in place: the host's polling interval
# doubles per signal, up to this many hours, and steps back one halving per
# SLOWDOWN_CLEAN_POLLS clean polls in a row. NIH asked twice and was asked
# again four times in 30 seconds; the next day it refused us outright.
SLOWDOWN_MAX_INTERVAL_HOURS = 24
SLOWDOWN_CLEAN_POLLS = 3
# A source whose feed or index answers one of these this many times in a
# row is held: polled at most once per SOURCE_HOLD_RECHECK_HOURS, never by
# another path, until the operator rules (GUIDE §4, same amendment). Two,
# not one: Justice answered a burst of 403s on 2026-12-03/04 and was back
# the next day.
REFUSAL_STATUSES = (401, 403, 451)
SOURCE_HOLD_AFTER_REFUSALS = 2
SOURCE_HOLD_RECHECK_HOURS = 24
# A source whose feed or index cannot be read (a server error, no answer, an
# unreadable body) this many polls in a row is reported to the operator
# (GUIDE §4, amended 2026-12-27). The first one (operator): in the 30 days
# before, 9 of 34,581 agency polls failed this way, so each is news.
SOURCE_FAILING_NOTICE_AFTER = 1
# The longest wait for a failing host, as a multiple of its interval. Shorter
# than the 8x of a refusal, so a feed that comes back is read again within
# about two hours (operator, 2026-12-27); each poll is one request meanwhile.
SOURCE_FAILING_MAX_BACKOFF = 2
# A failing record older than this no longer limits requests to its host: the
# source was retired, or nothing has polled it since.
SOURCE_FAILING_STALE_HOURS = 48
# Reserved for the end-of-day finalizer. Collectors stop at this fraction of
# the daily budget; only the finalizer may spend the remainder. On
# 2026-07-30 the collectors spent all 2,000 govinfo requests on backlog and
# the finalizer then could not sync the day it was finalizing.
#
# Since 2026-10-03 the same fraction is held back from every HOUR (GUIDE §4
# amendment of that date): collectors stop at 85% of the hourly govinfo
# ceiling, 680 of 800. On 2026-10-03 a collector cycle still in flight
# when the day closed shared the hour with the finalizer, the two reached
# 800 together at 04:14 UTC, and the finalizer's sync stopped after 113
# downloads. The ceiling itself is unchanged and still binds the finalizer.
EOD_BUDGET_RESERVE_FRACTION = 0.15
# GUIDE §7: bump when the text-normalization/extraction logic changes;
# text_sha256 values are only comparable within one normalizer version.
NORMALIZER_VERSION = 1
# Wayback Save-Page-Now corroboration budget (its own tiny bucket).
MAX_WAYBACK_REQUESTS_PER_DAY = 100
# Save-Page-Now submissions are PAUSED (operator, 2026-09-18), pending an
# approach to the Internet Archive explaining who we are and asking whether
# they want our traffic at all. Two reasons, and the second is ours to fix:
# the Archive has been saying publicly that automated submissions are
# hurting them, and our own numbers say we are taking without getting —
# 1,699 submissions since 2026-07-28 produced 571 snapshots, and every
# single request since 2026-09-13 has failed (HTTP 500, then 429). A failed
# submission also walks the five-step retry ladder, so each one costs the
# Archive five requests, not one.
#
# Nothing load-bearing stops. Wayback corroboration is best-effort and
# never blocking (GUIDE §7); captures already recorded keep their snapshot
# URLs and stay verifiable; the manifest hash chain and git history, which
# are the primary witnesses, are untouched. What is lost is a second
# witness on NEW captures, and PROVENANCE.md and the published methods page
# now say so with this date.
#
# Set FAPD_WAYBACK_ENABLED=1 to resume. Do that only after the Archive has
# been asked and has answered. The gate is WaybackClient.save(), so it
# holds for every entry point — supervisor, finalizer, and the manual
# ingest script alike — not just the one script that carries --no-wayback.
WAYBACK_ENABLED = os.environ.get("FAPD_WAYBACK_ENABLED", "") == "1"
LLM_LEDGER_DB = DATA_DIR / "llm_ledger.db"

# GUIDE §6 rule 6: tiered models — cheap map tier, strong compose tier.
# The LLM layer is backend-pluggable (§6 rule 7, amended 2026-07-30):
#   "cli" — the `claude` CLI (headless), billed to the operator's plan;
#   "api" — the Anthropic API (ANTHROPIC_API_KEY), for hosted/VPS runs;
#   "gemini" / "google" — Google AI Studio (GOOGLE_GEMINI_API_KEY).
LLM_BACKEND = os.environ.get("LLM_BACKEND", "cli").strip().lower()
# The one backend we hop to when the primary trips the per-run breaker
# (GUIDE §6 r7 explicit failover). Unset = no failover anywhere, which is
# the behaviour every run had before 2026-09-05. Since 2026-09-27 every
# inference caller passes it: the finalizer (run_pipeline.py, digest.py)
# uncapped, the continuous AnalyzeWorker behind the reserve below.
LLM_BACKEND_FALLBACK = os.environ.get(
    "LLM_BACKEND_FALLBACK", "").strip().lower() or None
# The finalizer reserve (GUIDE §6 r7, amended 2026-09-27). Every inference
# caller may fail over now, but callers other than the finalizer may spend
# at most LLM_FALLBACK_COLLECTOR_SHARE of the fallback's daily call
# allowance (rolling 24 h, counted from the ledger). The default allowance
# is the Gemini free tier's measured ~20 requests a day (August 2026);
# raise it in .env on a paid tier. Share 0 restores finalizer-only failover.
LLM_FALLBACK_DAILY_CALLS = int(os.environ.get("LLM_FALLBACK_DAILY_CALLS", "20"))
LLM_FALLBACK_COLLECTOR_SHARE = float(
    os.environ.get("LLM_FALLBACK_COLLECTOR_SHARE", "0.5"))


def collector_fallback_budget():
    """Fallback calls a non-finalizer caller may spend in 24 hours."""
    return max(0, int(LLM_FALLBACK_DAILY_CALLS * LLM_FALLBACK_COLLECTOR_SHARE))
MAP_MODEL = "haiku"
COMPOSE_MODEL = "opus"
# Tier alias -> concrete model, per backend. Env-overridable so models can
# be tried without code edits; a name not in the table passes through
# unresolved, so a caller may pin a concrete model id directly.
LLM_MODELS = {
    "cli": {
        "haiku": os.environ.get("FAPD_MAP_MODEL_CLI", "haiku"),
        "opus": os.environ.get("FAPD_COMPOSE_MODEL_CLI", "opus"),
    },
    "api": {
        "haiku": os.environ.get("FAPD_MAP_MODEL_API", "claude-haiku-4-5-20251001"),
        "opus": os.environ.get("FAPD_COMPOSE_MODEL_API", "claude-opus-5"),
    },
    "gemini": {
        "haiku": os.environ.get("FAPD_MAP_MODEL_GEMINI", "gemini-2.5-flash"),
        "opus": os.environ.get("FAPD_COMPOSE_MODEL_GEMINI", "gemini-2.5-flash"),
    },
    "google": {
        "haiku": os.environ.get("FAPD_MAP_MODEL_GEMINI", "gemini-2.5-flash"),
        "opus": os.environ.get("FAPD_COMPOSE_MODEL_GEMINI", "gemini-2.5-flash"),
    },
}
# API-backend response cap. On models with extended thinking on by default
# the cap covers thinking + text together, so it is deliberately generous.
LLM_MAX_OUTPUT_TOKENS = 16000
# Transient-retry ladder for verifiably ZERO-BILLED failures only (plan
# 2026-08-24, BUG-1; GUIDE §6 r14's "retries are the expensive path" is
# untouched because these attempts cost nothing). Total calls per
# completion, and the cap on how long one wait may be — the provider's
# own hint ("Please retry in 37s", Retry-After) is honored up to the cap,
# else 2**attempt seconds. 2026-08-16..24 the ladder was two calls ~1 s
# apart against a quota asking for 3-40 s: eight halted finalizers.
LLM_TRANSIENT_ATTEMPTS = int(os.environ.get("FAPD_LLM_TRANSIENT_ATTEMPTS", "3"))
LLM_RETRY_MAX_WAIT_S = int(os.environ.get("FAPD_LLM_RETRY_MAX_WAIT_S", "60"))
# GUIDE §6 r8 (operator ruling 2026-08-02): NO standing daily token cap —
# this is an on-demand THROTTLE. Unset (the default) means unlimited; set
# an input-token integer on the box to engage backpressure: a call that
# would start past the day's ledger-counted figure pauses like an HTTP
# budget stop (queued to the next day, disclosed, never silent). Counted
# from the ledger so it holds across processes and nothing bypasses it.
DAILY_TOKEN_THROTTLE = int(os.environ.get("FAPD_DAILY_TOKEN_THROTTLE", "0")) or None
# Per-call prompt-size guard (review R1/D3, standing policy regardless of
# the throttle): compose_day builds its prompt from every summary of the
# day, so a runaway day must fail one call loudly rather than ship an
# unbounded prompt. ~150K tokens' worth of characters — several times any
# measured day, under the model context ceiling.
LLM_MAX_PROMPT_CHARS = 600_000
# GUIDE §2 opinion-agnostic lexicon — THE canonical banned-term list.
# Single source of truth (review D8): every prose prompt restates it from
# this constant and report's render-time gate compiles its scan regex
# from it, so the two enforcement layers cannot drift. It binds ONLY our
# generated prose — official titles and summaries are quoted verbatim and
# never gated (GUIDE §2 scope amendment, 2026-08-02). Phrases tolerate
# any whitespace between words. Editing this list is a prompt change for
# every surface at once: bump EVERY prompt version below (§3a).
BANNED_TERMS = (
    "landmark",
    "controversial",
    "historic",
    "unprecedented",
    "sweeping",
    "radical",
    "extreme",
    "momentous",
    "alarming",
    "in an attempt to",
    "aims to appease",
    # Plain-register evaluative framing (the plain-speak layer's failure
    # modes) — GUIDE §2 plain-language rules.
    "red tape",
    "crackdown",
    "cracks down",
    "slams",
    "loophole",
)

# Bump when summarization prompts change; stored per summary row (§6 rule 5).
# v2: banned-term list generated verbatim from BANNED_TERMS (review D8).
PROMPT_VERSION = 2
# Plain-speak layer versions independently (§6 rule 9): phrasing iterations
# never regenerate factual summaries. v2: full banned list from BANNED_TERMS.
PLAIN_PROMPT_VERSION = 2
# Day-in-Review compose prompt versions independently for the same reason.
# v2: adds the judicial paragraph (J1). v3: full banned list from
# BANNED_TERMS — the compose model was told 10 of 16 terms (review D8).
COMPOSE_PROMPT_VERSION = 4  # v4 2026-08-06: observation framing — counts are observations, never "issued today"
# The short Day in Review (GUIDE §3a, 2026-09-28): a separate prompt for
# a day where nothing passed a summary rule. Versions independently so
# iterating on it never regenerates the ordinary Day in Review.
SHORT_REVIEW_PROMPT_VERSION = 1
# Section quick-read synopses version independently (§3a).
# v2: full banned list from BANNED_TERMS.
SECTION_PROMPT_VERSION = 2
# Section discovery-key tags (§6 rule 12a): independently versioned,
# cheap tier, one batched call per digest day. v2: full banned list.
TAG_PROMPT_VERSION = 2
# Developer-insight suggestions (§3a): dev-facing surface, one cheap-tier
# call per EOD over the run's own metrics — never document content.
# v2 (2026-10-07): the prompt states what is normal by design, forbids
# invented baselines and the proposals CLAUDE.md §13 reserves for the
# operator, and asks for neutral public wording; the metrics gained the
# errors' status split, a measured seven-window baseline, the day's
# package outcomes and each coverage day's calendar and layer outcomes;
# a suggestion citing a figure absent from the metrics is withheld.
INSIGHT_PROMPT_VERSION = 2

#: The nightly security sweep (host-side, read-only) writes one JSON
#: file; the insight report renders it. The path is a bind mount the
#: backend sees read-only — the finalizer must never be able to edit the
#: evidence it reports on.
SECURITY_SWEEP_PATH = os.environ.get(
    "FAPD_SECURITY_SWEEP_PATH", "/app/security/security-sweep.json")

#: A sweep older than this is reported as "did not run", never rendered
#: as if it were today's. This is the F-021 shape: a green report
#: describing a run that never happened is worse than no report.
SECURITY_SWEEP_STALE_HOURS = int(
    os.environ.get("FAPD_SECURITY_SWEEP_STALE_HOURS", "26"))

#: Bumping this regenerates the security summary layer only.
#: v2 (2026-10-07): the model reads the night's triage (new, standing,
#: cleared) beside the sweep, may name nothing the data does not name,
#: and its reply passes insight.ungrounded() or is withheld. v1 tied a
#: scan to a hosting provider the sweep never names, and called base
#: images already past their age threshold "approaching" it.
SECURITY_PROMPT_VERSION = 2

#: Nights of earlier verdicts the private report compares against: how
#: long a verdict has been open, what cleared, and which SSH login
#: addresses are new. Each night keeps a small record beside its report.
SECURITY_HISTORY_NIGHTS = 30

#: The rendered security section is PRIVATE (CLAUDE.md §13: operational
#: security posture — certificates, host patch state, authentication-
#: failure counts, detection thresholds — is not public-repository
#: content, operator ruling 2026-09-29). The finalizer writes it here, a
#: gitignored, host-durable directory the evidence commit never stages,
#: kept apart from the public insight report under provenance/runs/. An
#: operator can point this at a bind-mounted host path via the env var.
INSIGHT_SECURITY_DIR = Path(os.environ.get(
    "FAPD_INSIGHT_SECURITY_DIR", str(DATA_DIR / "ops-security")))
# Source-page surfaces (§3a, 2026-08-03): assessment = our measured
# ingestion relationship, refreshed at 30 days or on a health-label
# change; description = what the source is, regenerated only when its
# registry entry changes. Both cheap tier, batched, lexicon-scanned
# before storage.
SOURCE_ASSESS_PROMPT_VERSION = 1
SOURCE_DESC_PROMPT_VERSION = 1
SOURCE_ASSESS_MAX_AGE_DAYS = 30
PLAIN_MODEL = MAP_MODEL  # restatement is compression work — cheap tier
MAX_PLAIN_BATCH_ITEMS = 25  # inputs are stored summaries (~170 tokens each)
# Retries escalate isolation in groups before falling back to one call per
# item. Every call re-pays the backend's fixed prompt overhead (~25K tokens),
# so retrying singly is the expensive path: measured 2026-07-29, 25
# single-item plain retries cost 645,778 input tokens — 42% of that day's
# spend — to recover items the first pass had merely truncated away.
MAX_RETRY_BATCH_ITEMS = 5
# Ceiling on single-item retries per run (GUIDE §6, added 2026-07-31). The
# CLI backend costs ~29K input tokens per call whatever the payload, so a
# single retry buys one ~800-token summary for the price of a full batch.
# Measured 2026-07-30: 366 single retries burned 10,860,137 input tokens —
# 62% of that day's spend. Past this ceiling an item is left unsummarized
# and disclosed by the coverage accounting, which is what it is for.
MAX_SINGLE_RETRIES_PER_RUN = 12
# ...and a per-ITEM ceiling, because the per-run one resets every cycle.
# The collector runs analyze every 15 minutes for each pending date, so a
# permanently unsummarizable item was retried indefinitely: on 2026-07-31
# that produced 1,345 single retries and 39.7M input tokens, 60% of the
# day. After this many attempts an item is left unsummarized and
# disclosed by the coverage accounting, which is what rule 14 intends.
# Enforced in BOTH places that pick pending work — collect.pending_items
# (the collector's trigger) and analyze.run / run_plain (the finalizer
# and manual runs); until 2026-08-24 only the first honored it, so the
# EOD re-bought every exhausted item nightly. A batch call that raises
# LLMError now advances every item in it; a ProviderUnavailableError
# (the vendor's failure, GUIDE §6 r15) advances none.
MAX_ITEM_SUMMARY_ATTEMPTS = 3

# GUIDE §6 rule 14a (incident 2026-08-08, CREC-2026-07-13-pt1-PgH4403,
# "extreme"): ceiling on corrective rewrites for an item whose STORED
# summary tripped the render-time lexicon gate — a different failure
# class and a different ceiling than MAX_ITEM_SUMMARY_ATTEMPTS above
# (that one is for a call that never returned a usable summary at all).
# Kept low deliberately: a corrective call carries the full source text
# plus error context, a materially more expensive intervention per
# attempt than an ordinary retry.
MAX_LEXICON_CORRECTION_ATTEMPTS = 2

# GUIDE §4 amendment 2026-08-10: sync.py had no cross-cycle retry ceiling
# for package downloads, so a permanently-stuck package (distinct from
# govinfo's normal on-demand ZIP/MODS generation delay) was re-attempted
# every ~30-minute cycle forever, inflating the accepted 18.1% baseline
# govinfo error rate (2026-07-31) to a measured 22-26% (2026-08-04..09).
# ~24 hours of cycles is a generous grace period before calling a package
# a disclosed gap rather than still-generating.
MAX_PACKAGE_FETCH_ATTEMPTS = 48

# The same ceiling one layer up (2026-08-24): extract.run caught a parser
# exception, rolled back, and wrote nothing, so a package whose raw file
# is not parseable re-entered pending_packages() every govinfo cycle
# forever — FR-1995-01-04, a 1995 issue re-listed by a lastModified churn
# on 2026-08-06, was re-parsed every ~30 minutes for eighteen days. Low
# on purpose: extraction is local and deterministic, so five identical
# failures on the same bytes settle the question; a re-fetch or content
# revision resets the count. Past it the package is a disclosed gap (the
# coverage statement's "fetched but not extracted" line), never re-queued.
MAX_PACKAGE_EXTRACT_ATTEMPTS = 5

LLM_TIMEOUT = 300  # seconds per call

# Where the `claude` CLI runs (2026-10-07). The CLI loads CLAUDE.md, and
# the project's .claude/ settings, from its working directory and every
# parent. Run from the repository, as it was until this date, every model
# call carried this project's agent guide (~61 KB): measured over 14 days
# of the production ledger, no CLI call used fewer than ~35,800 input
# tokens, while the same purposes on Gemini started at 1,000-4,000. The
# insight model quoted a figure from that guide that was in none of its
# metrics. GUIDE §3a already forbids it: the plain-speak input is "ONLY
# the stored summary (never raw text, never outside knowledge)" and the
# insight input is "the run's own mechanical metrics". So the CLI runs in
# an empty directory outside the repository; llm.CLIBackend refuses one
# inside it, because CLAUDE.md is found by walking up.
LLM_CLI_WORKDIR = Path(os.environ.get(
    "FAPD_LLM_CLI_WORKDIR",
    str(Path(os.environ.get("TMPDIR", "/tmp")) / "fapd-llm-cli")))

# GUIDE.md §3: scope. Order is sync order. USCOURTS added 2026-07-25 (J1).
COLLECTIONS = ("CREC", "BILLS", "FR", "USCOURTS", "PLAW")

# Continuous ingestion (GUIDE §4/§6 r12 amendments 2026-07-30;
# docs/continuous-ingestion.md §4-§5). Intervals are minutes, jittered.
# Collector start-up spread (2026-09-28): each worker waits a random
# 0..N seconds before its first cycle, so a restart does not land 41 first
# cycles in the same second (the database-lock bursts after the day's
# deploys). Set 0 to disable (tests, one-shot runs do not use the loop).
COLLECTOR_STARTUP_SPREAD_S = int(os.environ.get("FAPD_COLLECTOR_STARTUP_SPREAD_S", "120"))
GOVINFO_POLL_INTERVAL_MIN = 30
AGENCY_POLL_INTERVAL_MIN = 60
EMAIL_POLL_INTERVAL_MIN = 15
# /today re-render check (zero tokens, zero requests — journal watermark
# comparison; rebuilds only when a cycle journaled something new).
TODAY_RENDER_INTERVAL_MIN = 5
# Source-health refresh. Deliberately on a CLOCK, not on the journal
# watermark: a source that starts failing journals nothing, so a
# watermark trigger would refresh health for every case except the one
# that matters. Zero tokens, zero requests — SQL and a render (~1.3s).
SOURCE_HEALTH_REFRESH_MIN = 15
# Model layers fire on batch-threshold-or-age, never per item (§6 r12):
# a full map batch, or the oldest pending item older than the latency
# bound; successive analyze cycles at least MIN_INTERVAL apart.
ANALYZE_MAX_LATENCY_MIN = 60
ANALYZE_MIN_INTERVAL_MIN = 15
# How far back the analyze worker will look (GUIDE §6, added 2026-07-31).
# We do not publish post-dated digests, so spending on a day that will never
# be published starves the day that will: on 2026-07-30 the worker produced
# 184 summaries across eleven dates back to 2024-06-18 while the digest day
# itself received none. 1 = the current publication day and the one before
# it, which is the day the finalizer freezes just after midnight.
ANALYZE_MAX_AGE_DAYS = 1
# Past this fraction of a class's daily request budget, its collector
# doubles its interval for the rest of the UTC day (EOD headroom).
BUDGET_BACKPRESSURE_FRACTION = 0.7
# The publication clock (GUIDE §3, amended 2026-07-30 and 2026-08-26).
# The publishers' own clock is the project's clock for every timing
# question: the day a document belongs to, the end-of-day boundary, the
# live page's rollover, and the axis of every reader-facing activity
# graph. Observation timestamps stay UTC in storage and in machine
# surfaces; the clock below is for dating and for presentation only.
#
# THIS IS THE ONE PLACE THE CLOCK IS NAMED (docs/forking.md). Rendered
# prose and code paths read these constants and never spell out
# "Eastern", "ET", or "Washington" themselves — a fork for a state or
# another country sets FAPD_PUBLICATION_TZ and, if the built-in table
# does not know its zone, the label knobs beside it. A zone name
# zoneinfo cannot resolve raises at import (code-standards §2 r9: fail
# loud on missing config). The second FedGov-specific knob is the
# working calendar, src/fapd/fedcal.py.
#
# Configurable for FORKS ONLY. For THIS project the value is federal
# policy fixed by GUIDE §3 — Washington's clock is the publishers'
# clock — not an operational knob to be turned; changing it here is a
# GUIDE amendment, not a config edit.
PUBLICATION_TZ_NAME = os.environ.get("FAPD_PUBLICATION_TZ", "").strip() or "America/New_York"
PUBLICATION_TZ = ZoneInfo(PUBLICATION_TZ_NAME)

# Reader-facing names for known zones: (long label, abbreviation, place).
# The abbreviation is FIXED on purpose — zoneinfo's own abbreviations
# flip between standard and daylight forms (EST/EDT) twice a year, and a
# label that changes with the season is a label a reader has to decode.
_PUBLICATION_TZ_NAMES = {
    "America/New_York": ("Eastern time", "ET", "Washington, D.C."),
}


def _tz_city(name):
    """'America/Denver' -> 'Denver', 'Asia/Ho_Chi_Minh' -> 'Ho Chi Minh'."""
    return name.rsplit("/", 1)[-1].replace("_", " ")


def _derive_tz_abbrev(tz, name):
    """A fixed abbreviation for a zone the table above does not know: the
    zone's own abbreviation when it is the same in January and July (no
    daylight shift, e.g. JST), otherwise the zone's city — a label a
    reader can place, and one that does not flip with the season;
    FAPD_PUBLICATION_TZ_ABBREV overrides it."""
    import datetime as _dt

    jan = _dt.datetime(2025, 1, 1, 12, tzinfo=tz).tzname() or ""
    jul = _dt.datetime(2025, 7, 1, 12, tzinfo=tz).tzname() or ""
    return jan if jan and jan == jul else _tz_city(name)


def publication_tz_names(name, tz=None):
    """(long label, abbreviation, place) for an IANA zone: the curated
    federal entry for the default, otherwise derived from the city so a
    fork that sets only FAPD_PUBLICATION_TZ still renders an honest label
    ("Denver time", "Denver") rather than a wrong "ET"."""
    if name in _PUBLICATION_TZ_NAMES:
        return _PUBLICATION_TZ_NAMES[name]
    tz = tz or ZoneInfo(name)
    city = _tz_city(name)
    return (f"{city} time", _derive_tz_abbrev(tz, name), city)


_tz_label, _tz_abbrev, _tz_place = publication_tz_names(PUBLICATION_TZ_NAME, PUBLICATION_TZ)
#: Long form, spoken by screen readers ("Eastern time").
PUBLICATION_TZ_LABEL = os.environ.get("FAPD_PUBLICATION_TZ_LABEL", "").strip() or _tz_label
#: Short form shown beside a clock reading ("ET").
PUBLICATION_TZ_ABBREV = os.environ.get("FAPD_PUBLICATION_TZ_ABBREV", "").strip() or _tz_abbrev
#: The place whose clock it is, for prose ("Washington, D.C.").
PUBLICATION_TZ_PLACE = os.environ.get("FAPD_PUBLICATION_TZ_PLACE", "").strip() or _tz_place

# EOD finalizer (in-supervisor, docs/continuous-ingestion.md §9): fires
# once per publication day at/after this hour, read on the PUBLICATION
# clock above — 0 means the finalizer runs when the publication day it
# finalizes actually ends (operator, 2026-07-30). Expressed on that
# clock, not UTC, because midnight Eastern is 04:00 UTC in summer and
# 05:00 in winter; a fixed UTC hour would drift by an hour twice a
# year. Still inside the §4 off-peak window. (The name keeps its "ET"
# from before the clock became configurable; it is read through
# PUBLICATION_TZ whatever the zone.) Evidence pushes gate on
# FAPD_EVIDENCE_PUSH=1.
EOD_ET_HOUR = 0
EVIDENCE_PUSH = os.environ.get("FAPD_EVIDENCE_PUSH", "") == "1"

# Operator notices (2026-11-12, src/fapd/notices.py): one small JSON file
# per end-of-day event (a failed run, a halt, a failed push, a published
# day), written to this directory. How a notice reaches the operator is
# the operator's own concern, outside this repository. Empty: off.
NOTICE_DIR = os.environ.get("FAPD_NOTICE_DIR", "")

# Hard stop for a repeatedly failing finalizer (review D5/R3, same shape
# as MAX_ITEM_SUMMARY_ATTEMPTS): after this many failed finalize attempts
# for ONE target day, that day is loudly disclosed as halted and not
# retried — without it, a digest that persistently fails validation buys
# a full pipeline run (sync, analyze, compose on the strong tier) every
# backoff interval, forever (~18 runs/day). A new day gets a fresh
# ladder; operator intervention (fix, then `scripts/collect.py
# --finalize D`) clears it.
#
# Spacing (2026-08-24, GUIDE §6 r15): minutes to wait after the 1st,
# 2nd, 3rd... failed attempt. Before this the EOD worker used the
# generic error-doubling (10/20/40 min), which spent all three attempts
# by 06:12Z on 2026-08-22 and -23 — before the provider's quota reset at
# 07:00Z. A provider outage no longer fails the run at all (r15), so the
# ladder now exists for validation failures and crashes; its later rungs
# are hours apart so a transient cause has time to clear. With four
# attempts: ≈04:00, 04:15, 05:15, 08:35 UTC.
EOD_MAX_FINALIZE_ATTEMPTS = 4
EOD_FINALIZE_RETRY_MINUTES = (15, 60, 200)

# Bounded retry for a failing evidence push (F-021, 2026-08-07), same
# shape as the ladder above. A push failure is either transient (GitHub
# unreachable) or structural (the box diverged from origin) — retrying on
# the next EOD cycle heals the first in minutes, while the second needs a
# human, so the ladder ends and says so instead of hammering the remote
# nightly. Cheap where the finalizer ladder is expensive: this buys one
# git push, not a full pipeline run. The digest is already rendered,
# validated and live either way; this governs publication to the
# repository, never the record itself.
EVIDENCE_PUSH_MAX_ATTEMPTS = 3

# Rule USCOURTS-FETCH-01 (GUIDE §3 judicial): USCOURTS delta listings carry
# heavy lastModified churn on years-old cases (measured 7,178 of 9,401 in a
# 3-day window). Only packages whose date_issued falls within this window
# are archived; older ones are listed, marked 'skipped', and disclosed.
USCOURTS_FETCH_WINDOW_DAYS = 7

# GUIDE §3 (amended 2026-08-06): per-collection digest-filing policy.
# "observation" files a package under the Eastern day our collector
# first observed it (the only timestamp we define precisely — the three
# clocks doctrine); "cover" files under the document's own date_issued.
# FR publishes on its cover date and govinfo posts it early (measured:
# the 2026-08-03 issue was observed 08-01), so observation would misfile
# it; AGENCYPR keeps the §3 agency dating rule. digest_day is write-once
# at first sight — a revision re-fetch never re-files a document.
FILING_POLICY = {"FR": "cover", "AGENCYPR": "cover"}
FILING_DEFAULT = "observation"

CONTACT_EMAIL = os.environ.get("CONTACT_EMAIL", "")

# Multi-modal Text-to-Speech (TTS) configuration (GUIDE §6 multi-modal accessibility)
TTS_PROVIDER = os.environ.get("TTS_PROVIDER", "openai").lower()
OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY", "").strip()
TTS_MODEL = os.environ.get("TTS_MODEL", "tts-1")
TTS_VOICE = os.environ.get("TTS_VOICE", "nova")

# Project mailbox for email-distributed sources (GUIDE §3 email class;
# docs/email-sources.md). Credentials live only in .env.
IMAP_HOST = os.environ.get("IMAP_HOST", "")
IMAP_USER = os.environ.get("IMAP_USER", "")
IMAP_PASSWORD = os.environ.get("IMAP_PASSWORD", "")
# Seconds a mailbox socket operation may wait before it fails the poll.
IMAP_TIMEOUT = 30
# Post-ingest filing (docs/email-sources.md §3a). Unset: the mailbox is never
# written — today's read-only behavior. Set (e.g. "FAPD"): registered-sender
# mail the poll has handled is marked read and moved out of INBOX into
# "<prefix>/Ingested" or "<prefix>/Admin". Set it ONLY where the production
# database lives: the poll reads INBOX alone, so a second host filing mail
# would hide it from the worker that owns the watermark.
IMAP_FILE_TO = os.environ.get("IMAP_FILE_TO", "").strip()
# Poll the server's junk folder too (docs/email-sources.md §3a): registered
# senders only, and only mail whose DKIM signature verifies AND aligns with
# the sender's domain; read from the present forward, never backfilled.
IMAP_POLL_JUNK = os.environ.get("IMAP_POLL_JUNK", "1").strip() != "0"
# The +URL is the crawler-transparency page (docs/site/bot.md) — the
# standard convention so a sec-ops reader of a server log lands on the
# explanation in one step.
USER_AGENT = (f"fapd/0.1 (Free Agentic Publication Digester;"
              f" +https://fapd.info/bot.html; contact: {CONTACT_EMAIL})")


def api_key() -> str:
    key = os.environ.get("GOVINFO_API_KEY", "").strip()
    if not key:
        raise RuntimeError(
            "GOVINFO_API_KEY is not set. Copy .env.example to .env and add your "
            "key from https://api.data.gov/signup/"
        )
    return key

