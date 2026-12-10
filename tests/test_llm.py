"""LLM client tests: ledger recording, token accounting, failure paths.
The claude CLI is faked via an injected runner; the Anthropic SDK via an
injected fake client — no monkeypatching of either backend's internals."""

import datetime as dt
import json
import sqlite3
from pathlib import Path
from types import SimpleNamespace

import pytest

from fapd import config, llm
from fapd.llm import AnthropicBackend, CLIBackend, LLMClient, LLMError


class FakeProc:
    def __init__(self, stdout="", stderr="", returncode=0):
        self.stdout = stdout
        self.stderr = stderr
        self.returncode = returncode


def cli_json(text="a summary", inp=100, out=20):
    return json.dumps({
        "type": "result",
        "result": text,
        "usage": {"input_tokens": inp, "output_tokens": out,
                  "cache_read_input_tokens": 5, "cache_creation_input_tokens": 3},
    })


def make_client(tmp_path, procs):
    calls = []

    def runner(cmd, **kwargs):
        calls.append({"cmd": cmd, "input": kwargs.get("input"), "cwd": kwargs.get("cwd")})
        return procs.pop(0)

    client = LLMClient(db_path=tmp_path / "ledger.db", runner=runner)
    return client, calls


def test_complete_returns_text_and_logs_tokens(tmp_path):
    client, calls = make_client(tmp_path, [FakeProc(stdout=cli_json())])
    r = client.complete("summarize this", purpose="map:test", package_id="P1")
    assert r["text"] == "a summary"
    assert r["input_tokens"] == 108  # input + cache read + cache creation
    assert r["output_tokens"] == 20
    assert calls[0]["input"] == "summarize this"
    assert "--output-format" in calls[0]["cmd"]
    inp, out, n = client.tokens_today()
    assert (inp, out, n) == (108, 20, 1)


def test_cli_runs_outside_the_repository(tmp_path):
    """The CLI loads CLAUDE.md from its working directory and every parent.
    Run from the repository it handed the agent guide to every model call
    (2026-10-07: no CLI call under ~35,800 input tokens in 14 days), against
    GUIDE §3a's "never outside knowledge"."""
    client, calls = make_client(tmp_path, [FakeProc(stdout=cli_json())])
    client.complete("x", purpose="map:test")
    cwd = Path(calls[0]["cwd"]).resolve()
    root = config.PROJECT_ROOT.resolve()
    assert cwd != root and root not in cwd.parents
    assert not (cwd / "CLAUDE.md").exists()


def test_cli_runs_with_no_tools_and_no_mcp_servers(tmp_path):
    """A prompt carries document text we do not control; with tools the
    model can be asked to read files and repeat them (2026-10-07)."""
    client, calls = make_client(tmp_path, [FakeProc(stdout=cli_json())])
    client.complete("x", purpose="map:test")
    cmd = calls[0]["cmd"]
    assert cmd[cmd.index("--tools") + 1] == ""
    assert "--strict-mcp-config" in cmd


def test_a_workdir_inside_the_project_is_refused(tmp_path):
    ran = []
    backend = CLIBackend(runner=lambda *a, **k: ran.append(k),
                         workdir=config.PROJECT_ROOT / "data" / "cli")
    with pytest.raises(LLMError, match="inside the project"):
        backend.complete("x", model="haiku", timeout=5)
    assert ran == []


def test_cli_failure_is_logged_and_raises(tmp_path):
    client, _ = make_client(tmp_path, [FakeProc(stderr="boom", returncode=1)])
    with pytest.raises(LLMError):
        client.complete("x", purpose="map:test")
    row = client._db.execute("SELECT error, input_tokens FROM llm_calls").fetchone()
    assert row[0] == "boom" and row[1] == 0


def test_ledger_accumulates_across_calls(tmp_path):
    client, _ = make_client(
        tmp_path, [FakeProc(stdout=cli_json(inp=1000, out=50)),
                   FakeProc(stdout=cli_json(inp=2000, out=70))]
    )
    client.complete("a", purpose="map:1")
    client.complete("b", purpose="map:2")
    inp, out, n = client.tokens_today()
    assert n == 2 and inp == 1008 + 2008 and out == 120


def test_model_selection(tmp_path):
    client, calls = make_client(tmp_path, [FakeProc(stdout=cli_json())])
    client.complete("x", purpose="compose", model="opus")
    assert calls[0]["cmd"][calls[0]["cmd"].index("--model") + 1] == "opus"


# ---- API backend (fake SDK client, constructor-injected)


def api_response(text="api summary", stop_reason="end_turn"):
    return SimpleNamespace(
        stop_reason=stop_reason,
        content=[SimpleNamespace(type="text", text=text)],
        usage=SimpleNamespace(input_tokens=100, output_tokens=20,
                              cache_read_input_tokens=5,
                              cache_creation_input_tokens=3),
    )


class FakeAnthropic:
    def __init__(self, responses=None, error=None):
        self.calls = []
        self._responses = responses or []
        self._error = error
        self.messages = SimpleNamespace(create=self._create)

    def _create(self, **kwargs):
        self.calls.append(kwargs)
        if self._error is not None:
            raise self._error
        return self._responses.pop(0)


def make_api_client(tmp_path, **fake_kwargs):
    fake = FakeAnthropic(**fake_kwargs)
    client = LLMClient(db_path=tmp_path / "ledger.db",
                       backend=AnthropicBackend(client=fake))
    return client, fake


def test_api_backend_resolves_tier_and_ledgers_backend(tmp_path):
    client, fake = make_api_client(tmp_path, responses=[api_response()])
    r = client.complete("summarize", purpose="map:test", model=config.MAP_MODEL)
    assert fake.calls[0]["model"] == config.LLM_MODELS["api"]["haiku"]
    assert fake.calls[0]["max_tokens"] == config.LLM_MAX_OUTPUT_TOKENS
    assert r["text"] == "api summary"
    assert r["input_tokens"] == 108  # input + cache read + cache creation
    assert r["model"] == config.LLM_MODELS["api"]["haiku"]  # resolved, not the alias
    row = client._db.execute("SELECT backend, model FROM llm_calls").fetchone()
    assert row == ("api", config.LLM_MODELS["api"]["haiku"])


def test_api_failure_is_ledgered_and_raises(tmp_path):
    client, _ = make_api_client(tmp_path, error=RuntimeError("api down"))
    with pytest.raises(LLMError):
        client.complete("x", purpose="map:test")
    row = client._db.execute(
        "SELECT backend, error, input_tokens FROM llm_calls").fetchone()
    assert row[0] == "api" and "api down" in row[1] and row[2] == 0


def test_api_refusal_is_ledgered_and_raises(tmp_path):
    client, _ = make_api_client(
        tmp_path, responses=[api_response(stop_reason="refusal")])
    with pytest.raises(LLMError, match="refusal"):
        client.complete("x", purpose="map:test")
    row = client._db.execute("SELECT error FROM llm_calls").fetchone()
    assert "refusal" in row[0]


