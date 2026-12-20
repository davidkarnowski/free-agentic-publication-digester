# Plan 2026-12-20 — a source's request to slow down is obeyed at once, and its changes are reported

*Operator ruling, 2026-12-20. GUIDE §4 was amended first (section 10); the
code follows on `feature/source-behavior-guard`. Shape per
`plan-task-template.md`.*

## Why

NIH's news-release feed answered **429** once on 2026-12-15 and on
2026-12-17 at 02:35 UTC. The client retried in place at 2, 4, 8 and 16
seconds, as `client.get` then allowed for a 429 that named no
`Retry-After`, and the host kept its hourly pace. From 2026-12-18 03:05 UTC
NIH answered **403** to every poll. `AgencyHostWorker` recorded clean cycles
throughout, because a source's failure becomes a stats line and the worker
recorded `ok=True`; the host row read 0 errors through 62 refusals. The
first signal was the nightly agency error rate two days later. The
operator: a request to slow down must slow us at once, and a change in a
source's behaviour must be flagged immediately, so we do not overreach on a
policy the publisher has just set. `nih-news` was moved to `unavailable` the
same day (separate commit, deployed).

## Rulings (operator, 2026-12-20)

- A 429 from any host is never retried in place; nor is an agency host's
  503 with `Retry-After`. govinfo's not-ready 503 keeps its 2026-10-03
  set-aside rule.
- The host's interval doubles per signal up to 24 hours, nothing goes to
  it before any `Retry-After`, and it steps back one halving per three clean
  polls.
- Two refusals (401, 403, 451) in a row hold a source to one try a day until
  the operator rules or a normal answer returns.
- Slow-downs, refusals and holds are alert notices; a robots.txt change is
  a warning; a return to normal is ok.

## Tasks (as built)

| # | Change | Files | Tests |
|---|---|---|---|
| 1 | `HttpClient.get` raises `SlowDownError` on a 429 (and, in `AgencyClient`, a 503 with `Retry-After`) without retrying, records `host_pace` (factor, `not_before`) and refuses later requests to the host before `not_before`, from any process. | `src/fapd/client.py`, `config.py` | `tests/test_source_behaviour.py` |
| 2 | `record_clean_poll` halves the factor per three clean polls and reports the return to normal. `AgencyHostWorker` and `GovinfoWorker` call it; the worker loop widens its wait by the factor and never wakes before `not_before`, without compounding the error backoff. | `client.py`, `collect.py` | same |
| 3 | `source_access`: what each feed or index URL answered; two refusals in a row hold the source, a normal answer releases it; `poll_source` skips a held source until its daily re-check. | `client.py`, `agencies.py` | same |
| 4 | A host cycle records `ok=False` with the reason when the host asked us to slow down, or when every source on it was refused or held. One refused source among several is reported on its own and does not mark its siblings degraded on the public source pages. | `collect.py` | same |
| 5 | robots.txt answers are compared with the cached one by their directives (comments ignored); a change is an event. | `client.py` | same |
| 6 | Five notice events (`source.slowdown`, `.refused`, `.held`, `.robots_changed`, `.recovered`), once per change, best-effort like the end-of-day notices. | `notices.py` | same |
| 7 | The nightly operations report opens with "Source behaviour changes" and what still stands. | `insight.py` | same |
| 8 | The govinfo download pass stops on `SlowDownError`, charging no package; the pipeline's govinfo stage stops too. | `sync.py`, `scripts/run_pipeline.py` | `tests/test_sync.py` |
| 9 | `scripts/source_behaviour.py` for the daily review; OPS-GUIDE block and `/fapd-health` step 4e; CLAUDE.md §9; acquisition audit; `docs/schema.md`. | docs, skill | `tests/test_source_behaviour.py` |

## Alternatives considered

- **Hold on the first refusal.** Rejected: Justice answered a burst of
  403s on 2026-12-03/04 and was back the next day.
- **Keep in-place retries and honor `Retry-After` only.** Rejected: that is
  what failed; NIH named no wait.
- **Mark a source unavailable automatically.** Rejected: status is the
  operator's ruling. A hold stops the overreach without taking it.
- **Keep the record in the pipeline database.** Rejected: the client
  enforces it, and the client's database is the fetch log, which every
  process that reaches a publisher already shares.

## Risk

A spurious 429 from a content-delivery network slows one host for a few
hours: the safe direction, and the notice makes it visible. A 429 from
govinfo would stop the pass and could thin a digest; none has ever been
received, the hourly ceiling sits at half the publisher's limit, and the
notice reaches the operator at once.

## Verification

`scripts/preflight.sh`; `tests/test_source_behaviour.py` drives the real
client against faked sessions (no network). After deploy:
`scripts/source_behaviour.py` in the backend prints zeros, and the next
nightly report opens with the new section.

## Rollback

Revert the branch. The three tables are additive, and the previous code
ignores them.
