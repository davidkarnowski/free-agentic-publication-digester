"""LLM access with a persistent token ledger (GUIDE §6 rules 7–8).

Backends are pluggable (§6 rule 7, amended 2026-07-30). Callers name model
*tiers* (config.MAP_MODEL / COMPOSE_MODEL); config.LLM_MODELS resolves the
concrete model for the selected backend:

- CLIBackend (default): the `claude` CLI in headless mode (`claude -p
  --output-format json`), billed to the operator's Claude subscription.
- AnthropicBackend: the official Anthropic SDK (ANTHROPIC_API_KEY), for
  hosted/VPS runs where no CLI subscription exists.
- GeminiBackend: Google AI Studio over REST (GOOGLE_GEMINI_API_KEY);
  production 2026-08-15 → 08-24 after the CLI backend lost its
  subscription access.
- NullBackend (LLM_BACKEND=none): no provider at all. Every call is
  ledgered and refused, so the pipeline finalizes the day mechanically
  (GUIDE §6 r15) and the ledger still shows what would have been asked.

The ledger (data/llm_ledger.db) is the accountability layer, paralleling
fetch_log.db: every call is recorded — including failures — with the
backend and the resolved model, before anyone looks at the response. Per
§6 rule 8 no cap is enforced yet; the ledger's totals are what will
eventually set it.

Provider availability is a state the client carries, not just an
exception it throws (plan 2026-08-24, FEAT-1): once a quota- or
auth-class failure survives the bounded retry ladder, the client marks
itself unavailable and every later call short-circuits — ledgered, zero
tokens, no HTTP — instead of paying the same refusal thirty more times.

Each row also carries the usage the provider reported at the response
(2026-10-08): fresh input, cache read, cache write (with the 5-minute /
1-hour split where reported), billed output, thinking tokens, the exact
model id behind an alias, and the provider's own cost figure. NULL in
those columns means "not reported" (a timeout, a row older than the
columns); 0 means reported zero. `input_tokens` and `output_tokens` keep
their original meaning, so the throttle and the insight report read the
same numbers as before. After every ledger write the client rewrites a
small totals-only snapshot beside the ledger (USAGE_SNAPSHOT_NAME), so
spend can be read live without opening the database.
"""

import datetime as dt
import json
import logging
import os
import re
import sqlite3
import subprocess
import tempfile
import time
from pathlib import Path
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

import requests

from . import config
from .client import BudgetExceededError, redact_secrets

logger = logging.getLogger("fapd.llm")

_SCHEMA = """
CREATE TABLE IF NOT EXISTS llm_calls (
    id INTEGER PRIMARY KEY,
    ts_utc TEXT NOT NULL,
    backend TEXT NOT NULL DEFAULT 'cli',
    model TEXT NOT NULL,
    purpose TEXT NOT NULL,
    package_id TEXT,
    granule_id TEXT,
    input_tokens INTEGER NOT NULL DEFAULT 0,
    output_tokens INTEGER NOT NULL DEFAULT 0,
    duration_ms INTEGER,
    error TEXT
);
CREATE INDEX IF NOT EXISTS idx_llm_calls_ts ON llm_calls (ts_utc);
"""


class LLMError(RuntimeError):
    """Any backend failure. `unavailable` is set by the backend when the
    failure is a quota- or auth-class refusal (see LLMClient's breaker):
    a short reason string, or None for an ordinary failure. `usage` is the
    normalized usage the provider reported with the failure (see
    _usage_row), or None when nothing was reported — a timeout, a
    connection error."""

    def __init__(self, message="", *, unavailable=None, usage=None):
        super().__init__(message)
        self.unavailable = unavailable
        self.usage = usage


class ProviderUnavailableError(LLMError):
    """No inference provider can answer this client for the rest of the
    run: none configured (LLM_BACKEND=none), not authenticated, quota
    exhausted, or the provider refused us. The pipeline reads this — and
    LLMClient.status() — to finalize the day mechanically instead of
    dying (GUIDE §6 r15): every model layer becomes a disclosed gap, the
    render still runs, the gates still judge. `reason` is one of the
    short strings in UNAVAILABLE_REASONS; it goes to the ledger, the
    manifest and the operations report — never into the digest, which
    says only that no inference was available (operator ruling
    2026-08-24)."""

    def __init__(self, reason, message=None):
        super().__init__(message or f"provider unavailable: {reason}",
                         unavailable=reason)
        self.reason = reason


#: The closed set of ProviderUnavailableError.reason values.
UNAVAILABLE_REASONS = ("disabled", "not authenticated", "quota exhausted",
                       "provider refused")


class TokenBudgetExceededError(BudgetExceededError):
    """The on-demand daily token throttle refused to start a call (GUIDE
    §6 r8, operator ruling 2026-08-02). Subclasses the HTTP budget error
    deliberately: Worker.run_cycle already records that as paused-not-
    failed — our own budget refusing us is the policy working."""


class TransientLLMError(LLMError):
    """A backend failure whose failed attempt verifiably consumed ZERO
    tokens — the CLI's error envelope reports no usage, no per-model
    billing, and no API time. Retrying such a failure once is free, and
    it is the class that cost the 2026-08-03 insight report (is_error
    envelope, duration_api_ms=0, empty modelUsage; the manual re-run
    succeeded first try). Anything that MAY have billed tokens stays a
    plain LLMError and is never re-sent automatically — retries are the
    expensive path by design (GUIDE §6), and the per-item attempt
    ceilings above this layer stay the authority for those.

    `retry_after`: the provider's own wait hint in seconds (Gemini's
    `retryDelay` / "Please retry in Ns", an HTTP Retry-After), or None.
    LLMClient honors it, capped by config.LLM_RETRY_MAX_WAIT_S."""

    def __init__(self, message="", *, retry_after=None, unavailable=None,
                 usage=None):
        super().__init__(message, unavailable=unavailable, usage=usage)
        self.retry_after = retry_after


class PromptSizeError(LLMError):
    """A single prompt exceeded config.LLM_MAX_PROMPT_CHARS (review
    R1/D3). An LLMError so the existing retry/ceiling machinery bounds
    it: per-item summaries hit the r14 attempt ceiling, and a compose
    failure at EOD hits the R3 finalizer hard stop — loud either way."""


_RETRY_IN_RE = re.compile(r"retry in\s+([0-9]+(?:\.[0-9]+)?)\s*s", re.IGNORECASE)
_DURATION_RE = re.compile(r"^\s*([0-9]+(?:\.[0-9]+)?)\s*s?\s*$")


def _seconds(value):
    """'37s' / '36.96s' / '12' -> float seconds, else None."""
    if value is None:
        return None
    m = _DURATION_RE.match(str(value))
    return float(m.group(1)) if m else None