def test_concrete_model_id_passes_through_unresolved(tmp_path):
    # A name outside the tier table is a deliberate pin, not an error.
    client, fake = make_api_client(tmp_path, responses=[api_response()])
    client.complete("x", purpose="compose", model="claude-sonnet-5")
    assert fake.calls[0]["model"] == "claude-sonnet-5"


def test_backend_selected_from_config(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "LLM_BACKEND", "cli")
    assert isinstance(LLMClient(db_path=tmp_path / "a.db")._backend, CLIBackend)

    created = []
    monkeypatch.setattr(llm, "AnthropicBackend",
                        lambda: created.append(True) or SimpleNamespace(name="api"))
    monkeypatch.setattr(config, "LLM_BACKEND", "api")
    LLMClient(db_path=tmp_path / "b.db")
    assert created == [True]


def test_ledger_migrates_pre_backend_schema(tmp_path):
    # A ledger created before 2026-07-30 lacks the backend column; opening
    # it must add the column without losing rows.
    db_path = tmp_path / "old.db"
    old = sqlite3.connect(db_path)
    old.executescript("""
        CREATE TABLE llm_calls (
            id INTEGER PRIMARY KEY, ts_utc TEXT NOT NULL, model TEXT NOT NULL,
            purpose TEXT NOT NULL, package_id TEXT, granule_id TEXT,
            input_tokens INTEGER NOT NULL DEFAULT 0,
            output_tokens INTEGER NOT NULL DEFAULT 0,
            duration_ms INTEGER, error TEXT);
        INSERT INTO llm_calls (ts_utc, model, purpose, input_tokens, output_tokens)
        VALUES ('2026-07-29T12:00:00.000', 'haiku', 'map:old', 500, 40);
    """)
    old.commit()
    old.close()

    client = LLMClient(db_path=db_path,
                       runner=lambda *a, **kw: FakeProc(stdout=cli_json()))
    client.complete("new call", purpose="map:new")
    rows = client._db.execute(
        "SELECT purpose, backend FROM llm_calls ORDER BY id").fetchall()
    assert rows == [("map:old", "cli"), ("map:new", "cli")]


def test_throttle_unset_means_unlimited(tmp_path):
    # The default: DAILY_TOKEN_THROTTLE is None and no start gate fires.
    assert config.DAILY_TOKEN_THROTTLE is None
    client, calls = make_client(tmp_path, [FakeProc(stdout=cli_json())])
    client.complete("x", purpose="map:test")
    assert len(calls) == 1


def test_throttle_pauses_at_the_ledger_figure(tmp_path, monkeypatch):
    """GUIDE §6 r8 (operator, 2026-08-02): the on-demand throttle. Counted
    from the ledger — the fetch-log budget pattern — and it gates call
    STARTS: the call that crosses the figure completes; the next refuses."""
    monkeypatch.setattr(config, "DAILY_TOKEN_THROTTLE", 200)
    client, calls = make_client(
        tmp_path, [FakeProc(stdout=cli_json(inp=250)), FakeProc(stdout=cli_json())])
    client.complete("first", purpose="map:test")   # 258 in-tokens logged
    with pytest.raises(llm.TokenBudgetExceededError):
        client.complete("second", purpose="map:test")
    assert len(calls) == 1, "the backend must not be reached once throttled"


def test_throttle_error_is_the_pause_kind(tmp_path):
    """Worker.run_cycle records BudgetExceededError as paused-not-failed;
    the throttle must ride that path, not the error streak."""
    from fapd.client import BudgetExceededError

    assert issubclass(llm.TokenBudgetExceededError, BudgetExceededError)


def test_throttle_counts_across_clients_via_the_ledger(tmp_path, monkeypatch):
    """Enforcement is cross-process by construction: a second client over
    the same ledger sees the first client's spend."""
    monkeypatch.setattr(config, "DAILY_TOKEN_THROTTLE", 100)
    first, _ = make_client(tmp_path, [FakeProc(stdout=cli_json(inp=250))])
    first.complete("x", purpose="map:test")
    second, calls = make_client(tmp_path, [FakeProc(stdout=cli_json())])
    with pytest.raises(llm.TokenBudgetExceededError):
        second.complete("y", purpose="map:test")
    assert not calls


def test_prompt_size_guard_fails_loudly_and_is_ledgered(tmp_path, monkeypatch):
    """Review R1/D3: one call must never carry an unbounded prompt. The
    refusal is ledgered (nothing bypasses logging) and raises an LLMError
    so the r14/R3 ceilings bound any retries."""
    monkeypatch.setattr(config, "LLM_MAX_PROMPT_CHARS", 50)
    client, calls = make_client(tmp_path, [FakeProc(stdout=cli_json())])
    with pytest.raises(llm.PromptSizeError):
        client.complete("y" * 51, purpose="compose:day")
    assert not calls, "the backend must not see an oversized prompt"
    row = client._db.execute("SELECT error, input_tokens FROM llm_calls").fetchone()
    assert "prompt size guard" in row[0] and row[1] == 0
    assert issubclass(llm.PromptSizeError, LLMError)


# ------------------------------------------- transient zero-billed retry --


def _error_envelope(billed=0):
    """The 2026-08-03 failure shape: is_error, no API time, no billing."""
    usage = {"input_tokens": billed, "output_tokens": 0,
             "cache_read_input_tokens": 0, "cache_creation_input_tokens": 0}
    return json.dumps({"is_error": True, "duration_api_ms": 0,
                       "num_turns": 1, "stop_reason": "stop_sequence",
                       "usage": usage, "modelUsage": {}, "result": ""})


def test_zero_billed_cli_failure_retries_once_and_succeeds(tmp_path):
    """The 2026-08-03 insight failure, replayed: the envelope reports
    zero tokens billed, so one free retry runs — and both attempts are
    in the ledger, because nothing bypasses logging."""
    client, calls = make_client(tmp_path, [
        FakeProc(stdout=_error_envelope(), returncode=1),
        FakeProc(stdout=cli_json("recovered")),
    ])
    r = client.complete("x", purpose="insight:suggestions")
    assert r["text"] == "recovered"
    assert len(calls) == 2
    rows = client._db.execute(
        "SELECT error, input_tokens FROM llm_calls ORDER BY id").fetchall()
    assert len(rows) == 2
    assert "zero tokens billed" in rows[0][0]
    assert rows[1][0] is None and rows[1][1] == 108


