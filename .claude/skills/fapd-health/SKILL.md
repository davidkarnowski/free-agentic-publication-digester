---
name: fapd-health
description: Read-only health check of the FAPD pipeline and site — digest freshness, request budgets, token spend, validation, collector liveness, evidence-push state, VPS containers. Invoke when the user says /fapd-health or asks "is everything ok", "check the pipeline", "how fresh is the digest", or after any deploy.
---

# FAPD — health check (read-only)

The runbook is `docs/ops/OPS-GUIDE.md` — read it first; it is the
source of truth. This skill never writes or restarts anything.

## Preconditions
- Repo root; `data/fapd.db` exists for local checks.
- For VPS checks: `deploy/vps/deploy.env` present (gitignored — copy
  `deploy.env.example`, `chmod 0600`) naming the connector. Every remote
  command runs through `deploy/vps/scripts/box.sh '<cmd>'`; the project
  holds no key path, login or address (2026-11-10). If the connector
  says a key is not loaded, ask the operator; never look for a key. **Never read connection facts from
  another project's tree.**

## What to do when invoked
1. Run the OPS-GUIDE **local** block: digest freshness, `scripts/audit.py`
   budget posture, ledger spend by purpose/backend. **Say plainly whether
   this machine runs the pipeline.** On a machine that does not, this
   block describes a development database and says nothing about
   production — on 2026-08-07 the operator's local DB was seven days
   stale while production ran normally.
2. If collectors exist: read `collector_state` (any
   `consecutive_errors > 0` or stale `last_ok_at` is a finding).
3. **Did the evidence reach the repository?** Run the OPS-GUIDE
   evidence-push check. `origin/main..HEAD` must be 0, and the `eod` row
   must show `evidence_push_error` NULL. **A digest that is live on the
   site but absent from `origin/main` is a finding, not a pass** — those
   are two separate gates and they fail separately (F-021). Read
   `evidence_pushed_at` too: `finalized_date` set with `evidence_pushed_at`
   NULL and no error is the second shape (2026-08-24), not a pass.
3b. **Did inference run?** OPS-GUIDE "Did inference run?": the newest
   `day_inference` rows. `available=0` on a day the provider should have
   worked is a finding even though the digest rendered — the digest says
   only that no inference was available, never why (GUIDE §6 r15).
4. If asked about the VPS or after a deploy: the OPS-GUIDE **VPS**
   block (curl 200s, container statuses, fapd-web networks ==
   `fapd_edge` + `fapd_mcp`, cert expiry).
4b. **The MCP service** (OPS-GUIDE "The MCP service"; live since
   2026-09-14, agent-discovery Phase 5). Read-only, all of it:
   `fapd-mcp` container `Up … (healthy)`; `docker port fapd-mcp` prints
   **nothing** (any output is a finding: a published port bypasses
   ufw); `fapd-mcp` networks == exactly `fapd_mcp`; a modern
   `server/discover` POST to `https://fapd.info/mcp` returns 200 with
   `serverInfo.name` `info.fapd/fapd`; `HEAD /mcp` is 405. After
   checkpoint C-6: `fail2ban-client status fapd-mcp` reports the jail
   AND `iptables -S DOCKER-USER` contains `f2b-fapd-mcp` — a jail
   without a chain bans nothing. Never unban, restart, or stop anything
   from this skill; the unban command in OPS-GUIDE is the operator's.
4c. **The mailbox** (2026-09-26). Read-only: `mailbox_state` has a
   row for INBOX and for the junk folder, each polled within ~30
   minutes; `mailbox_messages` over the last 24 hours by outcome —
   `refused` (junk mail failing DKIM alignment), `error`, and
   `unregistered` rows are the ones to name. The nightly insight
   report's Mailbox flags are the day's classification findings. Never
   print a sender address outside the operator's terminal.
4d. **Last night's security review** (2026-10-07). The nightly sweep's
   report is private and lands inside the backend's data volume, where
   nothing else reads it, so this check is its reader. Read-only:
   `sudo docker exec fapd-backend sh -c 'f=$(ls -1 /app/data/ops-security/security-*.md | tail -1); echo "$f"; sed -n "/^## Action today/,/^## Security sweep/p" "$f"'`.
   Report the file's date, every **Act** row, every **Watch** line, and
   the **Standing** rows with their nights open. A report older than the
   last finalized day, or a "did not run" line, is a finding. Never paste
   addresses or file hashes from the sweep JSON into a public surface.
4e. **Did a source change its behaviour?** (GUIDE §4, amended
   2026-12-20). Read-only: the OPS-GUIDE block of that name,
   `scripts/source_behaviour.py` in the backend — `source_events` in the
   last 48 hours, hosts slowed, sources held, and 429/401/403/451 counts
   per host (robots.txt excluded). Exit 1 means something to report. **Report any of these first, before anything else,** naming
   the host or source and what it answered: a request to slow down or a
   refusal is the publisher's policy and the operator decides what
   follows. Never propose another path, client or User-Agent.
5. **Verify/report**: state each check's actual observed value against
   its expectation; flag anomalies — never summarize unchecked items as
   fine. If a check could not run, say so and why; an unrunnable check
   is not a passing one.

## Notes
- After a deploy, run again ~5 minutes later (cadence rule).
- Budget lines near caps are a finding even when nothing failed
  (backpressure/headroom, GUIDE §4).
- A freshly recreated container has an empty `known_hosts`; any command
  that talks to GitHub needs `StrictHostKeyChecking=accept-new` or it
  fails in a way that looks like a credential fault and is not.