def parse_retry_hint(body_text=None, headers=None):
    """The provider's own wait hint, in seconds, or None.

    Three places it can live: an HTTP Retry-After header (integer
    seconds — the HTTP-date form is not worth the parse here, the cap
    bounds us anyway); Gemini's structured `error.details[].retryDelay`
    ("37s"); and Gemini's message text ("Please retry in 36.96s"). The
    first found wins. Never raises — a hint is a courtesy, not a
    contract."""
    if headers:
        for key, value in headers.items():
            if str(key).lower() == "retry-after":
                secs = _seconds(value)
                if secs is not None:
                    return secs
    if not body_text:
        return None
    try:
        data = json.loads(body_text)
    except (TypeError, ValueError):
        data = None
    if isinstance(data, dict):
        err = data.get("error") or {}
        for detail in err.get("details") or []:
            if isinstance(detail, dict) and detail.get("retryDelay"):
                secs = _seconds(detail["retryDelay"])
                if secs is not None:
                    return secs
        message = str(err.get("message") or "")
        m = _RETRY_IN_RE.search(message)
        if m:
            return float(m.group(1))
    m = _RETRY_IN_RE.search(str(body_text))
    return float(m.group(1)) if m else None


#: The `claude` CLI's limit envelope names a wall-clock reset, not a wait:
#: "You've hit your session limit · resets 8:10pm (UTC)" (production,
#: 2026-08-25 16:42Z and 2026-08-26 20:03Z) — the subscription's rolling
#: five-hour window. The zone in parentheses is whatever the CLI was
#: configured with, so "resets 5:10pm (America/Los_Angeles)" is the same
#: hint in a different clock.
_CLI_RESET_RE = re.compile(
    r"resets\s+(\d{1,2})(?::(\d{2}))?\s*(am|pm)\s*\(([^)]+)\)", re.IGNORECASE)


def parse_cli_reset_hint(text, now=None):
    """Seconds until the CLI's "resets H:MMam/pm (Zone)" wall-clock time —
    its next occurrence after `now` (UTC-aware; default: the clock) — or
    None when the text carries no parseable hint. A 12-hour time with
    am/pm and a ZoneInfo zone name are the whole grammar; an unknown zone
    or an impossible time is None, never a guess. Never raises — the hint
    is a courtesy, and the ladder's cap bounds the wait regardless."""
    m = _CLI_RESET_RE.search(text or "")
    if not m:
        return None
    hour, minute, meridiem, zone_name = m.groups()
    hour, minute = int(hour), int(minute or 0)
    if not 1 <= hour <= 12 or minute > 59:
        return None
    hour = hour % 12 + (12 if meridiem.lower() == "pm" else 0)
    try:
        zone = ZoneInfo(zone_name.strip())
    except (ZoneInfoNotFoundError, ValueError):
        return None
    now = now or dt.datetime.now(dt.UTC)
    local_now = now.astimezone(zone)
    target = local_now.replace(hour=hour, minute=minute, second=0, microsecond=0)
    # Compare on the UTC line: same-tzinfo arithmetic ignores the offset,
    # which is wrong across a DST change.
    if target.astimezone(dt.UTC) <= now:
        target += dt.timedelta(days=1)
    return (target.astimezone(dt.UTC) - now).total_seconds()


#: Message fragments that mean the provider will refuse every call this
#: run, not just this one — the breaker's classification table for text
#: we cannot classify by HTTP status. Ordered: first match wins.
_UNAVAILABLE_PATTERNS = (
    ("organization has disabled", "provider refused"),
    ("not logged in", "not authenticated"),
    ("invalid api key", "not authenticated"),
    ("authentication", "not authenticated"),
    ("credit balance", "quota exhausted"),
    ("resource_exhausted", "quota exhausted"),
    ("quota", "quota exhausted"),
    # The CLI's subscription windows (2026-08-25/26): a "session limit"
    # or "usage limit" does not lift until the window resets, hours
    # away — every call until then is the same refusal.
    ("session limit", "quota exhausted"),
    ("usage limit", "quota exhausted"),
    # 2026-12-07: "You've hit your 5-hour limit · resets 5:30am (UTC)".
    ("hour limit", "quota exhausted"),
)


def classify_unavailable(text, status_code=None):
    """Quota/auth-class reason for a failure, or None (an ordinary
    failure — a 5xx, a refusal of one prompt, a parse error). 401/403
    are auth by status; 429 is quota only when the body says so (a bare
    per-minute 429 is a transient the ladder handles). Text patterns
    cover the CLI envelope, which carries no status."""
    if status_code in (401, 403):
        return "not authenticated"
    lowered = (text or "").lower()
    for needle, reason in _UNAVAILABLE_PATTERNS:
        if needle in lowered:
            return reason
    if status_code == 429 and "rate limit" in lowered:
        return "quota exhausted"
    return None


#: Per-call usage columns, added to llm_calls by
#: LLMClient._ensure_usage_columns (the backend-column micro-migration
#: pattern). NULL = the provider reported nothing; 0 = it reported zero.
USAGE_COLUMNS = (
    ("model_id", "TEXT"),                 # exact model(s) the provider named
    ("fresh_input_tokens", "INTEGER"),    # input outside any cache
    ("cache_read_tokens", "INTEGER"),
    ("cache_write_tokens", "INTEGER"),    # total cache creation
    ("cache_write_5m_tokens", "INTEGER"),  # split, where reported
    ("cache_write_1h_tokens", "INTEGER"),
    ("output_billed_tokens", "INTEGER"),  # output incl. thinking
    ("thinking_tokens", "INTEGER"),       # of which (or beside) reasoning
    ("reported_cost_usd", "REAL"),        # the provider's figure, as given
)
_USAGE_KEYS = tuple(name for name, _ in USAGE_COLUMNS)

#: Usage for a row that sent no request at all (a short-circuit, the
#: prompt-size guard, a held reserve) or a refusal that is zero-billed by
#: definition: known zero, as distinct from unknown.
ZERO_USAGE = {k: 0 for k in _USAGE_KEYS
              if k not in ("model_id", "cache_write_5m_tokens",
                           "cache_write_1h_tokens", "reported_cost_usd")}


def _field(obj, key):
    """`key` from a dict or an attribute object (the SDK's usage), else None."""
    if obj is None:
        return None
    return obj.get(key) if isinstance(obj, dict) else getattr(obj, key, None)


def _int(value):
    return value if isinstance(value, int) and not isinstance(value, bool) else None