def test_transient_failures_raise_after_the_bounded_ladder(tmp_path, monkeypatch):
    """Updated 2026-08-24 (BUG-1): the ladder is config.LLM_TRANSIENT_ATTEMPTS
    calls with a wait between them, not exactly one immediate retry —
    still zero-billed only, still every attempt ledgered."""
    monkeypatch.setattr(config, "LLM_TRANSIENT_ATTEMPTS", 3)
    client, calls = make_client(tmp_path, [
        FakeProc(stdout=_error_envelope(), returncode=1),
        FakeProc(stdout=_error_envelope(), returncode=1),
        FakeProc(stdout=_error_envelope(), returncode=1),
    ])
    waits = []
    client._sleep = waits.append
    with pytest.raises(LLMError, match="after 3 zero-billed attempt"):
        client.complete("x", purpose="insight:suggestions")
    assert len(calls) == 3                      # the ladder, never more
    assert waits == [2.0, 4.0]                  # 2**attempt, no provider hint
    n = client._db.execute("SELECT COUNT(*) FROM llm_calls").fetchone()[0]
    assert n == 3                               # every attempt ledgered
    assert client.unavailable is None           # an outage, not a refusal


def test_billed_envelope_failure_is_never_retried(tmp_path):
    """An is_error envelope that DID bill tokens may have done real work
    server-side; re-sending it automatically is the expensive path the
    project forbids (GUIDE §6) — one call, immediate raise."""
    client, calls = make_client(tmp_path, [
        FakeProc(stdout=_error_envelope(billed=5000), returncode=1),
    ])
    with pytest.raises(LLMError, match="not retried"):
        client.complete("x", purpose="map:test")
    assert len(calls) == 1


def test_plain_cli_failure_is_never_retried(tmp_path):
    """A non-envelope failure (no usage report) cannot prove it was
    unbilled: no retry — the pre-existing behavior, pinned."""
    client, calls = make_client(tmp_path, [
        FakeProc(stderr="boom", returncode=1)])
    with pytest.raises(LLMError):
        client.complete("x", purpose="map:test")
    assert len(calls) == 1


def test_zero_exit_error_envelope_is_not_silent_garbage(tmp_path):
    """The CLI can exit 0 while reporting is_error in the envelope; that
    must raise (and retry, when unbilled), never return empty text as a
    completion."""
    client, calls = make_client(tmp_path, [
        FakeProc(stdout=_error_envelope(), returncode=0),
        FakeProc(stdout=cli_json("recovered")),
    ])
    r = client.complete("x", purpose="map:test")
    assert r["text"] == "recovered"
    assert len(calls) == 2


# ---- Gemini / Google AI Studio backend tests


class FakeGeminiResponse:
    def __init__(self, status_code=200, json_data=None, text=""):
        self.status_code = status_code
        self._json_data = json_data or {}
        self.text = text or json.dumps(self._json_data)

    def json(self):
        return self._json_data


def gemini_json(text="gemini summary", inp=120, out=30, finish_reason="STOP"):
    return {
        "candidates": [
            {
                "content": {"parts": [{"text": text}], "role": "model"},
                "finishReason": finish_reason,
            }
        ],
        "usageMetadata": {
            "promptTokenCount": inp,
            "candidatesTokenCount": out,
            "totalTokenCount": inp + out,
        },
    }


class FakeGeminiRequester:
    def __init__(self, responses=None, error=None):
        self.calls = []
        self._responses = responses or []
        self._error = error

    def __call__(self, url, json=None, headers=None, timeout=None):
        self.calls.append({"url": url, "json": json, "headers": headers, "timeout": timeout})
        if self._error is not None:
            raise self._error
        return self._responses.pop(0)


def make_gemini_client(tmp_path, **fake_kwargs):
    fake = FakeGeminiRequester(**fake_kwargs)
    backend = llm.GeminiBackend(api_key="fake-gemini-key", requester=fake)
    client = LLMClient(db_path=tmp_path / "ledger.db", backend=backend)
    return client, fake


def test_gemini_backend_resolves_tier_and_ledgers_backend(tmp_path):
    client, fake = make_gemini_client(
        tmp_path, responses=[FakeGeminiResponse(json_data=gemini_json())]
    )
    r = client.complete("summarize", purpose="map:test", model=config.MAP_MODEL)
    assert "gemini-2.5-flash" in fake.calls[0]["url"]
    assert fake.calls[0]["json"]["contents"][0]["parts"][0]["text"] == "summarize"
    assert r["text"] == "gemini summary"
    assert r["input_tokens"] == 120
    assert r["output_tokens"] == 30
    assert r["model"] == config.LLM_MODELS["gemini"]["haiku"]
    row = client._db.execute("SELECT backend, model FROM llm_calls").fetchone()
    assert row == ("gemini", config.LLM_MODELS["gemini"]["haiku"])


def test_gemini_failure_is_ledgered_and_raises(tmp_path):
    client, _ = make_gemini_client(
        tmp_path,
        responses=[FakeGeminiResponse(status_code=500, text="Internal Server Error")
                   for _ in range(config.LLM_TRANSIENT_ATTEMPTS)],
    )
    client._sleep = lambda s: None
    with pytest.raises(LLMError, match="HTTP 500"):
        client.complete("x", purpose="map:test")
    row = client._db.execute("SELECT backend, error, input_tokens FROM llm_calls").fetchone()
    assert row[0] == "gemini" and "HTTP 500" in row[1] and row[2] == 0
    assert client.unavailable is None           # a 5xx outage never trips the breaker


def test_gemini_5xx_outage_does_not_trip_the_breaker_but_quota_429_does(tmp_path):
    client, fake = make_gemini_client(
        tmp_path,
        responses=[FakeGeminiResponse(status_code=503, text="overloaded"),
                   FakeGeminiResponse(json_data=gemini_json("back"))],
    )
    client._sleep = lambda s: None
    assert client.complete("x", purpose="map:test")["text"] == "back"
    assert client.unavailable is None

    quota = FakeGeminiResponse(status_code=429, text=_GEMINI_QUOTA_BODY)
    client, fake = make_gemini_client(
        tmp_path, responses=[quota] * config.LLM_TRANSIENT_ATTEMPTS)
    waits = []
    client._sleep = waits.append
    with pytest.raises(llm.ProviderUnavailableError) as info:
        client.complete("x", purpose="map:batch1")
    assert info.value.reason == "quota exhausted"
    assert client.unavailable == "quota exhausted"
    assert len(fake.calls) == config.LLM_TRANSIENT_ATTEMPTS
    assert waits == [37.0] * (config.LLM_TRANSIENT_ATTEMPTS - 1)  # the provider's hint
    # …and the next call never reaches the provider: ledgered, zero, raised.
    with pytest.raises(llm.ProviderUnavailableError):
        client.complete("y", purpose="map:batch2")
    assert len(fake.calls) == config.LLM_TRANSIENT_ATTEMPTS
    rows = client._db.execute(
        "SELECT error, input_tokens FROM llm_calls ORDER BY id").fetchall()
    assert rows[-1][0] == "provider unavailable: quota exhausted (short-circuit)"
    assert all(r[1] == 0 for r in rows if r[0])   # every failed attempt, zero-billed
    assert client.status() == {"backend": "gemini",
                               "unavailable": "quota exhausted",
                               "models_used": [], "backends_used": []}


