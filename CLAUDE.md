# CLAUDE.md — agent working guide for FAPD

Project guide for Claude (or any AI agent) working in this repository.
Scope: enough context to navigate confidently and make safe changes.
Living document — update when architecture or conventions shift.

## 1. What this project is

The **Free Agentic Publication Digester (FAPD)** reads the official
publications of the US federal government — congressional proceedings,
bills, the Federal Register, enacted laws, court opinions, agency
releases (web and email) — and produces a daily, cited, opinion-agnostic
digest for people and AI agents. Selection is mechanical and party-blind;
every item cites the official record; a digest that fails validation is
not published, with no override. Full mission and editorial rules:
GUIDE.md §1–§2.

## 2. Governing documents & precedence

- **GUIDE.md** is the editorial constitution — mission, editorial gates,
  respectful-access policy, token economics, provenance. **Changes to it
  precede implementation** (§10). If this file and GUIDE.md ever appear
  to disagree, GUIDE.md wins and this file has a bug — fix this file.
- **WORKLOG.md** — timestamped session log, append-only, **never
  retroactively edited** (entries before 2026-07-28 use the old project
  name; that's deliberate). Private: it lives outside the repository
  (next bullet).
- **Private documents live outside the repository** (operator,
  2026-10-07). The verbose WORKLOG.md, the untracked operations documents
  this file names (`docs/ops/ops-backlog.md`, `findings.md`,
  `SERVER-GUIDE.md`, `AGENT-CVE-GUIDE.md`, `docs/pre-publication-todo.md`,
  `deploy/vps/README.md` and the like) and private notes sit in the
  operator's private research tree under `repo-private/`, at the same
  relative path. A path named here that is not in a clone is there. Never
  recreate them inside the working tree: a deploy ships only what git
  does not ignore (`deploy/common/git-ignored.sh`), but nothing private
  belongs beside a public repository's files at all.
- **docs/schema.md** — the design authority for the SQLite schema;
  `db.py` implements it, not the other way around.
- **docs/accessibility-doctrine.md** — the method of record for
  GUIDE §2a (universal access): the design ladder, the modality table,
  the pattern inventory, how contrast and target size are computed, the
  three verification tiers, and the definition of done for a new
  surface. Subordinate to §2a and may not weaken it. Distinct from
  **docs/accessibility.md** (the dated findings register, never
  retroactively rewritten) and **docs/site/accessibility.md** (the
  public claim).
- **docs/code-standards.md** — engineering rules (see §6).
- **docs/ops/** — operational runbooks and their authorization gates.
- **docs/pre-publication-todo.md** = launch checklist;
  **docs/ops/ops-backlog.md** = operational gaps. An item lives in
  exactly one.

## 3. Stack at a glance

| Thing | Choice |
|---|---|
| Language | Python ≥3.12, `uv`-managed, hatchling build |
| Deps | deliberately few: requests, python-dotenv, pyyaml, pypdf, pillow, markdown, protego, dkimpy, anthropic |
| Storage | SQLite ×3: `data/fapd.db` (pipeline), `data/fetch_log.db` (every HTTP attempt), `data/llm_ledger.db` (every LLM call) |
| Site | static HTML, no framework — `publish.py` renders it; exactly one script (the live page's local-time snippet, code-standards §2 r10); machine discovery documents under `/.well-known/`, `openapi.json`, `auth.md`, Markdown twins by content negotiation (agent-discovery plan, 2026-09-13) |
| MCP | stdlib-only `static-mcp` package (`packages/static-mcp/`, generic and reusable) with FAPD's manifest in `deploy/vps/mcp/`; container `fapd-mcp` behind `fapd-web` at `/mcp`, no host port, no inference; dual-era MCP 2026-07-28 + legacy 2025-11-25/2025-06-18 without sessions (`docs/mcp-server.md`) |
| Lint/tests | ruff (line 100), pytest (1,600+ tests; bare `pytest` collects `tests/` only via pyproject `testpaths` — the dev stack's staged repo copy would otherwise double-collect); `scripts/preflight.sh` before every push, no hosted CI (§8) |
| LLM | pluggable backends: `claude` CLI (default; production again since 2026-08-24) / Anthropic API (`LLM_BACKEND=api`) / Google Gemini (`LLM_BACKEND=gemini`, `GOOGLE_GEMINI_API_KEY`; production 2026-08-15..24) / none (`LLM_BACKEND=none`, GUIDE §6 r15); tier aliases resolved per backend via `config.LLM_MODELS`; an unknown value is an error, not the CLI. `LLM_BACKEND_FALLBACK` is the one-hop failover (GUIDE §6 r7, 2026-09-05; every caller since 2026-09-27, the collector within a ledger-counted reserve) |

## 4. Repository layout

| Path | Role |
|---|---|
| `src/fapd/` | the library — fetch → extract → analyze → report → publish |
| `scripts/` | CLI entry points (plain modules; tests import them via conftest's sys.path insert) |
| `sources/registry.yaml` | the source universe; renders deterministically to SOURCES.md (drift-tested) |
| `digests/` | canonical daily digests (committed) |
| `site/` | derived static site (committed, regenerable) |
| `provenance/manifests/` | committed daily manifests, hash-chained day to day |
| `deploy/vps/` | the Docker stack running on the VPS (source of truth) |
| `packages/static-mcp/` | reusable no-inference MCP server (generic; FAPD is one manifest) |
| `docs/` | schema, research memos, ops runbooks, devnotes |
| `data/` | gitignored local state (DBs, raw archive, captures) |

## 5. Database model — read before editing SQL

- `data/fapd.db` is **WAL mode with 30s busy_timeout** — multi-process
  access is a design feature (collector + finalizer coexist). Honest
  current state: `fetch_log.db` sets busy_timeout but not WAL, and
  `llm_ledger.db` sets neither — aligning the two audit DBs is on the
  Corpus backlog; do not describe all three as WAL until it lands.
- `db.connect()` runs the full `_DDL` (`IF NOT EXISTS`) on every
  connect: schema additions are self-migrating; destructive changes are
  deliberate one-shot scripts, never startup DDL.
- **Request budgets are counted from the fetch log by the client
  itself** — nothing can bypass logging, and enforcement works across
  processes. Same pattern for the LLM ledger.
- Summary tables are keyed by `(package_id, granule_id, prompt_version)`
  — bumping a prompt version regenerates that layer only (GUIDE §6 r5).

## 6. Conventions

See **docs/code-standards.md** — the rules are descriptive of this
codebase first (seams inventory, DI-by-optional-parameter, deterministic
render, zero-LLM-where-SQL-works). Read it before any non-trivial code
change.

## 7. Common commands

```sh
scripts/preflight.sh                          # THE GATE (lint + full suite)
uv run pytest -q                              # full suite
uv run ruff check src/ scripts/ tests/        # lint (preflight also does packages/)
uv run python scripts/run_pipeline.py         # full daily run (EOD finalizer)
uv run python scripts/run_pipeline.py --no-llm # same, mechanical only (GUIDE §6 r15)
uv run python scripts/digest.py --date D      # (re)render one digest (--no-llm: stored rows only)
uv run python scripts/collect.py --once       # one collector cycle (after B-workstream)
uv run python scripts/collect.py --finalize D # finalize day D now: marker + evidence push
                                              # (a bare run_pipeline.py records and pushes nothing)
uv run python scripts/audit.py                # our server footprint
uv run python scripts/sources_doc.py          # regenerate SOURCES.md after registry edits
deploy/dev/scripts/dev-seed.sh                # (operator-gated) pull VPS snapshots
deploy/dev/scripts/dev-up.sh                  # local prod-image render at localhost:8080
```

## 8. Branching & commits

- **main is sacred — for code** (GUIDE §10, verbatim): work on
  `feature/…`, `bug/…`, `arch/…`; **`scripts/preflight.sh` green before
  fast-forward merge.**
- **The gate moved off GitHub on 2026-09-21** (operator). GitHub Actions
  CI was retired and the repository is now a remote for storage; the
  ruleset (id 21668661) was renamed `main: no force-push, no deletion`
  and its `required_status_checks` rule removed — **it had to be, or no
  one could push to `main` again**, since the required `test` check
  would never appear. What survives is deliberate: force-pushes and
  deletion are still refused for everyone including the owner, and the
  **only bypass is the `fapd-pipeline` deploy key** (the nightly
  evidence commit runs no checks before it pushes; removing that bypass
  silently breaks the evidence push — the F-019/F-021 class).
  **Be honest about what changed.** The old gate was enforcement: the
  server refused an untested push. The new one is discipline:
  `scripts/preflight.sh` runs the same three steps the workflow ran
  (`uv sync`, `ruff check src/ scripts/ tests/ packages/`, `pytest -q`)
  and nothing compels you to run it. Run it immediately before the
  push, not an hour earlier — the drift it was written after was a
  compose edit that landed after a green suite and broke a dev/prod
  parity test that had passed minutes before.
  About to edit code on `main`? **STOP and confirm a branch name with
  the operator.** Check `git rev-parse --abbrev-ref HEAD` at task start.
- **Evidence exemption:** `digests/`, `provenance/`, `site/`,
  `SOURCES.md` from pipeline runs commit direct to main. Never mix
  evidence and code paths in one commit.
- Commits: `area: plain-English subject`, **narrative bodies** — the
  why, tradeoffs, what was verified. Future agents read the log to learn
  boundaries; a thin message wastes that signal. **Never amend, squash,
  or force-push to "tidy" recent work** — the messiness is the
  documentation. Trailer: `Co-Authored-By:` per GUIDE §9.
- Status tables and checklists update **in the same commit** as the work
  they describe. "Last reviewed" dates are load-bearing — date-only
  bumps without content review are forbidden.

## 9. Things that are intentional (don't "fix" without asking)

- **gao.gov's 420-second crawl-delay is honored exactly** — the answer
  to slowness is fewer requests (feed-only mode), never faster ones.
- **No daily LLM token cap is enforced yet** — GUIDE §6 rule 8 is
  measure-first; the ledger exists precisely to set the cap from data.
- **The analyze layer only ever works on the current publication day and
  the one before it** (GUIDE §6 r13). Older pending items are deliberate
  disclosure, not a backlog to drain — draining it is what starved the
  digest day on 2026-07-30.
- **Failed requests count against the request budget on purpose** — a 503
  cost the server a request. Do not "fix" the budget by excluding them.
- **Collectors see a smaller budget than the finalizer** (85%, GUIDE §4
  reserve) — of each day's budget and, since 2026-10-03, of each hour's
  govinfo ceiling (680 of 800). A client constructed
  `reserve_exempt=True` is the finalizer; nothing else should be.
- **A download that is not ready is set aside, not slept on** (GUIDE §4,
  amended 2026-10-03). govinfo answers 503 + `Retry-After` on nearly
  half of all first requests for a court opinion while it builds the
  file; the pass serves the rest of the queue and returns no sooner than
  the server asked, three tries a cycle. Ten second chances turned down
  in a row mark the source unavailable for the cycle: earlier failures
  are left queued, uncharged, and nothing set aside is revisited
  (2026-10-06: new packages' revisits stop too). A package's FIRST try
  never counts toward that streak and is never skipped by it. Do not restore
  the in-place wait: it is what let one publisher's outage hold every
  govinfo collection and cost the 2026-10-02 digest 66 packages.
- **The retry ceiling is per ITEM as well as per run** (GUIDE §6 r14,
  `MAX_ITEM_SUMMARY_ATTEMPTS`). The per-run ceiling alone resets every
  cycle and the collector runs analyze every 15 minutes per pending date,
  so an unsummarizable item was retried indefinitely — 1,345 single
  retries and 39.7M input tokens on 2026-07-31, 60% of the day. An item
  past the ceiling is a disclosed gap, not pending work.
- **Single-item LLM retries are the expensive path by design** — group
  retries first (`MAX_RETRY_BATCH_ITEMS`); the 2026-07-29 ledger showed
  25 single retries costing 645K input tokens (42% of the day).
- **`stage_email` swallows mailbox outages** — the disclosed-gap
  contract ("reported, not hidden"), pinned by tests.
- **USCOURTS syncs only a 7-day date_issued window** (USCOURTS-FETCH-01)
  — old-case lastModified churn is listed, skipped, and disclosed.
- **Publication days are on the publication clock, observation stamps
  are UTC** (GUIDE §3, amended 2026-07-30 and 2026-08-26). The clock is
  `config.PUBLICATION_TZ` (`FAPD_PUBLICATION_TZ`, Eastern in
  production) and `sync.publication_date()` is the single source of the
  day boundary — used by agency/email ingest, the `/today` renderer, the
  EOD target, and (since 2026-08-02) `scripts/digest.py::default_date()`,
  a call site the amendment missed: its UTC "today" made the in-progress
  day look complete for four hours every evening and published an Aug 1
  digest at 22:39 ET on Aug 1. Never date a document with
  `now[:10]`/UTC again, and never convert a stored observation stamp to
  the publication clock *for storage or for dating*: what is on the
  publication clock is the day a document belongs to. The one licensed
  conversion (2026-08-26) is **presentation bucketing** — a reader-facing
  graph or health window places stored UTC stamps into publication-clock
  days and hours, in Python via `sync.publication_day_hour()`, and says
  which clock it shows; a table or graph never mixes the two. Rendered
  prose never hard-codes "Eastern"/"ET"/"Washington" — the labels come
  from config (`PUBLICATION_TZ_LABEL`/`_ABBREV`/`_PLACE`), pinned by an
  audit test. When auditing this rule, enumerate ALL call sites —
  `report._claimed_day()` was the last known-wrong one, fixed
  2026-08-02 (review D1).
- **`collector_state.last_result` is a status line; durable facts get
  their own column** — `run_cycle` and its error path replace the JSON
  blob wholesale. When the EOD finalized marker lived there, a bare
  `{"ran": False}` erased it and the full pipeline re-ran every ~20
  minutes on 2026-08-01 (35 duplicate evidence commits); since
  2026-08-02 (review D5) the marker is the `finalized_date` column, the
  failing-finalizer hard stop is the `finalize_target`/`finalize_attempts`
  ladder, and nothing load-bearing reads `last_result`. Never route a
  new durable fact through it.
- **`evidence-commit.sh` fetches and rebases before it pushes, on
  purpose** — the backend's `.git` is a snapshot of the deployed commit baked by
  `Dockerfile.backend`, so its `origin/main` ref freezes at deploy time
  and never moves. Every operator commit made *after* a deploy turns the
  nightly push into a non-fast-forward: F-019 recorded this on
  2026-08-05, was hand-fixed and left open, and it duly ate the
  2026-08-06 evidence commit. `--autostash` is equally load-bearing —
  `RenderWorker._refresh_health` rewrites `site/sources*.html` (and,
  since fc7ab66, `site/style.css`) on a clock, so the tree is reliably
  dirty. Do not "simplify" either away.
- **A failed evidence push is durable, loud, and retried on a bounded
  ladder** (`evidence_pushed_at` / `evidence_push_error` /
  `evidence_push_attempts`). **The digest being live is NOT evidence
  that it was published to the repository** — two gates, failing
  separately. `_record_finalized` is deliberately unconditional on push
  success: the day IS finalized, and re-finalizing would re-render and
  re-spend tokens for a day already paid for.
- **`/app/digests` and `/app/provenance` are volumes; `/app/.git` is
  not** — the asymmetry is the design. Once the files are durable a lost
  `.git` is survivable: the next evidence commit re-stages the
  survivors. Disclosed cost (OB-19): a volume seeds from the image only
  when empty, so a *retired* digest must be deleted from the volume
  explicitly — the F-009 class.
- **The single script and the one bounded endpoint are access
  architecture and security architecture at the same time** (GUIDE §2a
  rules 3-5, 2026-09-05; exception ruled 2026-09-13). The site ships one
  script (`/today`'s local-time display), accepts no input, exposes no
  endpoint of its own except the read-only, no-inference MCP service at
  `/mcp` (GUIDE §2a rule 4; `docs/mcp-server.md`), and loads nothing
  from a third party. Do not widen `/mcp` (writes, search, model calls,
  outbound requests, accounts) without a new §2a ruling, and never
  publish a host port for `fapd-mcp` (Docker-published ports bypass
  ufw). Read as access: everything
  works with scripting off, through any assistive technology, with no
  widget to misbehave — and a control that needs JavaScript is a
  control that fails for somebody. Read as security: nothing to inject,
  nothing to exploit, nothing given to leak, no third party whose bad
  day becomes ours. The two justifications are independent and neither
  may be spent to buy the other, so a proposal to add a script, an
  endpoint, an input, or an external asset is both kinds of change at
  once and goes to the operator as both. Interactive presentation works
  down the doctrine's ladder instead: semantic HTML, then a native
  element, then CSS-only. Do not "modernize" this.
- **Outside text is text** (2026-11-12). Every string the renderer did
  not write — a publisher's title, a feed's link, a model's summary,
  synopsis, tag or Day in Review — goes into the digest through
  `report._inline` (one line, brackets escaped), `report._prose_block`
  (Day in Review: plain paragraphs; a bulleted line becomes its own
  paragraph, other block starts are escaped) or `report._safe_url`
  (http(s) only, percent-encoded), and digest pages convert with
  `publish._DIGEST_MD`, which shows raw HTML and autolinks as text. A
  digest's structure is line starts and links (`- **` is an item that
  must carry an inclusion rule, `## ` a section and a Contents entry), so
  text that can make either can forge the record; the 2026-11-11 Day in
  Review's model-written `- **Court:**` bullets failed validation on all
  four finalizer attempts. The fix is in the render, never the gate, and
  the stored text is never changed. A new insertion point uses these
  helpers; `_validate_lexicon` undoes the bracket escapes so official
  titles keep their exemption. Do not "simplify" an insertion back to a
  bare f-string.
- **`scripts/digest.py` imports the analysis layer lazily** — report-only
  runs must work even if analysis modules break.
- **`LLMClient._ensure_backend_column`** does an in-place ALTER — the
  deliberate micro-migration pattern for additive ledger changes.
- **An undated index entry is DROPPED, never observation-dated** — the
  inverse of the feed rule, deliberately. GUIDE §3 lets a feed item with
  no parseable date fall back to the observed date because a feed carries
  what was just published; a listing page carries months of entries, so
  the same fallback would file dozens of old releases as today's news and
  `AGENCYPR-EX-01` could not catch them (their claimed day would equal the
  digest day). `HtmlIndexAdapter` logs the drop count on every poll; a
  source that mostly drops is a source that should not be active.
- **`HtmlIndexAdapter.wants_article()` is False on budget grounds, not
  access grounds** — a listing carries everything section 6 renders
  (title, URL, agency-stated date), so an article fetch would multiply the
  agency class's request count by the item count for text nothing reads.
  Four sources cost four requests per poll.
- **Index adapters bound their own lookback** (`config.INDEX_LOOKBACK_DAYS`).
  `SourceAdapter.items()` is the enumeration seam; a feed is bounded by its
  publisher but an index is not — the Senate vote menu lists every vote of
  the Congress. An unbounded `items()` is a request-budget bomb on first
  activation, not a completeness win: the §3 dating rule excludes the tail
  as backfill anyway.
- **Bill actions are dated by the publisher, agency releases are not**
  (`SourceAdapter.DATED_BY_PUBLISHER`, GUIDE §3). Congress.gov publishes
  a day's bill actions the *following* morning — measured 2026-07-31: 97
  actions dated 07-30 on the page, zero dated 07-31 — so `BILLACTIONS`
  rows are filed under their `actionDate` like every govinfo collection,
  which is why a re-render of an earlier day gains items. Dating them by
  observation, the way the §3 agency dating rule dates newsroom
  releases, makes section 8 permanently empty. Do not "unify" the two.
  *(2026-08-06: BILLS-the-collection now files by observation day — the
  §3 amendment; BILLACTIONS section 8, fed by the Congress.gov API's
  own actionDate record, is unchanged.)*
- **Digest filing for govinfo collections is by observation day**
  (`packages.digest_day`, GUIDE §3 amended 2026-08-06): CREC, BILLS,
  USCOURTS, PLAW file under the Eastern day our collector first
  observed them; FR and AGENCYPR file by their own date
  (`config.FILING_POLICY`). `date_issued` remains the document's own
  date for display and the USCOURTS fetch window — do not "simplify"
  filing queries back onto it, and never update `digest_day` after
  first sight (write-once; a revision re-fetch must not re-file).
- **The registry keeps `unavailable` entries forever** — a refusal is
  accountability data; a success elsewhere never erases it.
- **Empty-state digest sections render on purpose** (e.g. PLAW's "No
  laws were published") — disclosure, not a bug.
- **A day finalizes without any inference provider** (GUIDE §6 r15,
  2026-08-24). `LLM_BACKEND=none` is a configuration, not an error; a
  provider that is disabled, unauthenticated, or out of quota trips the
  client's per-run breaker and every model layer records `skipped`/
  `failed` in `day_inference`; the render proceeds on stored rows and
  the gates decide. The digest's **Inference** row says only that no
  inference was available and that content is source-derived or
  mechanically constructed — **never the cause** (operator ruling):
  causes go to the manifest, the insight report, and the logs. Do not
  "improve" the disclosure with error text, and do not make an
  `LLMError` fatal to the finalizer again — that is what left ten days
  unpushed in August 2026.
- **Provider failover reaches every caller, but the collector only
  within its reserve, and that asymmetry is the design** (GUIDE §6 r7,
  2026-09-05, amended 2026-09-27). The finalizer (`run_pipeline.py`,
  `digest.py`) passes `config.LLM_BACKEND_FALLBACK` uncapped;
  `collect.Supervisor._default_llm()` passes it with
  `fallback_budget=config.collector_fallback_budget()`. The reserve is
  the whole safety argument: a free-tier fallback carries ~20 requests a
  day, the all-day map/plain load is 30–60, and the measured finalizer
  hour is 4–11 — an uncapped collector spends the fallback by
  mid-morning and it is gone at 04:00, the August 2026 starvation r15
  records. Do not remove the cap or count it any way but from the ledger
  (failed calls included). Two invariants inside the hop: it
  **re-resolves the model tier** for the new backend, and attribution
  stays **plural** (`backends_used` → `day_inference.backend` =
  `cli, gemini`).
- **DKIM verify-and-align gates ingestion in every mailbox folder**
  (GUIDE §3, amended 2026-10-01, operator). A registered sender's message
  is stored only when its signature verifies AND the signing domain
  aligns with the sender's organizational domain (`dkim_aligned`);
  anything else is refused, recorded, and left in place, never published.
  This reversed the 2026-09-26 asymmetry (the inbox used to ingest
  DKIM-failing mail and label it; only the junk folder was gated) —
  a forgeable From header must not put unverified content in the digest.
  `dkim_aligned` is the single gate for both folders; never add an
  ingestion path that stores a message without passing it.
- **A request to slow down is never retried in place, and it binds the
  whole host** (GUIDE §4, amended 2026-12-20). A 429 from any host, and an
  agency host's 503 with `Retry-After`, raises `SlowDownError` at once;
  the client records `host_pace` in the fetch log and refuses every later
  request to that host before `not_before`, from any process. The host's
  interval doubles per signal (cap a day) and steps back one halving per
  three clean polls. Two refusals (401/403/451) in a row hold a source to
  one try a day (`source_access`) until a normal answer or the operator's
  ruling. Each change is a `source_events` row and an operator notice, and
  a slowed or refusing host records `ok=False` in `collector_state`.
  NIH's December 2026 feed is why: two 429s answered with four quick
  retries, then 403 on every poll, and a host row that read 0 errors. Do
  not make `SlowDownError` a `requests` exception, and do not restore the
  in-place ladder for 429.
- **A failing host is asked once a poll, and never reads clean** (GUIDE §4
  rule 5, amended 2026-12-27). A feed that cannot be read (5xx, no answer,
  404, unreadable robots.txt, a body that is not a feed) sets
  `source_access.failures_in_row`; while it is set, `AgencyClient` makes
  one attempt per request to that host, and a host whose every source is
  failing records `ok=False` and waits twice its interval, never the 8x of
  a refusal (`SOURCE_FAILING_MAX_BACKOFF`), so its return is seen soon. The first
  failure keeps the full retry ladder on purpose: most are a blip. A
  budget refusal is ours and is never counted. Do not restore in-place
  retries for a host that is already failing.
- **`IMAP_FILE_TO` is set on the production host and nowhere else.**
  Filing moves handled mail out of INBOX, and the poll reads INBOX only,
  so a second host filing mail (a laptop run, the dev stack) would hide
  bulletins from the worker that owns the watermark.

## 10. Things that look intentional but are bugs

Add entries here **instead of fixing silently**; each carries a
confirm-gate.

- `compose_day`/`compose_sections` staleness checks compare timestamps
  via `substr(...,1,19)` prefix — correct across current writers' formats
  (`Z` vs `+00:00` suffixes), but a new writer using a different format
  would silently break invalidation. **Confirm with the operator before
  changing any stored-timestamp format.**
- `email_sources._url_seen_elsewhere` drops an email item at ingest when
  the same URL was already stored from another channel ("first-recorded
  wins"). GUIDE §3's corroboration amendment (2026-08-03) says every
  observation stays stored and the merge is presentation only. The
  check compares the raw, un-normalized URL string (review item D24), so
  it rarely fires — production kept 970 email+web pairs over the 30
  days to 2026-09-26, all merged correctly by `report.corroborate`. The
  message capture is kept either way. **Confirm with the operator before
  removing the drop or normalizing the comparison**: normalizing alone
  would make the drop fire far more often, the opposite of the GUIDE.

## 11. Section agents

The system is segmented into five sections with explicit boundaries so
work can be split across focused agents; `docs/agents/README.md` is the
router and `docs/agents/orchestration.md` governs dispatch (verbatim
prompt template, file-ownership matrix, shared-resource rules, and the
one structural rule: **section agents stage and report; only the
orchestrator commits**).

| Section | Instructions | Launch for |
|---|---|---|
| Acquisition | `docs/agents/acquisition.md` | Sources, adapters, clients, sync, email, registry |
| Corpus & Provenance | `docs/agents/corpus.md` | Schema, extraction, parsers, captures, manifests |
| Editorial | `docs/agents/editorial.md` | Rules, model layers, prompts, token economics |
| Publication | `docs/agents/publication.md` | Digest render, validation gates, the site, /today |
| Operations | `docs/agents/operations.md` | Supervisor/workers, health, pipeline, VPS stack |

Before section work — delegated or done in the main session — load the
section file; it carries the area's philosophy, its CLAUDE.md §9 subset,
its review backlog, and its grep-able audits. Thin launcher definitions
live in `.claude/agents/fapd-*.md` (tracked).

## 12. Where to look first

| Task | Files |
|---|---|
| Politeness, pacing, budgets | `src/fapd/client.py`, `config.py` (constants are policy — GUIDE §4) |
| Add/probe a source | `docs/adding-sources.md`, `sources/registry.yaml`, `scripts/check_sources.py` |
| Selection/exclusion rules | `src/fapd/rules.py` (registry order = precedence) |
| Prompts / model layers | `analyze.py`, `compose.py`, `tags.py`, `insight.py` — GUIDE §3a governs changes |
| Daily ops feedback loop | `src/fapd/insight.py` → `provenance/runs/insight-<date>.md` (OB-2) |
| Digest layout & validation gates | `src/fapd/report.py` |
| Site & agent surfaces | `src/fapd/publish.py` (+ `fedcal.py` for the weekend/holiday banner) |
| Provenance / hashes | `src/fapd/provenance.py`, `PROVENANCE.md` |
| No-inference floor / layer outcomes | `src/fapd/finalize.py`, `inference.py` (`day_inference`), the digest's Inference row in `report.py` |
| Narration (TTS, gated off) | `src/fapd/tts.py`; called from `compose.py` only with `OPENAI_API_KEY`; players rendered by `publish.py` — GUIDE §3a narration note |
| Email ingestion | `src/fapd/email_sources.py`, `docs/email-sources.md`; mailbox sweeps and the unregistered-list review: `scripts/file_mailbox.py`; the `mailbox_messages` log (`docs/schema.md`) |
| Continuous ingestion | `src/fapd/collect.py`, `docs/continuous-ingestion.md` |
| VPS / deploy | `deploy/vps/README.md`, `docs/ops/` |
| Agent discovery documents (Content Signals, Link headers, API/AI catalogs, agent skills, auth.md, Markdown twins) | `publish._build_agent_surfaces`, `docs/ops/plan-2026-09-13-agent-discovery.md` |
| MCP service | `docs/mcp-server.md`, `packages/static-mcp/`, `deploy/vps/mcp/`; fapd-web nginx config lives in the operator's private host tree (moved out 2026-09-21); host security jail: operator's private host tree, applied directly (2026-09-14) |
| Local pre-deploy testing | `deploy/dev/README.md` (prod image + VPS data seed) |
| VPS access (read-only checks) | `deploy/vps/scripts/box.sh` through the connector named in gitignored `deploy/vps/deploy.env`; no key path, login or address in the project (2026-11-10) |
| Accessibility method (before ANY HTML change) | `docs/accessibility-doctrine.md` → GUIDE §2a; findings in `docs/accessibility.md`, public claim in `docs/site/accessibility.md` |
| Section-agent instructions | `docs/agents/` (§11) |
| Forking: the publication clock and the working calendar | `docs/forking.md` → `config.py` (`FAPD_PUBLICATION_TZ` + labels), `fedcal.py` |

## 13. Posture

- **Repo is PUBLIC (since 2026-07-30)** and the site is live; write
  accordingly (GUIDE §9) — no personal paths, no secrets, dossier facts
  about the production host live in the operator's private tree, not here.
  A repository this public documents itself: prose that overclaims what
  the code does is a defect (see the 2026-08-02 doc audit).
- **The public repo never reveals infrastructure or personal details
  (standing rule, 2026-09-29).** Nothing in any tracked file — code,
  docs, comments, tests, or the site content `src/fapd/publish.py`
  renders — may indicate that the VPS is shared with, co-located beside,
  or cohabited by any other project, or name a co-tenant service. Never
  expose infra specifics either: the hosting provider, IP addresses,
  ports, the container/proxy/network layout, security-tool
  configuration, or host paths presented as another party's; nor
  personal or device paths (`/Users/...`, a laptop home directory,
  personal email). Say what the service does for its users, never where
  or beside what it runs. Host-and-hardening dossier facts live in the
  operator's private tree. When you edit or add to any tracked file,
  sweep the result for these before you commit — a general request to
  improve a file is never license to disclose them.
- **Never propose raising request budgets, loosening validation gates,
  or evading an access refusal to fix a symptom** — these are GUIDE
  changes, made by the operator, or they don't happen.
- **Universal access is a pillar (GUIDE §2a)**: a digest that is
  accurate, cited, validated, frozen and unreachable has not been
  published to the person who could not reach it. Read
  `docs/accessibility-doctrine.md` before changing anything that renders
  HTML. Never widen a public accessibility claim past what was actually
  verified, and never report inspection as assistive-technology testing.
- **VPS authorization gate:** only deploy to or act on the VPS when the
  operator explicitly asks in the current session ("deploy", "push to
  the VPS", or by naming the script). Never inferred from a generic
  "looks good" or a previous deploy. Local edits and local commits are
  not gated — only the VPS side is.
- **Clean up every process you start on the box before you finish.** Agent SSH sessions can drop
  and leave their commands running (e.g. `docker logs` readers, which keep `dockerd` spinning at
  full CPU; this caused a provider CPU warning on 2026-09-18). Before ending a session, list yours
  with `ps -eo pid,ppid,etime,args | grep -E '[d]ocker (compose )?logs|[t]ail -f'` and `sudo kill`
  anything left over. Wrap long-running reads in `timeout 20` so they can't outlive the session.
- Plans that touch production or governing docs follow
  `docs/ops/plan-task-template.md`.

## 14. Decision log (append-only, dated)

- **2026-07-30** — Domain `fapd.info`; full-name branding rule (always
  expand "Free Agentic Publication Digester").
- **2026-07-30** — VPS runtime over GH-native (superseded before its
  evaluation ran; branch preserved as evidence). Same day: hosting
  resolved onto the production host as a segmented Docker stack; placeholder
  live over HTTPS.
- **2026-07-30** — Anthropic-API LLM backend built beside the CLI;
  tier→model mapping env-overridable.
- **2026-07-30** — Email sources activate on evidence only: 7 flipped
  with gate-3 notes; 23 stay planned with dated open-window notes.
- **2026-07-30** — main-is-sacred branching + evidence exemption;
  agent-ops standards adopted from the operator's sibling projects.
- **2026-07-31** — `api` adapter shipped against Congress.gov's `bill`
  endpoint (not the Federal Register: the operator ruled
  public-inspection documents out of scope, and govinfo already supplies
  published FR). New `BILLACTIONS` collection, digest §8, publisher
  dating, one request per poll, key redacted in `HttpClient`.
- **2026-07-30** — Continuous ingestion: single supervisor daemon,
  fully-continuous mechanical layers, batched model layers, EOD-only
  compose; `/today` derived-only, canonical digest frozen at EOD.
- **2026-08-02** — EOD three-clock fix (Eastern default_date, durable
  finalized marker, explicit --date) deployed; premature 08-01 digest
  superseded itself. Same day: /today overhaul + `fedcal.py`
  weekend/holiday banner; local dev stack (`deploy/dev/`) seeding from
  VPS `VACUUM INTO` snapshots.
- **2026-08-02** — GUIDE amendments ratifying measured behavior
  (operator-authorized, from the doc audit): §3 index-drop carve-out,
  §4 backpressure scope, §5 live-page mechanical-editorial license
  (fedcal governed), §6 r8 baseline-arrived note, r14 per-item ceiling,
  §7 chain honest scope, §3 collections status note.
- **2026-08-02** — System segmented into five sections with tracked
  agent instruction files (`docs/agents/`, launchers in
  `.claude/agents/`), per an established sibling-project pattern: explicit edit
  surfaces, orchestrator-owned shared files, agents stage but never
  commit. Drift-tested against the repo.
- **2026-08-02** — **No daily LLM token cap** (operator, superseding
  the OB-4/R1 cap-value question): build throttle-on-demand instead —
  the cap mechanism behind an env knob, unset by default; engaging it
  is an ops action, not policy. GUIDE §6 r8's "the value stays the
  operator's" includes the value "none".
- **2026-08-02** — **Lexicon official-name exemption, option (a)**
  (operator): the banned lexicon binds only the digest's own prose;
  official text is never gated, altered, or suppressed ("we aren't
  censoring, we are trying not to be biased in what we publish and
  summarize"), and generated prose may carry a banned term only inside
  an exact occurrence of an official title/name stored for that day.
  GUIDE §2 amended; gate enforcement made positional.
- **2026-08-03** — **Source-pages plan shipped and deployed** (GUIDE
  §3a source surfaces + §5 frozen-day-view amendments): per-source
  pages for every registry entry with two new model layers
  (descriptions/assessments, storage-time lexicon gate), probe-labeled
  fetch statistics at 24h/14d/all-time windows, inline-SVG charts;
  frozen day views `/day/<date>` built at EOD (pipeline stage 4b) and
  backfilled once from the journal with disclosed reconstruction;
  digest headers carry the fedcal calendar note and the day-view link.
  Operator feedback same day: sources.html titles link OUR per-source
  pages (official site demoted to a small link), health precedes
  statistics on source pages.
- **2026-08-03** — **The official record begins 2026-07-27** (operator):
  the 2026-07-23/24 development-era digests retired from the tree —
  history keeps them, manifests untouched. The day-view backfill floors
  at the record start. Ops lesson the same evening: `build_site` never
  deletes stale outputs, so a retirement must also clean the VPS site
  volume or the next evidence commit's `git add site/` resurrects the
  pages (happened, caught, cleaned; runbook item on the ops backlog).
- **2026-08-03** — **Published request statistics begin 2026-07-30**
  (operator; `publish.ALL_TIME_STATS_SINCE`): the production cutover.
  Earlier fetch-log rows are the development machine's migrated
  traffic, excluded from all-time figures and the per-source request
  charts, with the floor disclosed beside the numbers. Item counts are
  the corpus record and are not floored.
- **2026-08-05/06** — GUIDE amendments: §5 frozen-day supersession
  (operator; superseded for the CREC case one day later, retained for
  genuine corrections), §2/§3 derived-media-is-never-the-record + the
  multi-media class, §6 r7 provider redundancy (backend column is
  provenance, failover explicit, gates provider-blind).
- **2026-08-06** — **Observation-day filing** (operator): govinfo
  collections file under the Eastern day of FIRST OBSERVATION
  (`packages.digest_day`, write-once) — the three clocks doctrine
  (Action / Publication / Observation; observation is the only
  timestamp we define precisely and is the filing source of truth; a
  source outage cannot drop a document under it). FR keeps cover-date
  (posts early — measured); AGENCYPR keeps the agency dating rule.
  Forward-only cutover with digest 2026-08-06; the two pre-cutover
  Record issues stay out of the canonical digests, disclosed. Root
  cause this resolves, data-verified: every auto-frozen digest had an
  empty §1 while fully-paid-for CREC summaries sat unpublished
  (F-013).
- **2026-08-07** — **The evidence push is a gate of its own** (F-019
  recurrence + F-021). A digest that renders, validates and serves is not
  thereby published: the 2026-08-06 commit was rejected as a
  non-fast-forward and the only trace was `last_result`, so the `eod` row
  read a clean success while the repository sat a day behind the live
  site — thirteen hours, unnoticed. Fixed in four parts: fetch-and-rebase
  in `evidence-commit.sh`, durable state with a bounded retry, `digests/`
  + `provenance/` as volumes (the writable layer was one
  `docker compose build` away from destroying the day), and the check
  written into OPS-GUIDE and `/fapd-health`. Standing lesson: **a
  known-open high finding with a hand-fix and no durable alarm is a
  scheduled recurrence.** Same day: box coordinates moved into the
  project as a gitignored `deploy/vps/deploy.env` behind
  `tests/test_deploy_secrets.py`, so the VPS half of the health check
  runs from this repo instead of a sibling tree; `/today`'s model
  summaries are signed **FAPD-AI** (operator), with both labels explained
  in the page's own prose so the label stays a disclosure and not just
  branding; and CREC listings got their titles back (F-022).
- **2026-08-09** — **Lexicon-gate failures get a corrective rewrite, not
  a blind rerun** (GUIDE §6 rule 5 amended, new rule 14a; operator).
  Incident: the 2026-08-08 EOD finalizer halted after three identical
  failures — a CREC summary's "extreme cold weather" tripped
  `_validate_lexicon`, and because rule 5 makes a stored summary
  permanent, every rerun hit the same cached row and failed the same
  way every time; the ladder could never have succeeded on its own. Fix:
  an attributable per-item lexicon failure now gets up to
  `MAX_LEXICON_CORRECTION_ATTEMPTS` (2) error-informed, self-gated
  corrective regenerations before falling back to today's behavior; past
  the ceiling the row is withdrawn (never left blocking the day), same
  disclosed-gap bucket editorial.md's "never fabricate" rule already
  uses. Scoped to CREC/BILLS/FR/PLAW/USCOURTS/PRESACT map+plain layers
  only — compose-level prose (Day in Review, section synopses) has no
  item identity to correct against and is unaffected. Same change:
  PRESACT's section 9 now renders the stored summary and plain-language
  line (previously title-only despite paying full LLM cost to generate
  them — a pre-existing waste bug, fixed alongside since it's what
  brought PRESACT into the correction surface in the first place).
- **2026-08-10** — **`sync.py` gets the retry ceiling the LLM and
  finalizer layers already had** (GUIDE §4 amended; operator). Six
  consecutive daily insight reports (2026-08-04 through 2026-08-09)
  flagged a chronic 22-26% govinfo error rate — well above the 18.1%
  baseline the 2026-07-31 amendment already accepted and ruled on — and
  none of them got acted on. Root cause, found by reading `sync.py`
  directly rather than the reports: `_download_pending()` had no
  cross-cycle retry ceiling at all. A failed package re-entered the same
  `pending`/`failed` query every ~30-minute cycle forever, and the
  `date_issued DESC` sort put a permanently-stuck recent package at the
  front of the queue every time — the identical bug shape already fixed
  twice elsewhere (`MAX_ITEM_SUMMARY_ATTEMPTS`, the EOD finalizer
  ladder), never generalized to sync. Fix:
  `config.MAX_PACKAGE_FETCH_ATTEMPTS` (48, ~24h of cycles) before a package is
  marked `fetch_status='exhausted'` — a new terminal status, distinct
  from `'skipped'` (deliberate non-fetch) and `'unavailable'` (a
  different, source-registry-level concept) — and stops re-entering the
  queue; a later content revision resets the ceiling. Required this
  project's first CHECK-constraint-widening migration
  (`scripts/migrate_widen_fetch_status.py`) since `_ensure_columns` is
  additive-only. Does not touch the daily cap, hourly ceiling, per-call
  attempt count, or backoff — reduces total request volume over time,
  same direction as the standing "fewer requests, never faster retries"
  rule. `scripts/audit.py` gained a repeat-failure report so the fix's
  effect is actually measurable, which is what the tooling was missing
  the whole six days this sat unactioned.
- **2026-08-15** — *(recorded 2026-08-24)* Production LLM backend moved
  from the `claude` CLI to **Google Gemini** (`LLM_BACKEND=gemini`, free
  tier) after the vendor disabled subscription access for the CLI on
  2026-08-14 23:08 UTC. The switch was made by staged script with no
  GUIDE/CLAUDE.md trace; the free tier's ~20-request daily quota then
  starved the 04:00 UTC finalizer on eight of ten nights.
- **2026-08-24** — **The mechanical digest is the floor** (operator;
  GUIDE §6 r15): every day finalizes with or without inference; the
  published digest states only that no inference was available and
  that content is source-derived or mechanically constructed — no
  causes; no prose backfill into frozen days; the continuous analyze
  layer stops touching a finalized day. Same day: production returned
  to the CLI backend at 22:28 UTC after the block lifted
  (`scripts/staged/2026-08-24-restore-cli-backend.sh`); the Gemini key
  stays configured for a future explicit failover (parked).
- **2026-08-26** — **The publication clock is one knob, and it is the
  clock of presentation** (operator). Eastern is the project's main
  clock for every timing question because it is the federal publishers'
  schedule; a fork for a state or another country must change it in one
  place. Ruled: `config.PUBLICATION_TZ` (`FAPD_PUBLICATION_TZ`) plus its
  labels own the clock, no rendered string hard-codes it, and
  `fedcal.py` is the second, documented swap point (docs/forking.md).
  Same ruling: the source cards' activity graphs bucketed request
  stamps by UTC day and hour (and item stamps by publication day but
  UTC hour) — unlabeled, and lining up with no digest day. GUIDE §3/§5
  amended first: storage and dating unchanged (UTC stamps,
  publication-day filing); *presentation* of activity over time buckets
  on the publication clock in Python and labels the clock; DST nights
  are disclosed by the day's hour count, never normalized.
- **2026-08-30** — **The lexicon exemption is phrase-scoped, not
  whole-string-scoped** (GUIDE §2 amended, operator). Two bills renaming
  "National Historic..." sites were withdrawn 2026-08-28/29 because the
  prior rule required a byte-identical copy of an entire official title/
  summary/sentence to exempt a banned word inside it; the model quoting
  the same name in different wording earned nothing. Now the exemption
  is: the exact phrase the render uses at that hit — term plus at least
  one adjacent content word, never a bare stopword alone, capped at a
  sentence boundary — occurs verbatim somewhere in that day's published
  corpus, which now includes `extracted_texts.text` (the document body,
  not just titles). Model output — ours, on any item — stays excluded
  from the corpus; only text the digest did not write can license a
  banned word in text it did write. `find_lexicon_violation` builds the
  corpus once per call, not once per item, after a synthetic stress test
  measured the naive per-item shape at over a second per call.
- **2026-09-05** — **Universal access is a pillar** (operator; GUIDE
  §2a, new section). Access joins §2's editorial principles as a
  non-negotiable: §2 governs whether what we publish is honest, §2a
  governs whether it arrived. Twelve binding rules — WCAG 2.2 AA as a
  floor and not a target; nothing ships that needs script to be
  operable; the site accepts no input and exposes no endpoint of its
  own; **the access rule and the security rule are the same rule and
  neither justification may be spent to buy the other**; design against
  a named list of nine modalities because "accessible" without a list
  collapses into "the keyboard works"; meaning lives in the markup, one
  artifact for all three readerships, never an "accessible version";
  contrast and target size computed, never eyeballed; an access
  regression has validation-gate standing; conformance claims honest or
  absent; a reader's report of a barrier is a defect report; a new page
  class is not done without pinned tests and a findings entry. Method
  of record is the new `docs/accessibility-doctrine.md` (design ladder,
  modality table, pattern inventory, measurement procedure, three
  verification tiers, definition of done), subordinate to §2a; the
  boundary between it, the dated findings register
  (`docs/accessibility.md`) and the public claim
  (`docs/site/accessibility.md`) is fixed in both files. Enforcement:
  code-standards §2 r11 and a §7 verification step. Operator ruling the
  same day on tiers: **design and implement against known-working
  methods, and verify when able** — inspection is never reported as
  assistive-technology verification, and no public claim widens on the
  strength of this work.

- **2026-09-05** — **Explicit provider failover, scoped to the
  finalizer** (GUIDE §6 r7 amended, operator). `LLM_BACKEND_FALLBACK`
  names ONE backend to continue on after `LLM_BACKEND` trips the per-run
  breaker: one hop, never a chain, never a return, fired only on a
  refusal that will not change within the run (quota exhausted, not
  authenticated, provider refused) after the transient ladder is spent.
  Logged at WARNING naming both providers; every call ledgered under the
  backend that served it. *Incident:* on 2026-09-01 the CLI's
  subscription session limit was open from 00:08 UTC; the 04:28
  finalizer's first call (`map:batch1`) exhausted the ladder and tripped
  the breaker, so compose/sections/tags short-circuited to `skipped` and
  the digest published with no Day in Review. The limit reset at 04:40 —
  four minutes after the finalizer gave up. Two things the mechanism
  must keep doing: it **re-resolves the model tier** on the hop
  (`haiku` is `haiku` on the CLI and `gemini-2.5-flash` on Gemini, so
  carrying the primary's resolved name across calls a model that does
  not exist there), and attribution is **plural** —
  `status()["backends_used"]` and `day_inference.backend` hold every
  provider that produced prose (`cli, gemini`), because naming only one
  provider for a day served by two is the "attribution false" r7
  forbids. **The scope is deliberate and is the whole safety argument:**
  only `run_pipeline.py` and `digest.py` pass a fallback;
  `Supervisor._default_llm()` does not, so the continuous analyze layer
  keeps GUIDE §6 r15's breaker-and-pause. A free-tier fallback has ~20
  requests a day and the all-day map/plain load is 30–60 — spending it
  before 04:00 is precisely the August 2026 starvation r15 records; the
  measured finalizer hour is 4–11 calls. Do not widen this to the
  collector without a quota reserve of its own. Same change: the Gemini
  API key moved from the URL query string to the `x-goog-api-key`
  header — latent while Gemini was dormant, live the moment failover
  makes it serve production traffic.

- **2026-09-13** — **Agent discovery layer and a no-inference MCP
  service** (operator; GUIDE §1 and §2a rules 4–5 amended). A Cloudflare
  agent-readiness scan (2026-09-12) scored the site 19 / Level 1: the
  project's agent surfaces (llms.txt, agents.html) were real but
  invisible to the conventions graders and agents now poll. Ruled:
  Content Signals `search=yes, ai-input=yes, ai-train=yes`;
  `.well-known` discovery adopted (superseding agent-api-design §9);
  RFC 8288 Link headers, RFC 9727 API catalog + OpenAPI, AI Catalog,
  Agent Skills, auth.md, Markdown twins with content negotiation;
  honest refusals for OAuth, A2A, WebMCP and payment protocols; and one
  bounded exception to §2a's "no endpoint" rule: `/mcp`, a dual-era MCP
  service reading only the published files read-only, no model, no
  egress, no state, behind fapd-web on a new internal network, no host
  port, with an eight-stage validation layer and a fail2ban jail
  (`docs/ops/plan-2026-09-13-security-review.md`). Built as a reusable
  stdlib package (`packages/static-mcp/`) so other projects can run it
  with their own manifest. Web Bot Auth for the crawler scheduled as its
  own plan. VPS inspection the same day found the edge passes
  `/.well-known/` and upstream headers through unchanged, found
  agents.html's "no rate limiting" was an overclaim (the edge limits per
  address; corrected in the build), and found three existing nginx
  fail2ban jails with no packet-filter chain (repair scheduled, AD-16).
  Plan: `docs/ops/plan-2026-09-13-agent-discovery.md` and its phase files.

- **2026-09-26** — **The project mailbox may file what it has ingested**
  (operator). The read-only mailbox posture gains one opt-in write: with `IMAP_FILE_TO` set, each poll marks read and MOVEs the
  registered-sender messages it handled into `<prefix>/Ingested` or
  `<prefix>/Admin`, after the captures and watermark commit. Unregistered
  mail and failed messages are never touched; no delete, expunge or
  COPY-emulation exists (pinned by an audit test). Set only on the host
  that owns the production database — the poll reads INBOX alone, so a
  second filer would hide mail from ingestion. The backlog is swept once
  by `scripts/file_mailbox.py`, header-only and deterministic, bounded by
  the production watermark (docs/email-sources.md §3a).
- **2026-09-26** — **The collector reads the junk folder, behind DKIM
  alignment** (operator: "as long as we aren't letting spam through").
  Registered senders' bulletins were found in Gmail's Spam folder, never
  ingested. Junk-folder mail from a registered sender is ingested only
  when its DKIM signature verifies and the signing domain aligns with the
  sender's organizational domain; everything else stays put, unstored,
  counted `refused`. The inbox keeps the §3 rule (a failed signature is
  recorded, not dropped) — the asymmetry is deliberate, because spam
  filtering is exactly where forged From headers collect. Read from the
  present forward, no backfill.
  Same plan (`docs/ops/plan-2026-09-26-mailbox-reporting.md`): a
  `mailbox_messages` log makes messages that produce no item visible;
  planned email sources are now *measured* (they were always ingested,
  and their pages wrongly said "not ingested"); and the nightly insight
  report gains a Mailbox section that flags misclassification — counts
  and registry ids only, because that report is committed publicly.

- **2026-09-27** — **fapd.info keeps minimal logs, for security only**
  (operator). A site that gives the public access to government
  publications does not collect more access data than security needs.
  Usage curiosity does not justify a log: no page-level access log in
  `fapd-web`, and no readership or usage reporting built from any access
  log, the nightly insight report included. The edge log may grow only
  in fields with a named security use (tenant attribution, fault versus
  refusal, cross-log incident correlation). The public privacy page must
  list exactly what is recorded, and its purpose sentence ("security
  monitoring and abuse prevention") stays as it is. A proposal to measure
  readership is a proposal to change this ruling, and goes to the
  operator as one.
- **2026-09-27** — **Failover for every inference caller, behind a
  finalizer reserve** (operator; GUIDE §6 r7 amended). The CLI refused
  every call for 36 hours (2026-09-24 23:22 to 09-26 11:00 UTC; the
  subscription was paused pending payment). The finalizer failed over;
  the continuous analyze layer, finalizer-only by the 2026-09-05 ruling,
  paused. It now fails over too, capped at `LLM_FALLBACK_COLLECTOR_SHARE`
  (0.5) of `LLM_FALLBACK_DAILY_CALLS` (20, the Gemini free tier) per
  rolling 24 h, counted from the ledger; the finalizer is uncapped. The
  insight report gains a Provider availability block so an outage reads
  as a span, not five error lines
  (`docs/ops/plan-2026-09-27-inference-fallback.md`).
- **2026-09-28** — **A quiet day still gets a Day in Review** (operator;
  GUIDE §3a amended). The 2026-09-27 digest, a Sunday with 225
  district-court opinions and five agency releases, opened with no Day
  in Review: nothing passed a summary rule, so the compose layer had no
  summaries to work from. Readers expect the opening paragraph. A day
  that observed documents but had none pass a summary rule now gets a
  short review: one strong-model paragraph written from the counts,
  opinion counts by court, the calendar note, and the titles the digest
  lists under its own listing rules. It says it is short and why, and
  never calls the day's publications minor or insignificant (§2). It is
  gated for banned words before storage, so it can never block a day.
  It is marked `kind = 'short'` in `day_summaries`, has its own
  footnote, and is replaced by the ordinary review if summaries appear.
  A day where documents qualified but went unsummarized keeps today's
  behaviour: that is a missing layer, not a quiet day. The operator
  chose a model-written paragraph over a zero-token template because
  the titles give it something to say. Forward-only.
- **2026-09-28** — **A layer with nothing to do is not a layer that
  ran** (operator; GUIDE §6 r15 amended). `finalize._layer_outcome`
  records `idle` when a layer had nothing to work from, and `failed`
  when it had material but stored nothing publishable, such as a short
  review withheld by its gate. `ran` now means output exists. An idle
  layer is never listed as unavailable. When every layer is idle, the
  Inference row carries one fixed sentence,
  `inference.NO_MODEL_WORK`, which states a fact about the day and not
  a cause. `available` is true for an all-idle day, and false for idle
  beside skipped with nothing ran. Measured before shipping: every
  layer of every finalized day from 2026-09-14 to 09-26 had output, so
  no past day's label changes. 2026-09-27 would have read all-idle.
  This briefly sat in §10 the same day and was fixed at the operator's
  request.
- **2026-10-03** — **A frozen digest is never re-rendered; corrections
  are published separately** (operator). Two gaps surfaced the same
  morning: the 2026-09-29 digest shows zero Federal Register documents
  because that day's issue was never stored, and the 2026-10-02 digest
  froze 66 court-opinion packages short while the publisher's download
  service was returning errors. Asked whether to re-render, the operator
  ruled no: "Re-render of frozen digests breaks the integrity cycle." A
  newspaper cannot recall an issue and reprint it; it prints a
  correction. What a digest missed, and how it is being corrected, will
  be published in a corrections section of the site, in plain language.
  The section is filed as not-started Publication work
  (`docs/agents/publication.md`). **GUIDE §5's supersession clause
  (2026-08-05) still permits a re-render and is amended as that task's
  first step; until then the permission is not used.** Same ruling:
  where retry and queue load can rise without breaking a limit a source
  server instructs, raise them first — the corrections section is for
  what is still missed.
- **2026-10-03** — **A source that is not ready does not hold the queue**
  (operator; GUIDE §4 amended). "Let's ensure these source outages are
  not actually holding other collection or digestion processes ... let's
  rotate through the queue smartly if one source is not available when
  it is tried." The download pass used to sleep in place through every
  `Retry-After`; in the publisher's outage of 2026-10-02/03 each failing
  package held the serial queue for two minutes, 1,039 requests were
  retries that failed again, and 66 court-opinion packages arrived after
  their digest froze. Ten days of fetch log shaped the fix and corrected
  its first draft: the second try after a 503 succeeds 74% of the time
  on ordinary days and 4% in the outage, so retries are kept and moved,
  not dropped. A package is tried once, set aside, and revisited after
  the rest of the queue, never sooner than the server asked; three tries
  a cycle instead of five; ten refused second chances in a row leave the
  earlier failures queued and uncharged; no worker waits more than 120
  seconds on a server's say-so (review item D22); and collectors stop at
  85% of each hour's govinfo ceiling so the finalizer always has room.
  No budget, ceiling or pace was raised, and no request comes sooner
  than a server asked.
- **2026-10-05** — **A source's health rests on the ingestion of its
  publications, never on its robots.txt answer** (operator: "Response
  to robots.txt request should not define the health of the source.
  Rather, it should be based on the actual ingestion of publications
  that the source produces."). The client fetches each host's
  robots.txt about once a day, and the per-source statistics counted
  that check like any request, so a host answering it 403 or 404
  (travel.state.gov, defense.gov, federalreserve.gov) showed a
  degraded day every day it was polled, although the client itself
  reads such an answer as "no robots file" (RFC 9309).
  `health._ingestion_filter` now leaves robots.txt checks out of every
  per-source figure, label and activity chart, the same way it already
  left out probe traffic and for the same reason: the check fetches no
  publication. The checks stay in the fetch log, the audit and the
  request budget, and the per-source statistics note says they are
  left out. Same day: six agency sources activated on re-verified
  evidence (OCC news and bulletins, CFPB newsroom, NLRB, FMC, and State
  travel advisories through a new feed-only adapter whose identity is
  the advisory's guid plus its date, because State's guid survives a
  re-issue).
- **2026-10-06** — **An unavailable source's revisits stop for new
  packages too** (operator; GUIDE §4 rule 3 amended; OB-16 tuning).
  The 2026-10-03 rotation stopped asking for EARLIER failures once ten
  second chances in a row were refused, but a package new to the cycle
  still took all three tries. In that night's outage 141 new packages
  were set aside, none arrived on a later try, the collector reached its
  680-an-hour share three times, and the publisher saw about three
  times the hourly requests of the old in-place ladder. Now a new
  package keeps its guaranteed first try and loses only its revisits
  once the source is unavailable; it is charged the one cycle it failed.
  Measured first that ordinary days are untouched: on the weekday burst
  of 2026-10-05 all 251 set-aside court packages arrived on a later
  try, the busiest govinfo hour was 520, and nothing was exhausted.
  Fewer requests to a struggling server, none sooner than it asked.
- **2026-10-06** — **Statements of Administration Policy are attributed
  official statements** (operator; GUIDE §2's attributed-speech rule
  applied, not amended). A SAP is the Administration's formal written
  position on a bill before floor action, issued by OMB: political by
  nature, and the single official position of the executive branch on
  that measure, structurally like the presidential actions already
  carried. It files as an agency release (AGENCYPR) with document type
  SAP, titled verbatim and attributed, never characterized. Ingested
  from OMB's dated listing (`omb-saps`) by a listing subclass that sets
  the document type and reads the measure each title names into
  `details.bills` (congress from the SAP's own date), without fetching
  the PDF. The position a SAP states lives only in the PDF; reading it
  is a separate, later decision.
- **2026-10-06** — **Unregistered government lists are filed to
  `not-ingested`, still never ingested** (operator: "pass on ingesting
  these emails at this time. Mark these emails when they come in as
  sorted to a tag called not-ingested"). Amends the 2026-09-26 filing
  rule, under which unregistered mail was never touched and so piled up
  in INBOX (28 messages from 10 unregistered lists on 2026-10-06, beside
  217 account and vendor messages). With `IMAP_FILE_TO` set, a message
  whose sender the registry does not know but whose headers already
  class it as a government mailing list is recorded `unregistered` as
  before, then marked read and moved to `<prefix>/not-ingested` with the
  rest of the poll's filing, after the evidence commits. Body never
  fetched. Personal and other non-government mail is still never
  touched; nothing in the junk folder is moved (moving it out of spam
  would mark it not spam). The registration review
  (`file_mailbox.py --report-unregistered`) reads the new label too, and
  skips it until it exists. The same review declined, for now, the
  operator's look at USDA FAS GAIN reports and the four NIH ORWH and
  Medicare bulletins that arrived before those senders were registered.
- **2026-11-03** — **Raw downloads are a working cache, not the record**
  (operator; GUIDE §5 amended). The raw package store had grown to 56 GB
  (court-opinion ZIPs about 0.5 GB a day, plus 16.9 GB of superseded copies
  left behind when a package was re-filed under another date) and filled
  the production disk to 98%. Extraction reads a raw file once; the
  digests, the site, the MCP service and the manifests never do. Ruled: a
  raw file is deleted once its text is extracted at the current extractor
  version and `RAW_RETENTION_DAYS` (30) have passed since its fetch; its
  sha256 and size are kept on the row forever (`raw_sha256`, `raw_bytes`,
  `raw_pruned_at`); sync deletes a superseded copy when the replacement
  is written; a pruned package is never pending extraction, and
  re-fetching it is a budgeted operator action. `retention.prune_raw` runs
  once per govinfo cycle, bounded by `RAW_PRUNE_MAX_PER_CYCLE`. A
  one-time prune the same day freed 43.8 GB with a fingerprint manifest.
  Same day, derived presentation only: the 2026-08-14 page ghosts its link
  to the day view that was never built, and every "Included because"
  rule id links to its entry on a generated `rules.html`.
- **2026-11-08** — **The Senate roll-call source is unavailable, and status
  changes are shown on the card** (operator). The vote menu answered 403 to
  the identified client on every poll from 2026-10-23 11:16 UTC, 408 in a row,
  while robots.txt on the host answered 200; the last good answer was
  2026-10-23 10:18 UTC. The cause is not known. `senate-xml` moves to
  `unavailable`, which stops the polling; nothing tries another path. A new
  optional registry field, `change_note`, carries a dated status change and
  renders unfolded on the source card and page, because `notes` sit folded on
  the card. The source is to be re-probed in the future for a service update.
  It was the only active source for the digest's recorded-votes section, so
  that section lists no votes until a source returns.
- **2026-11-12** — **End-of-day events reach the operator as notices**
  (operator). The 2026-11-11 digest failed all four finalizer attempts and
  halted, and the only trace was the log until a health check read it. The
  end-of-day worker now writes one small JSON notice per event (the first
  failed attempt, the halt, a failed evidence push and its halt, and every
  published day, naming a recovery) into `FAPD_NOTICE_DIR`
  (`src/fapd/notices.py`). The project defines the notice and where it is
  written, never how it travels: delivery is the operator's, outside this
  repository, and nothing here names a service, an address or a method.
  Best-effort: a notice that cannot be written is logged and never fails the
  run. Same day: "outside text is text" (§9), after the same incident.
- **2026-11-13** — **The Senate roll-call source is active again, and
  section 7's coverage note is per chamber** (operator). The 2026-11-08
  ruling's re-probe was made once, from production, through the identified
  client: the vote menu answered 200 with the whole session (262 votes). The
  Senate had returned on 2026-11-09 and taken roll calls 257 to 262 by
  2026-11-12; those days' digests are frozen and do not list them (a
  corrections matter, never a re-render). `senate-xml` returns to `active`
  with a dated `change_note`; the refusal's record moves into its notes. The
  section 7 note no longer keys on the Senate source alone: it names
  whichever chamber has no active source (`report._votes_gap_note`), because
  with the Senate back and House votes not yet ingested, a vanished note would
  let one chamber's votes read as the day's votes. Same session, rulings for
  the work that follows on `feature/votes-readers`: House votes are found by
  asking the Clerk for the next roll number, with the Congress.gov list as a
  nightly cross-check; Senate roll calls read from the Congressional Record
  are listed in section 7 on the day the Record is observed, only for votes
  not already listed, after a GUIDE §3 amendment.
- **2026-12-20** — **A source that asks us to slow down is slowed at
  once, and a change in a source's behaviour is flagged immediately**
  (operator: "it sounds like we didn't...slow down. That is not
  acceptable and we need to be immediately flagging changes in behaivor
  from sources so we don't overreach on requests for new policy they
  implement."). NIH's news-release feed answered 429 once on 2026-12-15
  and on 2026-12-17, when the client retried in place four times in 30
  seconds as `client.get` then allowed; from 2026-12-18 03:05 UTC it
  answered 403 to every poll. `AgencyHostWorker` recorded clean cycles
  throughout, because `agencies._poll_isolated` keeps one source's
  failure from stopping its host, so the host row read 0 errors and the
  first signal was the nightly error rate two days later. `nih-news`
  moves to `unavailable` with a dated `change_note`, re-probe no sooner
  than 2027-01-04. The rest of the ruling is a GUIDE §4 amendment, drafted
  for the operator before any code: a 429 is never retried in place and
  slows the whole host; a new refusal holds its source; and a slow-down,
  a refusal or a robots.txt change reaches the operator as a notice.
- **2026-12-27** — **A source that cannot be read is seen, and asked less**
  (operator: "Ensure we have visibility and are reacting appropriately to
  servers having issues. Polite poling and requests, always."). NOAA's feed
  failed four polls that morning with 504s and 500s, five tries each, while
  the host's row read 0 errors: `poll_source` returned the error in its
  stats and nothing above it looked, because the 2026-12-20 work covered
  only slow-downs and refusals. GUIDE §4 gains rule 5. Measured first, over
  30 days and 34,581 agency polls: 9 polls failed outright on a server
  error or no answer, so a notice on the first failure is affordable, and 14 of
  24 retried polls succeeded in place, so the first failure keeps its
  retries. The operator chose the notice on the first failure over the
  second, and a two-hour ceiling on the wait over eight, before the merge.