def anthropic_usage(usage, *, model_id=None, cost_usd=None):
    """Normalized usage from an Anthropic usage block — the CLI's JSON
    envelope `usage` or the SDK's `response.usage`. Thinking tokens are
    already inside Anthropic's output_tokens, so billed output is
    output_tokens and thinking is reported as the part of it."""
    if usage is None:
        return None
    split = _field(usage, "cache_creation")
    details = _field(usage, "output_tokens_details")
    out = _int(_field(usage, "output_tokens"))
    return {
        "model_id": model_id or None,
        "fresh_input_tokens": _int(_field(usage, "input_tokens")),
        "cache_read_tokens": _int(_field(usage, "cache_read_input_tokens")),
        "cache_write_tokens": _int(_field(usage, "cache_creation_input_tokens")),
        "cache_write_5m_tokens": _int(_field(split, "ephemeral_5m_input_tokens")),
        "cache_write_1h_tokens": _int(_field(split, "ephemeral_1h_input_tokens")),
        "output_billed_tokens": out,
        "thinking_tokens": _int(_field(details, "thinking_tokens")),
        "reported_cost_usd": (float(cost_usd) if isinstance(cost_usd, (int, float))
                              and not isinstance(cost_usd, bool) else None),
    }


def cli_usage(data):
    """Normalized usage from the CLI's JSON envelope: the usage block,
    the exact model id(s) from `modelUsage` (the alias passed to --model
    resolves on the CLI's side, so only the envelope names the model that
    answered), and `total_cost_usd` as the CLI reports it (a list-price
    figure; a subscription is not billed per call)."""
    if not isinstance(data, dict) or not isinstance(data.get("usage"), dict):
        return None
    model_usage = data.get("modelUsage")
    model_id = (",".join(sorted(model_usage))
                if isinstance(model_usage, dict) and model_usage else None)
    return anthropic_usage(data["usage"], model_id=model_id,
                           cost_usd=data.get("total_cost_usd"))


def gemini_usage(data):
    """Normalized usage from a Gemini generateContent response. Gemini
    omits zero-valued counts, so inside a present usageMetadata an absent
    count is 0. promptTokenCount includes the cached part; thinking
    (thoughtsTokenCount) is billed as output but is NOT inside
    candidatesTokenCount, so billed output is the sum of the two."""
    meta = data.get("usageMetadata") if isinstance(data, dict) else None
    if not isinstance(meta, dict):
        return None
    prompt = _int(meta.get("promptTokenCount")) or 0
    cached = _int(meta.get("cachedContentTokenCount")) or 0
    out = _int(meta.get("candidatesTokenCount")) or 0
    thoughts = _int(meta.get("thoughtsTokenCount")) or 0
    model_id = data.get("modelVersion")
    return {
        "model_id": model_id if isinstance(model_id, str) and model_id else None,
        "fresh_input_tokens": max(prompt - cached, 0),
        "cache_read_tokens": cached,
        "cache_write_tokens": 0,  # implicit caching has no write charge
        "cache_write_5m_tokens": None,
        "cache_write_1h_tokens": None,
        "output_billed_tokens": out + thoughts,
        "thinking_tokens": thoughts,
        "reported_cost_usd": None,
    }


class NullBackend:
    """No provider (LLM_BACKEND=none). Every call raises
    ProviderUnavailableError; LLMClient still ledgers each one, so the
    day's would-be calls are visible in the ledger and the operations
    report even though nothing was asked of anyone. This is the operator's
    deliberate mechanical mode (`--no-llm`), distinct from a provider that
    failed: same digest wording, different ledger reason."""

    name = "none"

    def __init__(self, reason="disabled"):
        self.unavailable = reason

    def complete(self, prompt, *, model, timeout):
        raise ProviderUnavailableError(self.unavailable)