_GEMINI_QUOTA_BODY = json.dumps({"error": {
    "code": 429,
    "message": ("You exceeded your current quota, please check your plan and"
                " billing details.\n* Quota exceeded for metric:"
                " generativelanguage.googleapis.com/generate_content_free_tier_requests,"
                " limit: 20, model: gemini-2.5-flash\nPlease retry in 36.962849995s."),
    "status": "RESOURCE_EXHAUSTED",
    "details": [{"@type": "type.googleapis.com/google.rpc.RetryInfo",
                 "retryDelay": "37s"}],
}})


def test_retry_hint_parsing():
    assert llm.parse_retry_hint(_GEMINI_QUOTA_BODY) == 37.0        # retryDelay wins
    assert llm.parse_retry_hint('{"error": {"message": "Please retry in 36.96s."}}') == 36.96
    assert llm.parse_retry_hint("plain text, retry in 5s please") == 5.0
    assert llm.parse_retry_hint("nothing here") is None
    assert llm.parse_retry_hint(None, {"Retry-After": "12"}) == 12.0
    assert llm.parse_retry_hint(None, {"retry-after": "Wed, 21 Oct 2026 07:28:00 GMT"}) is None


def test_gemini_retry_after_header_is_honored_and_capped(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "LLM_RETRY_MAX_WAIT_S", 10)
    monkeypatch.setattr(config, "LLM_TRANSIENT_ATTEMPTS", 2)
    hinted = FakeGeminiResponse(status_code=503, text="busy")
    hinted.headers = {"Retry-After": "600"}
    client, _ = make_gemini_client(
        tmp_path, responses=[hinted, FakeGeminiResponse(json_data=gemini_json("ok"))])
    waits = []
    client._sleep = waits.append
    assert client.complete("x", purpose="map:test")["text"] == "ok"
    assert waits == [10.0]                      # header 600 s, capped at the policy max
    assert client.status()["models_used"] == [config.LLM_MODELS["gemini"]["haiku"]]


def test_gemini_auth_failure_trips_immediately(tmp_path):
    client, fake = make_gemini_client(
        tmp_path, responses=[FakeGeminiResponse(status_code=403, text="PERMISSION_DENIED")])
    with pytest.raises(llm.ProviderUnavailableError) as info:
        client.complete("x", purpose="map:test")
    assert info.value.reason == "not authenticated"
    assert len(fake.calls) == 1                 # not a transient: no ladder


def test_gemini_missing_key_is_unavailable_at_construction(tmp_path, monkeypatch):
    for var in ("GOOGLE_GEMINI_API_KEY", "GEMINI_API_KEY", "GOOGLE_API_KEY"):
        monkeypatch.delenv(var, raising=False)
    fake = FakeGeminiRequester(responses=[])
    client = LLMClient(db_path=tmp_path / "g.db",
                       backend=llm.GeminiBackend(requester=fake))
    assert client.unavailable == "not authenticated"
    with pytest.raises(llm.ProviderUnavailableError):
        client.complete("x", purpose="map:test")
    assert fake.calls == []
    row = client._db.execute("SELECT backend, error FROM llm_calls").fetchone()
    assert row == ("gemini", "provider unavailable: not authenticated (short-circuit)")


# ---------------------------------------- the CLI refusal and the breaker --


def _refusal_envelope():
    """The 2026-08-14 envelope: zero-billed, and it would have said the
    same thing 35 more times (it did)."""
    data = json.loads(_error_envelope())
    data["result"] = ("Your organization has disabled Claude subscription access"
                      " for Claude Code · Use an Anthropic API key instead")
    return json.dumps(data)


def test_cli_subscription_refusal_trips_the_breaker(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "LLM_TRANSIENT_ATTEMPTS", 2)
    client, calls = make_client(tmp_path, [
        FakeProc(stdout=_refusal_envelope(), returncode=1),
        FakeProc(stdout=_refusal_envelope(), returncode=1),
        FakeProc(stdout=cli_json("never asked")),
    ])
    client._sleep = lambda s: None
    with pytest.raises(llm.ProviderUnavailableError) as info:
        client.complete("x", purpose="map:batch1")
    assert info.value.reason == "provider refused"
    with pytest.raises(llm.ProviderUnavailableError):
        client.complete("y", purpose="map:batch2")
    assert len(calls) == 2                      # the third proc was never run
    assert client.status()["unavailable"] == "provider refused"


def test_classify_unavailable_table():
    f = llm.classify_unavailable
    assert f("Your organization has disabled Claude subscription access") == "provider refused"
    assert f("Not logged in · run claude login") == "not authenticated"
    assert f("Invalid API key") == "not authenticated"
    assert f("anything", 401) == "not authenticated"
    assert f("Your credit balance is too low") == "quota exhausted"
    assert f("You've hit your 5-hour limit · resets 5:30am (UTC)") == "quota exhausted"
    assert f(_GEMINI_QUOTA_BODY, 429) == "quota exhausted"
    assert f("Rate limit exceeded", 429) == "quota exhausted"
    assert f("Rate limit exceeded", None) is None   # bare text, no status: not decisive
    assert f("Internal Server Error", 500) is None
    assert f("refusal: the model declined") is None


# ------------------------------------------------ NullBackend / selection --


def test_null_backend_ledgers_and_raises(tmp_path):
    client = LLMClient(db_path=tmp_path / "n.db", backend=llm.NullBackend())
    assert client.unavailable == "disabled"
    with pytest.raises(llm.ProviderUnavailableError) as info:
        client.complete("x", purpose="map:batch1", package_id="P1")
    assert info.value.reason == "disabled"
    row = client._db.execute(
        "SELECT backend, model, error, input_tokens, package_id FROM llm_calls").fetchone()
    assert row == ("none", config.LLM_MODELS.get("none", {}).get("haiku", "haiku"),
                   "provider unavailable: disabled (short-circuit)", 0, "P1")
    assert client.status() == {"backend": "none", "unavailable": "disabled",
                               "models_used": [], "backends_used": []}


def test_null_backend_reason_is_free_text_for_the_ledger(tmp_path):
    client = LLMClient(db_path=tmp_path / "n.db",
                       backend=llm.NullBackend("disabled by operator"))
    with pytest.raises(llm.ProviderUnavailableError):
        client.complete("x", purpose="compose:day-in-review")
    row = client._db.execute("SELECT error FROM llm_calls").fetchone()
    assert "disabled by operator" in row[0]


def test_none_selects_the_null_backend(tmp_path, monkeypatch):
    for value in ("none", "off", "disabled", "NONE "):
        monkeypatch.setattr(config, "LLM_BACKEND", value.strip().lower())
        client = LLMClient(db_path=tmp_path / "n.db")
        assert isinstance(client._backend, llm.NullBackend)
        assert client.unavailable == "disabled"


def test_unknown_backend_is_a_configuration_error(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "LLM_BACKEND", "gemni")   # the typo that used to bill the CLI
    with pytest.raises(ValueError, match="not a backend; accepted: api, cli"):
        LLMClient(db_path=tmp_path / "x.db")
    monkeypatch.setattr(config, "LLM_BACKEND", "")
    assert isinstance(LLMClient(db_path=tmp_path / "y.db")._backend, CLIBackend)


def test_api_backend_missing_key_is_unavailable_at_construction(tmp_path, monkeypatch):
    monkeypatch.delenv("ANTHROPIC_API_KEY", raising=False)
    backend = AnthropicBackend()
    assert backend.unavailable == "not authenticated"
    client = LLMClient(db_path=tmp_path / "a.db", backend=backend)
    with pytest.raises(llm.ProviderUnavailableError):
        client.complete("x", purpose="map:test")


def test_api_backend_builds_the_installed_sdk_client_offline(monkeypatch):
    # Every other API-backend test injects a fake client, so nothing else
    # touches the installed SDK. This pins the three things AnthropicBackend
    # takes from it: a client that constructs without a request, a callable
    # messages.create, and HTTP errors that carry status_code (which
    # classify_unavailable reads). A major SDK upgrade that moved any of
    # them fails here, not on the first paid call (anthropic 0.120.2 to
    # 2.8.0, 2026-11-16, which also moved the HTTP layer to httpx2).
    anthropic = pytest.importorskip("anthropic")
    httpx2 = pytest.importorskip("httpx2")
    monkeypatch.setenv("ANTHROPIC_API_KEY", "test-key-not-a-real-key")
    backend = AnthropicBackend()
    assert backend.unavailable is None
    assert isinstance(backend._client, anthropic.Anthropic)
    assert callable(backend._client.messages.create)
    response = httpx2.Response(
        503, request=httpx2.Request("POST", "https://api.anthropic.com/v1/messages"))
    err = anthropic.APIStatusError("overloaded", response=response, body=None)
    assert isinstance(err, anthropic.APIError) and err.status_code == 503


def test_api_rate_limit_and_auth_errors_trip_the_breaker(tmp_path):
    class RateLimited(RuntimeError):
        status_code = 429

    client, fake = make_api_client(tmp_path, error=RateLimited("rate_limit_error"))
    with pytest.raises(llm.ProviderUnavailableError) as info:
        client.complete("x", purpose="map:test")
    assert info.value.reason == "quota exhausted"
    assert len(fake.calls) == 1                 # the SDK already retried; we do not
    assert client.unavailable == "quota exhausted"


def test_status_tracks_models_used(tmp_path):
    client, _ = make_client(tmp_path, [FakeProc(stdout=cli_json()),
                                       FakeProc(stdout=cli_json())])
    assert client.status()["models_used"] == []
    client.complete("a", purpose="map:test", model="haiku")
    client.complete("b", purpose="compose:day-in-review", model="opus")
    assert client.status() == {"backend": "cli", "unavailable": None,
                               "models_used": ["haiku", "opus"],
                               "backends_used": ["cli"]}


def test_provider_unavailable_is_an_llm_error():
    exc = llm.ProviderUnavailableError("quota exhausted")
    assert isinstance(exc, LLMError)
    assert exc.reason == "quota exhausted" and exc.unavailable == "quota exhausted"
    assert exc.reason in llm.UNAVAILABLE_REASONS


def test_gemini_429_is_transient_error_and_retries(tmp_path):
    client, fake = make_gemini_client(
        tmp_path,
        responses=[
            FakeGeminiResponse(status_code=429, text="Rate limit exceeded"),
            FakeGeminiResponse(json_data=gemini_json("recovered")),
        ],
    )
    r = client.complete("x", purpose="map:test")
    assert r["text"] == "recovered"
    assert len(fake.calls) == 2
    rows = client._db.execute("SELECT error, input_tokens FROM llm_calls ORDER BY id").fetchall()
    assert len(rows) == 2
    assert "429" in rows[0][0]


def test_gemini_refusal_is_ledgered_and_raises(tmp_path):
    client, _ = make_gemini_client(
        tmp_path,
        responses=[FakeGeminiResponse(json_data=gemini_json(finish_reason="SAFETY"))],
    )
    with pytest.raises(LLMError, match="refusal"):
        client.complete("x", purpose="map:test")
    row = client._db.execute("SELECT error FROM llm_calls").fetchone()
    assert "refusal" in row[0]


def test_gemini_backend_selected_from_config(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "LLM_BACKEND", "gemini")
    monkeypatch.setenv("GOOGLE_GEMINI_API_KEY", "dummy-key")
    client = LLMClient(db_path=tmp_path / "g.db")
    assert isinstance(client._backend, llm.GeminiBackend)



# --------------------------------- the CLI's session window (2026-08-25/26) --


def _session_limit_envelope(text="You've hit your session limit · resets 8:10pm (UTC)"):
    """The production envelope of 2026-08-25 16:42Z / 2026-08-26 20:03Z:
    zero-billed, and it said the same thing every cycle until the
    subscription's five-hour window reset."""
    data = json.loads(_error_envelope())
    data["result"] = text
    return json.dumps(data)


def test_cli_session_limit_is_quota_class_and_trips_after_the_ladder(tmp_path, monkeypatch,
                                                                     caplog):
    """Before: a plain transient — three attempts, 2 s / 4 s, a bare
    LLMError, and the analyze worker's next cycle hammered again. Now the
    ladder still runs (zero-billed, so it is free) but exhausts into the
    breaker, and the reset the CLI named is logged once at the trip."""
    monkeypatch.setattr(config, "LLM_TRANSIENT_ATTEMPTS", 3)
    client, calls = make_client(tmp_path, [
        FakeProc(stdout=_session_limit_envelope(), returncode=1),
        FakeProc(stdout=_session_limit_envelope(), returncode=1),
        FakeProc(stdout=_session_limit_envelope(), returncode=1),
        FakeProc(stdout=cli_json("never asked")),
    ])
    waits = []
    client._sleep = waits.append
    with (caplog.at_level("WARNING", logger="fapd.llm"),
          pytest.raises(llm.ProviderUnavailableError) as info):
        client.complete("x", purpose="map:batch1")
    assert info.value.reason == "quota exhausted"
    assert client.status()["unavailable"] == "quota exhausted"
    assert len(calls) == 3                      # the ladder, never more
    # The reset hint is hours away; the ladder waits the policy cap, not
    # the hint — a three-hour sleep inside a worker thread is the bug
    # this must not introduce.
    assert waits == [float(config.LLM_RETRY_MAX_WAIT_S)] * 2
    # (The ladder's attempt lines echo the envelope text; the trip line
    # is the one that states the reset in UTC.)
    resets = [r for r in caplog.records if "unavailable for this run" in r.getMessage()]
    assert len(resets) == 1 and resets[0].levelname == "WARNING"
    assert "resets 20:10 UTC" in resets[0].getMessage()
    # …and the next call never reaches the CLI: ledgered, zero, raised.
    with pytest.raises(llm.ProviderUnavailableError):
        client.complete("y", purpose="map:batch2")
    assert len(calls) == 3
    rows = client._db.execute(
        "SELECT error, input_tokens FROM llm_calls ORDER BY id").fetchall()
    assert len(rows) == 4
    assert all(r[1] == 0 for r in rows)
    assert rows[-1][0] == "provider unavailable: quota exhausted (short-circuit)"