class CLIBackend:
    """The `claude` CLI, headless. Returns {"text", "input_tokens",
    "output_tokens"} or raises LLMError."""

    name = "cli"

    def __init__(self, runner=None, workdir=None):
        self._runner = runner or subprocess.run
        self._workdir = Path(workdir or config.LLM_CLI_WORKDIR)

    def _isolated_cwd(self):
        """An empty working directory outside the repository (config
        LLM_CLI_WORKDIR). The CLI reads CLAUDE.md and .claude/ settings
        from its working directory and every parent, so a directory
        anywhere under the project would hand the model the agent guide
        again: refused rather than silently used."""
        wd = self._workdir.resolve()
        root = config.PROJECT_ROOT.resolve()
        if wd == root or root in wd.parents:
            raise LLMError(
                f"LLM_CLI_WORKDIR {wd} is inside the project; the CLI would"
                " load CLAUDE.md into every model call (GUIDE §3a)")
        wd.mkdir(parents=True, exist_ok=True)
        return str(wd)

    def complete(self, prompt, *, model, timeout):
        # No tools and no MCP servers (2026-10-07). Every pipeline call is
        # text in, text out, and its prompt carries document text we do not
        # control. With the CLI's default tools, a prompt can make the model
        # read a file in its working directory and return the contents
        # (proven locally with a planted file); until this date that
        # directory was the repository, beside the deploy key. The empty
        # working directory below already denies reads elsewhere; this
        # removes the tools themselves, and their definitions' tokens.
        cmd = ["claude", "-p", "--model", model, "--output-format", "json",
               "--tools", "", "--strict-mcp-config"]
        # The CLI backend means subscription billing by definition: an
        # ANTHROPIC_API_KEY in the environment would silently take
        # precedence over the CLI's login/token and switch billing (the
        # shadowing hazard, .env.example) — strip it for the subprocess.
        env = {k: v for k, v in os.environ.items() if k != "ANTHROPIC_API_KEY"}
        try:
            proc = self._runner(
                cmd, input=prompt, capture_output=True, text=True,
                timeout=timeout, env=env, cwd=self._isolated_cwd(),
            )
        except subprocess.TimeoutExpired as exc:
            # A timeout may have consumed tokens server-side before the
            # clock ran out: never classified transient, never retried.
            # The envelope only arrives at the end, so nothing is known:
            # usage stays None and the row's usage columns stay NULL.
            raise LLMError(repr(exc)) from exc
        if proc.returncode != 0:
            raise self._cli_error(proc)
        try:
            data = json.loads(proc.stdout)
        except json.JSONDecodeError as exc:
            raise LLMError(f"unparseable CLI output: {exc}") from exc
        if isinstance(data, dict) and data.get("is_error"):
            # The CLI can exit 0 while reporting failure in the envelope;
            # returning its empty `result` as a completion would hand the
            # caller silent garbage (found diagnosing 2026-08-03).
            raise self._envelope_error(data)
        usage = data.get("usage") or {}
        return {
            "text": (data.get("result") or "").strip(),
            "input_tokens": (
                usage.get("input_tokens", 0)
                + usage.get("cache_read_input_tokens", 0)
                + usage.get("cache_creation_input_tokens", 0)
            ),
            "output_tokens": usage.get("output_tokens", 0),
            "usage": cli_usage(data),
        }

    def _cli_error(self, proc):
        """The LLMError for a non-zero CLI exit. When stdout carries the
        CLI's JSON error envelope, classify it (transient when zero
        tokens were billed); otherwise the raw stderr/stdout, as ever."""
        raw = (proc.stderr or proc.stdout or "").strip()
        try:
            data = json.loads(proc.stdout or "")
        except (TypeError, json.JSONDecodeError):
            return LLMError(raw[:500])
        if isinstance(data, dict) and data.get("is_error"):
            return self._envelope_error(data)
        return LLMError(raw[:500])

    @staticmethod
    def _envelope_error(data):
        """A compact, readable error from the CLI's envelope — the
        2026-08-03 failure logged 500 chars of raw JSON that still had
        to be diagnosed by eye. Transient iff verifiably zero-billed."""
        usage = data.get("usage") or {}
        billed = (usage.get("input_tokens", 0)
                  + usage.get("output_tokens", 0)
                  + usage.get("cache_read_input_tokens", 0)
                  + usage.get("cache_creation_input_tokens", 0))
        msg = (f"CLI error envelope: stop_reason={data.get('stop_reason')!r},"
               f" api_ms={data.get('duration_api_ms')},"
               f" result={str(data.get('result') or '')[:200]!r}")
        # The 2026-08-14 envelope ("Your organization has disabled Claude
        # subscription access for Claude Code") was zero-billed and
        # therefore retried — 35 times over the next day, identically.
        # Classify it so the breaker stops the run after the ladder.
        result = str(data.get("result") or "")
        lowered = result.lower()
        unavailable = classify_unavailable(result)
        if unavailable is None and "rate limit" in lowered:
            # Bare "rate limit" text is not decisive for an HTTP body
            # (classify_unavailable leaves it to the status code), but
            # the CLI has no status: its rate-limit envelope IS the
            # subscription window, same class as "session limit".
            unavailable = "quota exhausted"
        if unavailable is None and "limit" in lowered and "resets" in lowered:
            # The CLI has worded its subscription window four ways
            # ("session limit", "usage limit", "Rate limit reached", and on
            # 2026-12-07 "5-hour limit"), and each new wording went
            # unrecognized: no breaker, so no failover, and the 12-07
            # finalizer ran its whole model layer into the refusal. Every
            # wording names a limit and when it resets, so that pair is
            # decisive here, where no status exists.
            unavailable = "quota exhausted"
        # "resets 8:10pm (UTC)" (2026-08-25/26): hours away, so the
        # ladder's capped wait cannot outlast it — the hint is recorded
        # for the breaker's log line, not honored to the minute.
        retry_after = parse_cli_reset_hint(result)
        if billed == 0 and not data.get("modelUsage"):
            return TransientLLMError(msg + " — zero tokens billed",
                                     retry_after=retry_after,
                                     unavailable=unavailable,
                                     usage=cli_usage(data))
        # A failure that billed tokens carries them to the ledger row, so
        # the spend is counted even though no completion came back.
        return LLMError(msg + f" — {billed} token(s) billed, not retried",
                        unavailable=unavailable, usage=cli_usage(data))


class AnthropicBackend:
    """The official Anthropic SDK. The client is injectable for tests; the
    SDK import is deferred so CLI-only installs never touch it."""

    name = "api"

    def __init__(self, client=None):
        self.unavailable = None
        if client is None:
            if not os.environ.get("ANTHROPIC_API_KEY", "").strip():
                # The SDK only discovers a missing key on the first
                # request; surface it at construction so the pipeline can
                # decide (mechanical day) before any layer starts.
                self.unavailable = "not authenticated"
                self._client = None
                return
            import anthropic

            client = anthropic.Anthropic()  # ANTHROPIC_API_KEY from env
        self._client = client

    def complete(self, prompt, *, model, timeout):
        if self._client is None:
            raise ProviderUnavailableError(self.unavailable or "not authenticated")
        try:
            resp = self._client.messages.create(
                model=model,
                max_tokens=config.LLM_MAX_OUTPUT_TOKENS,
                messages=[{"role": "user", "content": prompt}],
                timeout=timeout,
            )
        except Exception as exc:  # anthropic.APIError family
            # The SDK already retried 429/5xx internally (its default
            # max_retries=2, honoring retry-after), so no client-side
            # transient retry here — that would double up on a provider
            # that has already told us to wait. What survives the SDK is
            # classified: 401/403 and a rate-limit/credit 429 mean the
            # rest of the run would fail the same way.
            status = getattr(exc, "status_code", None)
            text = str(exc)[:500]
            unavailable = classify_unavailable(text, status)
            if status == 429 and unavailable is None:
                unavailable = "quota exhausted"
            raise LLMError(text, unavailable=unavailable) from exc
        if getattr(resp, "stop_reason", None) == "refusal":
            raise LLMError("refusal: the model declined to complete this request")
        usage = resp.usage
        return {
            "text": "".join(
                block.text for block in resp.content
                if getattr(block, "type", "") == "text"
            ).strip(),
            "input_tokens": (
                usage.input_tokens
                + (getattr(usage, "cache_read_input_tokens", 0) or 0)
                + (getattr(usage, "cache_creation_input_tokens", 0) or 0)
            ),
            "output_tokens": usage.output_tokens,
            "usage": anthropic_usage(usage, model_id=getattr(resp, "model", None)),
        }