def test_cli_limit_envelope_wordings_are_all_quota_class():
    """The wordings the CLI has used for its subscription windows, and one
    it has not used yet: an envelope naming a limit and its reset is the
    window, whatever the words. Bare "rate limit" text stays undecided
    for an HTTP body without a status (test_classify_unavailable_table);
    the CLI envelope has no status, so there it is decisive."""
    for text in ("You've hit your session limit · resets 8:10pm (UTC)",
                 "You've hit your usage limit · resets 5:10pm (America/Los_Angeles)",
                 "Rate limit reached · resets 9am (UTC)",
                 "You've hit your 5-hour limit · resets 5:30am (UTC)",   # 2026-12-07
                 "You've reached your weekly limit · resets 9am (UTC)"):  # not seen yet
        err = CLIBackend._envelope_error(json.loads(_session_limit_envelope(text)))
        assert isinstance(err, llm.TransientLLMError), text
        assert err.unavailable == "quota exhausted", text
        assert err.retry_after is not None and err.retry_after > 0, text
    # A limit envelope that DID bill stays the never-retried kind, but
    # still trips the breaker: the refusal is the same either way.
    data = json.loads(_error_envelope(billed=12))
    data["result"] = "You've hit your session limit · resets 8:10pm (UTC)"
    err = CLIBackend._envelope_error(data)
    assert type(err) is LLMError and err.unavailable == "quota exhausted"
    assert llm.classify_unavailable("Rate limit exceeded", None) is None  # unchanged
    # A limit with no reset is about this prompt, not the window: an
    # ordinary failure, never the breaker.
    err = CLIBackend._envelope_error(json.loads(
        _session_limit_envelope("Prompt is over the output limit for this model")))
    assert err.unavailable is None


def test_parse_cli_reset_hint():
    f = llm.parse_cli_reset_hint
    now = dt.datetime(2026, 8, 25, 16, 42, tzinfo=dt.UTC)      # the incident
    assert f("You've hit your session limit · resets 8:10pm (UTC)", now) == 3.0 * 3600 + 28 * 60
    # am, and a zone that is not UTC: 5:10pm Pacific on 08-25 is 00:10Z 08-26.
    assert f("resets 5:10pm (America/Los_Angeles)", now) == 7.0 * 3600 + 28 * 60
    assert f("resets 9am (UTC)", now) == (24 - 16) * 3600 - 42 * 60 + 9 * 3600  # tomorrow
    # Next occurrence: a time already past today rolls to tomorrow.
    assert f("resets 4:00pm (UTC)", now) == 24 * 3600 - 42 * 60
    # 12-hour clock edges.
    assert f("resets 12:00am (UTC)", now) == 7 * 3600 + 18 * 60
    assert f("resets 12:30pm (UTC)", dt.datetime(2026, 8, 25, 12, 0, tzinfo=dt.UTC)) == 1800.0
    # Unparseable: no hint, an unknown zone, an impossible time, no text.
    assert f("Your organization has disabled Claude subscription access", now) is None
    assert f("resets 8:10pm (Mars/Olympus_Mons)", now) is None
    assert f("resets 13:10pm (UTC)", now) is None
    assert f("resets 8:70pm (UTC)", now) is None
    assert f("", now) is None
    assert f(None, now) is None
    # No `now`: the clock — still a positive interval under a day.
    secs = f("resets 8:10pm (UTC)")
    assert 0 < secs <= 24 * 3600


def test_cli_reset_hint_is_ignored_on_the_plain_transient_path(tmp_path, monkeypatch):
    """A zero-billed hiccup with no limit wording keeps the 2**attempt
    ladder — the hint parser must not invent a wait from unrelated text."""
    monkeypatch.setattr(config, "LLM_TRANSIENT_ATTEMPTS", 2)
    client, _ = make_client(tmp_path, [
        FakeProc(stdout=_error_envelope(), returncode=1),
        FakeProc(stdout=cli_json("ok")),
    ])
    waits = []
    client._sleep = waits.append
    assert client.complete("x", purpose="map:test")["text"] == "ok"
    assert waits == [2.0]
    assert client.unavailable is None


# ---- GUIDE §6 r7 explicit failover (LLM_BACKEND_FALLBACK)
#
# The incident these pin: 2026-09-01, the CLI's session limit was open
# from 00:08 UTC, the 04:28 finalizer's first call exhausted the ladder
# and tripped the breaker, and compose/sections/tags were skipped — so
# the digest published with no Day in Review. The limit reset at 04:40.


def make_failover_client(tmp_path, procs, gemini_responses=None, fallback="gemini",
                         gemini_key="fake-gemini-key"):
    """A CLI-primary client whose fallback is a Gemini backend built from
    injected fakes — the two existing seams (runner, requester) wired
    together, so neither backend's internals are reached into."""
    calls = []

    def runner(cmd, **kwargs):
        calls.append({"cmd": cmd, "input": kwargs.get("input")})
        return procs.pop(0)

    fake = FakeGeminiRequester(responses=list(gemini_responses or []))
    # `fallback` takes a ready backend as well as a name — the same
    # injection the `backend=` parameter uses, so the hop lands on the
    # fake requester instead of a real HTTP client.
    if fallback == "gemini":
        fallback = llm.GeminiBackend(api_key=gemini_key, requester=fake)
    client = LLMClient(db_path=tmp_path / "ledger.db", runner=runner,
                       fallback=fallback)
    return client, calls, fake


def _ledger(client):
    return client._db.execute(
        "SELECT backend, model, input_tokens, error FROM llm_calls ORDER BY id"
    ).fetchall()


def test_session_limit_fails_over_to_the_fallback_and_serves_the_call(
        tmp_path, monkeypatch, caplog):
    """The Sept 1 shape: the CLI exhausts its ladder on the real session
    limit envelope, and the SAME prompt is then served by the fallback."""
    monkeypatch.setattr(config, "LLM_TRANSIENT_ATTEMPTS", 3)
    client, calls, fake = make_failover_client(
        tmp_path,
        [FakeProc(stdout=_session_limit_envelope(), returncode=1)] * 3,
        [FakeGeminiResponse(json_data=gemini_json("day in review"))],
    )
    client._sleep = lambda s: None
    with caplog.at_level("WARNING", logger="fapd.llm"):
        result = client.complete("x", purpose="compose:day-in-review")
    assert result["text"] == "day in review"
    assert len(calls) == 3                       # the CLI ladder, never more
    assert len(fake.calls) == 1                  # one hop, one call
    assert client.unavailable is None            # the run continues
    # The hop is explicit and logged, naming both providers (r7).
    hop = [r for r in caplog.records if "LLM failover:" in r.getMessage()]
    assert len(hop) == 1 and hop[0].levelname == "WARNING"
    assert "cli" in hop[0].getMessage() and "gemini" in hop[0].getMessage()
    assert "quota exhausted" in hop[0].getMessage()


def test_five_hour_limit_fails_over_2026_12_07(tmp_path, monkeypatch):
    """The 2026-12-07 finalizer: every call came back as this zero-billed
    envelope, the breaker never tripped because the wording was new, and
    the fallback was never tried. The same envelope now hops."""
    monkeypatch.setattr(config, "LLM_TRANSIENT_ATTEMPTS", 3)
    envelope = _session_limit_envelope("You've hit your 5-hour limit · resets 5:30am (UTC)")
    client, calls, fake = make_failover_client(
        tmp_path,
        [FakeProc(stdout=envelope, returncode=1)] * 3,
        [FakeGeminiResponse(json_data=gemini_json("day in review"))],
    )
    client._sleep = lambda s: None
    result = client.complete("x", purpose="compose:day-in-review")
    assert result["text"] == "day in review"
    assert len(calls) == 3 and len(fake.calls) == 1
    assert client.status()["backends_used"] == ["gemini"]


def test_failover_ledgers_each_call_under_the_backend_that_served_it(tmp_path, monkeypatch):
    """r7: the ledger's backend column is the provenance of which
    provider produced a given output, failures included."""
    monkeypatch.setattr(config, "LLM_TRANSIENT_ATTEMPTS", 2)
    client, _, _ = make_failover_client(
        tmp_path,
        [FakeProc(stdout=_session_limit_envelope(), returncode=1)] * 2,
        [FakeGeminiResponse(json_data=gemini_json("ok", inp=120, out=30))],
    )
    client._sleep = lambda s: None
    client.complete("x", purpose="map:batch1", model="haiku")
    rows = _ledger(client)
    assert [r[0] for r in rows] == ["cli", "cli", "gemini"]
    assert all(r[3] for r in rows[:2])           # the CLI rows carry the error
    assert rows[-1][3] is None and rows[-1][2] == 120


def test_failover_reresolves_the_tier_for_the_new_backend(tmp_path, monkeypatch):
    """The bug this exists to prevent: "haiku" is "haiku" on the CLI and
    "gemini-2.5-flash" on Gemini. Handing the fallback the primary's
    model name would call a model that does not exist there."""
    monkeypatch.setattr(config, "LLM_TRANSIENT_ATTEMPTS", 1)
    client, _, fake = make_failover_client(
        tmp_path,
        [FakeProc(stdout=_session_limit_envelope(), returncode=1)],
        [FakeGeminiResponse(json_data=gemini_json("ok"))],
    )
    client._sleep = lambda s: None
    r = client.complete("x", purpose="map:batch1", model="haiku")
    expected = config.LLM_MODELS["gemini"]["haiku"]
    assert r["model"] == expected
    assert expected in fake.calls[0]["url"]
    assert _ledger(client)[-1][1] == expected


def test_failover_attribution_names_every_provider_that_produced_prose(tmp_path, monkeypatch):
    """status() is what the day's Inference row is built from, so a day
    served by two providers must be able to say so."""
    monkeypatch.setattr(config, "LLM_TRANSIENT_ATTEMPTS", 1)
    client, _, _ = make_failover_client(
        tmp_path,
        [FakeProc(stdout=cli_json("first")),
         FakeProc(stdout=_session_limit_envelope(), returncode=1)],
        [FakeGeminiResponse(json_data=gemini_json("second"))],
    )
    client._sleep = lambda s: None
    client.complete("a", purpose="map:batch1", model="haiku")     # cli serves
    client.complete("b", purpose="compose:day-in-review", model="opus")  # hops
    status = client.status()
    assert status["backends_used"] == ["cli", "gemini"]
    assert status["backend"] == "gemini"          # current, not a history
    assert status["models_used"] == sorted(
        {"haiku", config.LLM_MODELS["gemini"]["opus"]})


def test_no_fallback_configured_is_exactly_todays_behaviour(tmp_path, monkeypatch):
    """The default. Nothing about the breaker changes for a client that
    was never given a fallback — this is what keeps the continuous
    AnalyzeWorker on its pause-and-retry contract."""
    monkeypatch.setattr(config, "LLM_TRANSIENT_ATTEMPTS", 2)
    client, calls = make_client(tmp_path, [
        FakeProc(stdout=_session_limit_envelope(), returncode=1),
        FakeProc(stdout=_session_limit_envelope(), returncode=1),
        FakeProc(stdout=cli_json("never asked")),
    ])
    client._sleep = lambda s: None
    with pytest.raises(llm.ProviderUnavailableError):
        client.complete("x", purpose="map:batch1")
    assert client.unavailable == "quota exhausted"
    assert len(calls) == 2
    assert client.status()["backends_used"] == []


def test_unknown_fallback_name_trips_instead_of_crashing(tmp_path, monkeypatch, caplog):
    """A typo in LLM_BACKEND_FALLBACK must not take the finalizer down:
    the day still finalizes mechanically (r15), loudly missing the
    redundancy someone believed it had."""
    monkeypatch.setattr(config, "LLM_TRANSIENT_ATTEMPTS", 1)
    client, _ = make_client(tmp_path, [
        FakeProc(stdout=_session_limit_envelope(), returncode=1)])
    client._fallback = "gemeni"        # the typo
    client._sleep = lambda s: None
    with (caplog.at_level("ERROR", logger="fapd.llm"),
          pytest.raises(llm.ProviderUnavailableError)):
        client.complete("x", purpose="map:batch1")
    assert client.unavailable == "quota exhausted"
    assert any("not a usable backend" in r.getMessage()
               for r in caplog.records if r.levelname == "ERROR")


def test_fallback_without_a_key_trips_instead_of_hopping(tmp_path, monkeypatch, caplog):
    """A fallback whose own backend reports unavailable at construction
    (no GOOGLE_GEMINI_API_KEY) is not a fallback."""
    monkeypatch.setattr(config, "LLM_TRANSIENT_ATTEMPTS", 1)
    monkeypatch.delenv("GOOGLE_GEMINI_API_KEY", raising=False)
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    monkeypatch.delenv("GOOGLE_API_KEY", raising=False)
    client, _ = make_client(tmp_path, [
        FakeProc(stdout=_session_limit_envelope(), returncode=1)])
    client._fallback = "gemini"
    client._sleep = lambda s: None
    with (caplog.at_level("ERROR", logger="fapd.llm"),
          pytest.raises(llm.ProviderUnavailableError)):
        client.complete("x", purpose="map:batch1")
    assert client.unavailable == "quota exhausted"
    assert any("itself unavailable" in r.getMessage() for r in caplog.records)