class GeminiBackend:
    """Google AI Studio / Gemini REST API backend.
    
    Uses standard requests HTTP API (https://generativelanguage.googleapis.com).
    The requester is injectable for tests.
    """

    name = "gemini"

    def __init__(self, api_key=None, requester=None):
        self._api_key = (
            api_key
            or os.environ.get("GOOGLE_GEMINI_API_KEY")
            or os.environ.get("GEMINI_API_KEY")
            or os.environ.get("GOOGLE_API_KEY")
        )
        self._requester = requester or requests.post
        # Known at construction, decided by the pipeline (mechanical
        # day), not discovered mid-batch as a stack trace.
        self.unavailable = None if self._api_key else "not authenticated"

    def complete(self, prompt, *, model, timeout):
        if not self._api_key:
            raise ProviderUnavailableError(
                "not authenticated",
                "Gemini API key not found. Set GOOGLE_GEMINI_API_KEY or"
                " GEMINI_API_KEY in environment.",
            )

        model_name = model.removeprefix("models/")
        # The key travels in a header, never the query string: a URL is
        # the part of a request that gets logged, retried and pasted into
        # a bug report. Google accepts either; only one of them keeps the
        # secret out of our own logs.
        url = (
            f"https://generativelanguage.googleapis.com/v1beta/models/{model_name}:generateContent"
        )
        payload = {
            "contents": [{"parts": [{"text": prompt}]}],
            "generationConfig": {
                "maxOutputTokens": config.LLM_MAX_OUTPUT_TOKENS,
            },
        }
        headers = {"Content-Type": "application/json",
                   "x-goog-api-key": self._api_key}

        try:
            resp = self._requester(
                url,
                json=payload,
                headers=headers,
                timeout=timeout,
            )
        except Exception as exc:
            raise LLMError(f"Gemini API HTTP request failed: {str(exc)[:500]}") from exc

        status_code = getattr(resp, "status_code", 200)
        if status_code != 200:
            full_text = getattr(resp, "text", str(resp)) or ""
            err_text = full_text[:500]
            # Zero-billed by definition (no candidates were generated), so
            # the client's ladder may retry — waiting as long as the body
            # asks ("Please retry in 37s" / retryDelay), which the
            # 2026-08-15..23 finalizer runs never read: two calls ~1 s
            # apart, then a dead day. A 429 that names a quota is also
            # the breaker's signal: the free tier's daily count does not
            # come back until midnight Pacific.
            if status_code in (429, 500, 502, 503, 504):
                raise TransientLLMError(
                    f"Gemini API transient error (HTTP {status_code}): {err_text}"
                    " — zero tokens billed",
                    retry_after=parse_retry_hint(
                        full_text, getattr(resp, "headers", None)),
                    unavailable=(classify_unavailable(full_text, status_code)
                                 if status_code == 429 else None),
                    usage=dict(ZERO_USAGE),
                )
            raise LLMError(f"Gemini API error (HTTP {status_code}): {err_text}",
                           unavailable=classify_unavailable(full_text, status_code),
                           usage=dict(ZERO_USAGE))

        try:
            data = resp.json() if callable(getattr(resp, "json", None)) else json.loads(resp.text)
        except Exception as exc:
            raise LLMError(f"unparseable Gemini API output: {exc}") from exc

        candidates = data.get("candidates") or []
        if not candidates:
            prompt_feedback = data.get("promptFeedback")
            raise LLMError(f"Gemini returned no candidates. Feedback: {prompt_feedback}",
                           usage=gemini_usage(data))

        candidate = candidates[0]
        finish_reason = candidate.get("finishReason")
        if finish_reason in ("SAFETY", "RECITATION", "BLOCKLIST", "PROHIBITED_CONTENT", "SPII"):
            raise LLMError(
                f"refusal: Gemini model output blocked due to finishReason={finish_reason}",
                usage=gemini_usage(data),
            )

        content = candidate.get("content") or {}
        parts = content.get("parts") or []
        text = "".join(part.get("text", "") for part in parts).strip()

        usage = data.get("usageMetadata") or {}
        input_tokens = usage.get("promptTokenCount", 0)
        output_tokens = usage.get("candidatesTokenCount", 0)

        return {
            "text": text,
            "input_tokens": input_tokens,
            "output_tokens": output_tokens,
            "usage": gemini_usage(data),
        }


#: Accepted LLM_BACKEND values -> constructor. "" (unset) means the CLI
#: default; anything else is a configuration error, raised at construction
#: — the old silent fall-through to the CLI (pre-publication-todo
#: "provider-segmented inference") made a typo in .env change billing.
_BACKENDS = {  # thunks: resolved at call time, so the module-level names
    "": lambda: CLIBackend(),  # stay a test seam (test_backend_selected_from_config)
    "cli": lambda: CLIBackend(),
    "api": lambda: AnthropicBackend(),
    "gemini": lambda: GeminiBackend(),
    "google": lambda: GeminiBackend(),
    "none": lambda: NullBackend(),
    "off": lambda: NullBackend(),
    "disabled": lambda: NullBackend(),
}


def backend_from_config(name=None):
    """The backend named by LLM_BACKEND (or `name`), or ValueError."""
    key = (config.LLM_BACKEND if name is None else name).strip().lower()
    try:
        return _BACKENDS[key]()
    except KeyError:
        raise ValueError(
            f"LLM_BACKEND={key!r} is not a backend; accepted:"
            f" {', '.join(sorted(k for k in _BACKENDS if k))}") from None


class LLMClient:
    def __init__(self, db_path=None, runner=None, backend=None, sleeper=None,
                 fallback=None, fallback_budget=None, snapshot_path=None):
        self._db_path = db_path or config.LLM_LEDGER_DB
        self._db_path.parent.mkdir(parents=True, exist_ok=True)
        self._db = sqlite3.connect(self._db_path)
        self._db.executescript(_SCHEMA)
        self._ensure_backend_column()
        self._ensure_usage_columns()
        # The live usage snapshot sits beside the ledger it summarizes.
        self._snapshot_path = (Path(snapshot_path) if snapshot_path
                               else self._db_path.parent / USAGE_SNAPSHOT_NAME)
        if backend is not None:
            self._backend = backend
        elif runner is not None:
            self._backend = CLIBackend(runner)  # existing test seam
        else:
            self._backend = backend_from_config()
        self._sleep = sleeper or time.sleep
        # The per-run breaker (FEAT-1). A backend that already knows it
        # cannot serve (no key, LLM_BACKEND=none) starts tripped; a
        # quota/auth-class failure that survives the ladder trips it
        # later. Once tripped, complete() never touches the backend
        # again on this client — the ledger records each refusal.
        self.unavailable = getattr(self._backend, "unavailable", None)
        self._models_used = set()
        # GUIDE §6 r7 explicit failover: the ONE backend we may hop to
        # after the breaker trips — a name resolved through
        # backend_from_config, or a ready backend object. Consumed on the
        # first hop (set to None there), so a run can never chain
        # providers or come back. None — the default, and every caller
        # that does not opt in — is exactly the pre-2026-09-05 behaviour.
        self._fallback = fallback
        # The finalizer reserve (GUIDE §6 r7, amended 2026-09-27): a
        # caller that is NOT the finalizer passes the number of fallback
        # calls it may spend in any rolling 24 hours, counted from the
        # ledger (every process, every restart). At or past it the hop is
        # declined and, once on the fallback, calls stop — the rest of the
        # fallback's daily allowance is held for the 04:00 finalizer.
        # None (the finalizer, and every pre-amendment caller) = no cap.
        self._fallback_budget = fallback_budget
        self._on_fallback = False
        # Which backends actually produced a completion on this client.
        # The day's attribution reads this, not `backend`: a day served
        # by two providers must name both (r7, "attribution false").
        self._backends_used = set()

    def status(self):
        """What the pipeline discloses and the health surface reads:
        {"backend", "unavailable": reason|None, "models_used": [...],
        "backends_used": [...]} — models_used lists resolved model names
        that returned a completion on THIS client (the r7 attribution the
        digest owes), so a client that never got an answer reports an
        empty list. backends_used is the same fact for providers: after a
        failover it holds both, which is what the day's attribution
        records. "backend" stays the CURRENT backend — what the next call
        would use — not a history."""
        return {"backend": self._backend.name,
                "unavailable": self.unavailable,
                "models_used": sorted(self._models_used),
                "backends_used": sorted(self._backends_used)}

    def _trip(self, reason, purpose, resets_in=None):
        if not self.unavailable:
            logger.error(
                "LLM %s: provider unavailable for the rest of this run"
                " (%s) — first seen on %s; later calls short-circuit",
                self._backend.name, reason, purpose)
            if resets_in:
                # The provider named its own reset (the CLI's session
                # window). Said once, here, so the operator reading the
                # log knows when the next fresh client can expect an
                # answer — the breaker itself never waits for it.
                resets_at = dt.datetime.now(dt.UTC) + dt.timedelta(seconds=resets_in)
                logger.warning(
                    "LLM %s: %s — resets %s UTC (in %d min); provider marked"
                    " unavailable for this run", self._backend.name, reason,
                    resets_at.strftime("%H:%M"), int(resets_in // 60))
            self.unavailable = reason

    def _failover(self, reason, purpose):
        """Hop to the configured fallback provider. True when the run may
        continue on it, False when it must stay tripped (GUIDE §6 r7).

        Called only from complete(), only after the breaker has already
        tripped — so the primary has refused in a way that will not
        change within this run, and _trip() has already logged the
        refusal and any reset time it named. This adds the second line:
        which provider we moved to, and why.

        One hop, always: the name is consumed before anything can fail,
        so a fallback that is itself unavailable cannot send us round
        again, and there is no path back to the primary. A configured
        fallback that turns out to be unusable is an operator error worth
        an ERROR line — the run still finalizes mechanically (r15), it
        just does so without the redundancy someone believed it had.
        """
        if not self._fallback:
            return False
        name, self._fallback = self._fallback, None
        primary = self._backend.name
        if not isinstance(name, str):
            # A ready backend was injected (the `backend=` parameter's
            # pattern, for tests and for a caller assembling its own).
            candidate = name
        else:
            try:
                candidate = backend_from_config(name)
            except ValueError as exc:
                logger.error(
                    "LLM failover: LLM_BACKEND_FALLBACK=%r is not a usable"
                    " backend (%s) — staying unavailable for this run",
                    name, exc)
                return False
        if self._reserve_reached(candidate.name):
            logger.warning(
                "LLM failover declined: %s unavailable (%s) on %s, but %s has"
                " served %d call(s) in 24h against this caller's reserve of %d"
                " — the rest is held for the finalizer (GUIDE §6 r7)",
                primary, reason, purpose, candidate.name,
                self.fallback_calls_24h(candidate.name), self._fallback_budget)
            return False
        blocked = getattr(candidate, "unavailable", None)
        if blocked:
            logger.error(
                "LLM failover: fallback %s is itself unavailable (%s) —"
                " staying unavailable for this run", candidate.name, blocked)
            return False
        logger.warning(
            "LLM failover: %s unavailable (%s) on %s — continuing this run on"
            " %s; every later call is ledgered under %s (GUIDE §6 r7)",
            primary, reason, purpose, candidate.name, candidate.name)
        self._backend = candidate
        self.unavailable = None
        self._on_fallback = True
        return True

    def fallback_calls_24h(self, backend_name):
        """Calls that reached `backend_name` in the last 24 hours, from the
        ledger. Failed calls count — a refused request still spent the
        provider's allowance (the fetch-log budget rule). Short-circuit
        rows never reached a provider and do not."""
        since = (dt.datetime.now(dt.UTC) - dt.timedelta(hours=24)).strftime(
            "%Y-%m-%dT%H:%M:%S")
        return self._db.execute(
            "SELECT COUNT(*) FROM llm_calls WHERE backend = ? AND ts_utc >= ?"
            " AND COALESCE(error, '') NOT LIKE '%(short-circuit)%'",
            (backend_name, since)).fetchone()[0]

    def _reserve_reached(self, backend_name):
        return (self._fallback_budget is not None
                and self.fallback_calls_24h(backend_name) >= self._fallback_budget)

    def complete(self, prompt, *, purpose, model=None, package_id=None,
                 granule_id=None, timeout=None):
        """One text-in/text-out completion. Records the call in the ledger
        (success or failure) and returns
        {"text", "input_tokens", "output_tokens", "model"} — "model" is the
        resolved concrete model, not the tier alias."""
        tier = model or config.MAP_MODEL
        resolved = config.LLM_MODELS.get(self._backend.name, {}).get(tier, tier)
        if self.unavailable:
            # Short-circuit: ledgered (nothing bypasses logging), no
            # backend work, no wait. The reason is the breaker's, and
            # "(short-circuit)" tells the ledger reader this row cost no
            # HTTP request — the earlier row without it did.
            # No failover from here, deliberately: a client whose backend
            # was ALREADY unavailable at construction never tripped a
            # breaker, and the commonest way to get here is
            # LLM_BACKEND=none, which is an operator's instruction and
            # not a failure to route around (GUIDE §6 r15). The cost of
            # that boundary: a primary misconfigured at construction (an
            # `api` backend with no key) does not hop either — it
            # produces a mechanical day and an unmistakable log line
            # rather than a silent switch to a provider nobody chose.
            self._log(resolved, purpose, package_id, granule_id, 0, 0, 0,
                      error=f"provider unavailable: {self.unavailable}"
                            " (short-circuit)", usage=ZERO_USAGE)
            raise ProviderUnavailableError(self.unavailable)
        # Start gates, before any backend work. The throttle is counted
        # from the ledger (the fetch-log budget pattern: nothing bypasses
        # logging, enforcement holds across processes) and gates call
        # STARTS — an in-flight call is never aborted mid-stream.
        if config.DAILY_TOKEN_THROTTLE:
            spent = self.tokens_today()[0]
            if spent >= config.DAILY_TOKEN_THROTTLE:
                raise TokenBudgetExceededError(
                    f"daily token throttle engaged: {spent:,} input tokens"
                    f" today >= FAPD_DAILY_TOKEN_THROTTLE"
                    f" ({config.DAILY_TOKEN_THROTTLE:,}); paused until the"
                    " next UTC day")
        if len(prompt) > config.LLM_MAX_PROMPT_CHARS:
            self._log(resolved, purpose, package_id, granule_id, 0, 0, 0,
                      error=f"prompt size guard: {len(prompt):,} chars"[:500],
                      usage=ZERO_USAGE)
            raise PromptSizeError(
                f"prompt for {purpose!r} is {len(prompt):,} chars, past the"
                f" {config.LLM_MAX_PROMPT_CHARS:,}-char guard — one call"
                " must never carry an unbounded prompt (GUIDE §6 r8)")
        # GUIDE §6 r7 explicit failover: at most two providers per call.
        # The ladder below is per provider; a ProviderUnavailableError
        # means this one is done for the run, so hop once (when a
        # fallback is configured) and re-run the SAME prompt on it. With
        # no fallback this loop runs exactly once and re-raises — the
        # behaviour every caller had before 2026-09-05.
        while True:
            if self._on_fallback and self._reserve_reached(self._backend.name):
                # Already on the fallback and the caller's share is spent:
                # stop here, exactly as a tripped breaker stops, so the
                # remainder stays available to the finalizer.
                self._log(resolved, purpose, package_id, granule_id, 0, 0, 0,
                          error="provider unavailable: fallback reserve held"
                                " for the finalizer (short-circuit)",
                          usage=ZERO_USAGE)
                self._trip("quota exhausted", purpose)
                raise ProviderUnavailableError("quota exhausted")
            try:
                return self._complete_once(prompt, resolved, purpose,
                                           package_id, granule_id, timeout)
            except ProviderUnavailableError as exc:
                if not self._failover(exc.reason, purpose):
                    raise
                # Re-resolve the tier for the provider we just moved to:
                # "haiku" resolves to "haiku" on the CLI and to
                # "gemini-2.5-flash" on Gemini. Handing the fallback the
                # primary's model name is the failure this line prevents.
                resolved = config.LLM_MODELS.get(
                    self._backend.name, {}).get(tier, tier)

    def _complete_once(self, prompt, resolved, purpose, package_id,
                       granule_id, timeout):
        """One provider's attempt at `prompt` — the transient ladder and
        every ledger write for it. Raises ProviderUnavailableError when
        this provider is finished for the run; complete() decides whether
        that ends the call or moves it to the fallback."""
        # Bounded retries for verifiably zero-billed transient failures
        # (TransientLLMError) ONLY: a failed attempt that cost nothing
        # cannot double-spend, so a hiccup stops costing a surface its
        # whole day (the 2026-08-03 insight report). Up to
        # config.LLM_TRANSIENT_ATTEMPTS calls, waiting the provider's own
        # hint when it gave one (else 2**attempt s), capped at
        # LLM_RETRY_MAX_WAIT_S. History: one immediate retry, ~1 s after
        # a 429 asking for 37 s, was the whole ladder from 2026-08-16
        # (3e88577) to 08-24 — eight halted finalizers. Every attempt is
        # ledgered — nothing bypasses logging — and anything that may
        # have billed tokens raises immediately, leaving the per-item
        # attempt ceilings above this layer as the only retry authority
        # for expensive failures.
        max_attempts = max(1, config.LLM_TRANSIENT_ATTEMPTS)
        attempt = 0
        while True:
            attempt += 1
            started = time.monotonic()
            try:
                result = self._backend.complete(
                    prompt, model=resolved,
                    timeout=timeout or config.LLM_TIMEOUT,
                )
                break
            except ProviderUnavailableError as exc:
                # The backend itself knows it cannot serve (NullBackend,
                # a key that is missing) — trip without a ladder.
                self._log(resolved, purpose, package_id, granule_id, 0, 0,
                          int((time.monotonic() - started) * 1000),
                          error=f"provider unavailable: {exc.reason}",
                          usage=exc.usage or ZERO_USAGE)
                self._trip(exc.reason, purpose)
                raise
            except TransientLLMError as exc:
                self._log(resolved, purpose, package_id, granule_id, 0, 0,
                          int((time.monotonic() - started) * 1000),
                          error=redact_secrets(str(exc))[:500],
                          usage=exc.usage)
                if attempt >= max_attempts:
                    if exc.unavailable:
                        # The ladder is exhausted on a refusal that will
                        # not change this run: quota, auth. Trip.
                        self._trip(exc.unavailable, purpose,
                                   resets_in=exc.retry_after)
                        raise ProviderUnavailableError(
                            exc.unavailable,
                            f"{self._backend.name} backend unavailable"
                            f" ({purpose}) after {attempt} zero-billed"
                            f" attempt(s): {exc}") from exc
                    raise LLMError(
                        f"{self._backend.name} backend failed ({purpose})"
                        f" after {attempt} zero-billed attempt(s): {exc}"
                    ) from exc
                wait = exc.retry_after if exc.retry_after else float(2 ** attempt)
                wait = min(wait, float(config.LLM_RETRY_MAX_WAIT_S))
                logger.warning(
                    "LLM %s [%s]: transient zero-billed failure (attempt"
                    " %d/%d), waiting %.0fs%s: %s", self._backend.name,
                    purpose, attempt, max_attempts, wait,
                    " (provider hint)" if exc.retry_after else "", exc)
                self._sleep(wait)
            except LLMError as exc:
                self._log(resolved, purpose, package_id, granule_id, 0, 0,
                          int((time.monotonic() - started) * 1000),
                          error=redact_secrets(str(exc))[:500],
                          usage=exc.usage)
                if exc.unavailable:
                    self._trip(exc.unavailable, purpose)
                    raise ProviderUnavailableError(
                        exc.unavailable,
                        f"{self._backend.name} backend unavailable"
                        f" ({purpose}): {exc}") from exc
                raise LLMError(
                    f"{self._backend.name} backend failed ({purpose}): {exc}"
                ) from exc
        duration_ms = int((time.monotonic() - started) * 1000)
        self._models_used.add(resolved)
        self._backends_used.add(self._backend.name)
        self._log(resolved, purpose, package_id, granule_id,
                  result["input_tokens"], result["output_tokens"], duration_ms,
                  usage=result.get("usage"))
        logger.info(
            "LLM %s/%s [%s] -> %d in / %d out tokens, %d ms [today: %s in]",
            self._backend.name, resolved, purpose,
            result["input_tokens"], result["output_tokens"], duration_ms,
            f"{self.tokens_today()[0]:,}",
        )
        return {**result, "model": resolved}

    def tokens_today(self):
        """(input_tokens, output_tokens, calls) for the current UTC day."""
        day_start = dt.datetime.now(dt.UTC).strftime("%Y-%m-%dT00:00:00")
        row = self._db.execute(
            "SELECT COALESCE(SUM(input_tokens),0), COALESCE(SUM(output_tokens),0),"
            " COUNT(*) FROM llm_calls WHERE ts_utc >= ?",
            (day_start,),
        ).fetchone()
        return row[0], row[1], row[2]

    def close(self):
        self._db.close()

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.close()

    def _ensure_backend_column(self):
        # Ledgers created before 2026-07-30 predate the backend column;
        # CREATE TABLE IF NOT EXISTS won't add it to an existing table.
        cols = {row[1] for row in self._db.execute("PRAGMA table_info(llm_calls)")}
        if "backend" not in cols:
            self._db.execute(
                "ALTER TABLE llm_calls ADD COLUMN backend TEXT NOT NULL DEFAULT 'cli'"
            )
            self._db.commit()

    def _ensure_usage_columns(self):
        # Additive, same pattern as the backend column: older ledgers gain
        # the per-call usage columns NULL-filled ("not reported").
        cols = {row[1] for row in self._db.execute("PRAGMA table_info(llm_calls)")}
        missing = [(n, t) for n, t in USAGE_COLUMNS if n not in cols]
        for name, sqltype in missing:
            self._db.execute(f"ALTER TABLE llm_calls ADD COLUMN {name} {sqltype}")
        if missing:
            self._db.commit()

    def _log(self, model, purpose, package_id, granule_id,
             input_tokens, output_tokens, duration_ms, error=None, usage=None):
        usage = usage or {}
        self._db.execute(
            "INSERT INTO llm_calls (ts_utc, backend, model, purpose, package_id,"
            " granule_id, input_tokens, output_tokens, duration_ms, error, "
            + ", ".join(_USAGE_KEYS) + ") VALUES ("
            + ", ".join("?" * (10 + len(_USAGE_KEYS))) + ")",
            (dt.datetime.now(dt.UTC).isoformat(timespec="milliseconds"),
             self._backend.name, model, purpose, package_id, granule_id,
             input_tokens, output_tokens, duration_ms, error,
             *(usage.get(k) for k in _USAGE_KEYS)),
        )
        self._db.commit()
        self._refresh_snapshot()

    def _refresh_snapshot(self):
        """Rewrite the live usage snapshot. Never fatal: the ledger row is
        already committed, and a snapshot that cannot be written must not
        cost a completion that was paid for."""
        try:
            write_usage_snapshot(self._db, self._snapshot_path)
        except (OSError, sqlite3.Error) as exc:
            logger.warning("LLM usage snapshot not written: %s", exc)


# ---- Live usage snapshot (2026-10-08)

#: The snapshot's file name; it lives beside the ledger.
USAGE_SNAPSHOT_NAME = "llm_usage.json"
USAGE_SNAPSHOT_SCHEMA = 2
USAGE_SNAPSHOT_HOURS = 48
USAGE_SNAPSHOT_DAYS = 14

# Total input is the split's sum where the provider reported one, else the
# lumped input_tokens (rows written before the columns existed).
_SNAPSHOT_SELECT = """
  SELECT substr(ts_utc, 1, {width}), backend, model,
         GROUP_CONCAT(DISTINCT model_id),
         COUNT(*), SUM(error IS NULL), SUM(error IS NOT NULL),
         SUM(CASE WHEN fresh_input_tokens IS NOT NULL
                  THEN fresh_input_tokens + COALESCE(cache_read_tokens, 0)
                       + COALESCE(cache_write_tokens, 0)
                  ELSE input_tokens END),
         SUM(fresh_input_tokens), SUM(cache_read_tokens), SUM(cache_write_tokens),
         SUM(cache_write_5m_tokens), SUM(cache_write_1h_tokens),
         SUM(COALESCE(output_billed_tokens, output_tokens)),
         SUM(thinking_tokens), SUM(reported_cost_usd),
         SUM(fresh_input_tokens IS NULL),
         SUM(error IS NOT NULL AND fresh_input_tokens IS NULL)
  FROM llm_calls WHERE ts_utc >= ?
  GROUP BY 1, 2, 3 ORDER BY 1, 2, 3"""

_SNAPSHOT_FIELDS = (
    "calls", "ok", "errors", "input_tokens", "fresh_input_tokens",
    "cache_read_tokens", "cache_write_tokens", "cache_write_5m_tokens",
    "cache_write_1h_tokens", "output_tokens", "thinking_tokens",
    "reported_cost_usd", "calls_without_split", "errors_usage_unknown",
)


def _snapshot_rows(db, width, key, since):
    rows = []
    for period, backend, model, model_ids, *totals in db.execute(
            _SNAPSHOT_SELECT.format(width=width), (since,)):
        ids = sorted({m for part in (model_ids or "").split(",") if (m := part.strip())})
        row = {key: period, "backend": backend, "model": model, "model_ids": ids}
        row.update(zip(_SNAPSHOT_FIELDS, totals))
        if row["reported_cost_usd"] is not None:
            row["reported_cost_usd"] = round(row["reported_cost_usd"], 6)
        rows.append(row)
    return rows


def build_usage_snapshot(db, *, now=None):
    """Totals-only view of the ledger: per UTC hour × backend × model for
    the last USAGE_SNAPSHOT_HOURS hours, per UTC day for the last
    USAGE_SNAPSHOT_DAYS days. Carries no prompt, text, package or granule
    id, and no error text: counts and sums only. A null sum means no row
    in the group reported that figure."""
    now = now or dt.datetime.now(dt.UTC)
    hour_floor = (now - dt.timedelta(hours=USAGE_SNAPSHOT_HOURS - 1)).strftime("%Y-%m-%dT%H")
    day_floor = (now - dt.timedelta(days=USAGE_SNAPSHOT_DAYS - 1)).strftime("%Y-%m-%d")
    return {
        "schema": USAGE_SNAPSHOT_SCHEMA,
        "source": "fapd-llm-ledger",
        "clock": "UTC",
        "generated_utc": now.isoformat(timespec="seconds"),
        "hours": USAGE_SNAPSHOT_HOURS,
        "days": USAGE_SNAPSHOT_DAYS,
        "hourly": _snapshot_rows(db, 13, "hour", hour_floor),
        "daily": _snapshot_rows(db, 10, "day", day_floor),
    }


def write_usage_snapshot(db, path, *, now=None):
    """Build the snapshot and replace `path` atomically: a reader sees the
    previous file or the new one, never a partial write, whichever process
    (collector or finalizer) wrote last."""
    path = Path(path)
    body = json.dumps(build_usage_snapshot(db, now=now), separators=(",", ":"))
    fd, tmp = tempfile.mkstemp(dir=path.parent, prefix=f".{path.name}.", suffix=".tmp")
    try:
        with os.fdopen(fd, "w") as fh:
            fh.write(body + "\n")
        os.chmod(tmp, 0o644)
        os.replace(tmp, path)
    except BaseException:
        Path(tmp).unlink(missing_ok=True)
        raise