def test_failover_is_one_hop_only(tmp_path, monkeypatch):
    """The fallback trips too: the run stops there. No chain, no return
    to the primary, no second hop on a later call."""
    monkeypatch.setattr(config, "LLM_TRANSIENT_ATTEMPTS", 1)
    quota = {"error": {"code": 429, "status": "RESOURCE_EXHAUSTED",
                       "message": "Quota exceeded"}}
    client, calls, fake = make_failover_client(
        tmp_path,
        [FakeProc(stdout=_session_limit_envelope(), returncode=1)],
        [FakeGeminiResponse(status_code=429, json_data=quota)],
    )
    client._sleep = lambda s: None
    with pytest.raises(llm.ProviderUnavailableError):
        client.complete("x", purpose="map:batch1")
    assert client.unavailable == "quota exhausted"
    assert len(calls) == 1 and len(fake.calls) == 1
    # A later call short-circuits: no provider is asked again.
    with pytest.raises(llm.ProviderUnavailableError):
        client.complete("y", purpose="compose:day-in-review")
    assert len(calls) == 1 and len(fake.calls) == 1


def test_gemini_key_travels_in_a_header_not_the_url(tmp_path):
    """A URL is the part of a request that gets logged, retried and
    pasted into a bug report; the key must not be in it."""
    client, fake = make_gemini_client(
        tmp_path, responses=[FakeGeminiResponse(json_data=gemini_json())])
    client.complete("x", purpose="map:test")
    call = fake.calls[0]
    assert "fake-gemini-key" not in call["url"]
    assert "key=" not in call["url"]
    assert call["headers"]["x-goog-api-key"] == "fake-gemini-key"


# ---- GUIDE §6 r7 amended 2026-09-27: failover for every caller, with a
# ---- ledger-counted reserve held for the finalizer.
#
# The incident: 2026-09-24 23:22 to 09-26 11:00 UTC the CLI refused every
# call (the subscription was paused pending payment). The finalizer failed
# over; the continuous analyze layer had no fallback and paused for 36 h.


def _seed_gemini_calls(client, n, *, error=None, hours_ago=1):
    ts = (dt.datetime.now(dt.UTC) - dt.timedelta(hours=hours_ago)).strftime(
        "%Y-%m-%dT%H:%M:%S.000+00:00")
    client._db.executemany(
        "INSERT INTO llm_calls (ts_utc, backend, model, purpose, error)"
        " VALUES (?, 'gemini', 'gemini-2.5-flash', 'map:batch1', ?)",
        [(ts, error)] * n)
    client._db.commit()


def _collector_failover_client(tmp_path, procs, gemini_responses, budget):
    client, calls, fake = make_failover_client(tmp_path, procs, gemini_responses)
    client._fallback_budget = budget
    client._sleep = lambda s: None
    return client, calls, fake


def test_collector_fails_over_while_under_its_reserve(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "LLM_TRANSIENT_ATTEMPTS", 1)
    client, _, fake = _collector_failover_client(
        tmp_path, [FakeProc(stdout=_session_limit_envelope(), returncode=1)],
        [FakeGeminiResponse(json_data=gemini_json("summary"))], budget=10)
    _seed_gemini_calls(client, 9)
    assert client.complete("x", purpose="map:batch1")["text"] == "summary"
    assert len(fake.calls) == 1


def test_collector_hop_is_declined_at_its_reserve(tmp_path, monkeypatch, caplog):
    monkeypatch.setattr(config, "LLM_TRANSIENT_ATTEMPTS", 1)
    client, _, fake = _collector_failover_client(
        tmp_path, [FakeProc(stdout=_session_limit_envelope(), returncode=1)],
        [FakeGeminiResponse(json_data=gemini_json("never"))], budget=10)
    _seed_gemini_calls(client, 10)
    with caplog.at_level("WARNING", logger="fapd.llm"), \
            pytest.raises(llm.ProviderUnavailableError):
        client.complete("x", purpose="map:batch1")
    assert fake.calls == []                          # Gemini never touched
    assert any("failover declined" in r.getMessage() for r in caplog.records)


def test_collector_stops_on_the_fallback_when_its_reserve_runs_out(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "LLM_TRANSIENT_ATTEMPTS", 1)
    client, _, fake = _collector_failover_client(
        tmp_path, [FakeProc(stdout=_session_limit_envelope(), returncode=1)],
        [FakeGeminiResponse(json_data=gemini_json("one"))] * 3, budget=5)
    _seed_gemini_calls(client, 4)
    assert client.complete("x", purpose="map:batch1")["text"] == "one"   # the 5th
    with pytest.raises(llm.ProviderUnavailableError):
        client.complete("y", purpose="map:batch2")
    assert len(fake.calls) == 1
    # Later calls short-circuit on the tripped breaker, never reaching Gemini.
    with pytest.raises(llm.ProviderUnavailableError):
        client.complete("z", purpose="map:batch3")
    assert len(fake.calls) == 1


def test_finalizer_client_is_never_capped_by_the_collector_share(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "LLM_TRANSIENT_ATTEMPTS", 1)
    client, _, _fake = make_failover_client(
        tmp_path, [FakeProc(stdout=_session_limit_envelope(), returncode=1)],
        [FakeGeminiResponse(json_data=gemini_json("compose"))])
    client._sleep = lambda s: None
    _seed_gemini_calls(client, 50)                   # far past any share
    assert client.complete("x", purpose="compose:day-in-review")["text"] == "compose"


def test_reserve_counts_real_calls_in_24h_only(tmp_path):
    client, _, _ = make_failover_client(tmp_path, [])
    _seed_gemini_calls(client, 3)                                   # counted
    _seed_gemini_calls(client, 2, error="HTTP 429 quota")           # counted: spent
    _seed_gemini_calls(client, 4, error="provider unavailable: x (short-circuit)")
    _seed_gemini_calls(client, 6, hours_ago=25)                     # outside window
    assert client.fallback_calls_24h("gemini") == 5


def test_collector_budget_from_config(monkeypatch):
    monkeypatch.setattr(config, "LLM_FALLBACK_DAILY_CALLS", 20)
    monkeypatch.setattr(config, "LLM_FALLBACK_COLLECTOR_SHARE", 0.5)
    assert config.collector_fallback_budget() == 10
    monkeypatch.setattr(config, "LLM_FALLBACK_COLLECTOR_SHARE", 0)
    assert config.collector_fallback_budget() == 0   # finalizer-only again
