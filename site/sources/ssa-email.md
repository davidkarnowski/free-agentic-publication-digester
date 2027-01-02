<!-- Markdown twin of https://fapd.info/sources/ssa-email.html · Free Agentic Publication Digester -->
> This is the Markdown form of https://fapd.info/sources/ssa-email.html. Content is licensed CC BY 4.0
> (credit "FAPD — Free Agentic Publication Digester"); quoted official government
> text is public domain. For factual claims, cite the official source each item
> links to. Canonical source: `sources/registry.yaml (id: ssa-email)` in https://github.com/davidkarnowski/free-agentic-publication-digester.

# SSA Press Releases (email)

active · ingestion health: delivering · Executive · Tier 1 · email bulletin · Social Security Administration

Official site: https://www.ssa.gov/news/en/press/releases/index.html · All sources: [sources.md](../sources.md)

## What this source is

The Social Security Administration administers retirement, disability, and survivor benefits. Its bulletins carry press releases on benefit amounts, cost-of-living adjustments, policy changes, and program administration.

**Model-written orientation**

The Social Security Administration's press releases are delivered via email bulletins, covering benefit announcements, cost-of-living adjustments, policy changes, and program administration.

The Social Security Administration administers the Social Security program, which provides retirement, disability, and survivor insurance benefits to millions of Americans. Social Security is the foundation of retirement income security for older Americans and provides essential income support to workers who become disabled and to the families of deceased workers. The SSA manages the Old-Age and Survivors Insurance program, the Disability Insurance program, and Supplemental Security Income, collectively serving over 70 million beneficiaries.

The SSA communicates policy changes, benefit-related announcements, and program administration decisions through press releases distributed to the public, beneficiaries, advocates, and media. These announcements include the annual cost-of-living adjustment (COLA) to benefit amounts, announced each year to account for inflation; changes to program rules, eligibility criteria, or application procedures; major policy initiatives and legislative proposals; data releases on the beneficiary population and program finances; and administrative updates affecting how people interact with the program.

The agency distributes these press releases through subscription bulletins delivered via email. This channel reaches beneficiaries and prospective beneficiaries, advocacy organizations representing seniors and people with disabilities, media outlets covering aging and disability policy, financial advisors and financial planners, employers and human resources professionals, and others who track Social Security policy and administration. The subscription provides notification as announcements are issued, enabling stakeholders to stay current with SSA policy, benefit information, and administrative procedures.

The subscription has been confirmed with the SSA's distribution system and is currently open to receive bulletins. The email channel represents the agency's confirmed distribution mechanism for press releases and serves as the source for tracking SSA announcements in the digest.

_Model-written orientation, generated 2026-08-05 by haiku, prompt version 1. It may draw on general knowledge of public institutions and is not official-record content._

## Identity and registry record

| Field | Value |
|---|---|
| Registry id | `ssa-email` |
| Agency / parent organization | Social Security Administration |
| Branch | executive |
| Type | email bulletin |
| Status | active |
| Tier | 1 |
| URL (home) | https://www.ssa.gov/news/en/press/releases/index.html |
| URL (signup) | https://public.govdelivery.com/accounts/USSSA/subscriber/new |
| Registered | 2026-07-29 |
| Registry notes | Subscribed and confirmed 2026-07-29 (sender [address withheld]). Sibling of ssa-newsroom, which returns HTTP 403 to our identified client — the first working input for this agency. No bulletin observed as of the 2026-07-29 evening poll (~45-minute window); subscription confirmed, window open — activate on first parsed bulletin. |

## How we ingest it

| Term | Description |
|---|---|
| Channel | email bulletin |
| Method | Subscription bulletins to the project mailbox, ingested by the email adapter (src/fapd/email_sources.py; raw RFC-5322 capture, DKIM verify-and-archive). |
| Adapter | govdelivery |
| Poll cadence | the project mailbox is read about every 15 minutes |
| Requests | none — bulletins are delivered to the project mailbox by the agency's own subscription service |
| Authenticity | every message's DKIM signature is checked on arrival and the result is disclosed on each item; in the inbox a failing signature is labeled, never silently dropped; in the junk folder, which is read too, only a message whose signature verifies and matches the sender's domain is accepted, and the rest are refused and counted |
| Capture and hash | captured raw content is hashed (SHA-256) into the day's committed provenance manifest, hash-chained day to day (PROVENANCE.md) |

## Ingestion health

**delivering** — 125 item(s) in the last 14 days; most recent 2027-01-01, delivered by email.

This label has held since 2026-08-03T18:46:01Z (UTC) and was last re-checked 2027-01-02T04:54:39Z (UTC).

Counts are of our own requests, retries included. A 4xx or 5xx is the server declining to return content — that may be load, maintenance, on-demand generation, or a limit the publisher sets, and we cannot tell which from outside. Nothing here is a measurement of the publisher.

## Ingestion statistics

These figures describe this project's ingestion of this source — items we recorded and requests we made — and nothing else. They are not a measurement of the publisher.

### Last 24 hours

Last 24 hours: 24 item(s) ingested

### Last 14 days

| Measure | Value |
|---|---|
| Items ingested | 125 in 14 days (8.93 per day) · most recent 2027-01-01 |
| Content length | 4,072 characters average, 4,263 median (shortest 621, longest 4,281) |
| Delivery mode | email-full — the bulletin carried the full item text |
| Mailbox | 125 bulletin(s), 0 subscription notice(s) in the last 14 days; most recent message 2027-01-02 |

Bulletins from this source are delivered to the project mailbox, so there are no requests to report. Its health is read from delivery recency alone.

125 item(s) in the last 14 days; most recent 2027-01-01, delivered by email.

### All time

Bulletins from this source are delivered to the project mailbox, so there are no requests to report. Its health is read from delivery recency alone.

### Last 30 days, day by day

Each day runs midnight to midnight on Eastern time (Washington, D.C.), the publication day the digests use; the stored request stamps remain UTC.

| Day | Items ingested |
|---|---|
| 2026-12-04 | 9 |
| 2026-12-05 | 0 |
| 2026-12-06 | 0 |
| 2026-12-07 | 11 |
| 2026-12-08 | 16 |
| 2026-12-09 | 9 |
| 2026-12-10 | 14 |
| 2026-12-11 | 10 |
| 2026-12-12 | 0 |
| 2026-12-13 | 0 |
| 2026-12-14 | 11 |
| 2026-12-15 | 7 |
| 2026-12-16 | 11 |
| 2026-12-17 | 17 |
| 2026-12-18 | 8 |
| 2026-12-19 | 0 |
| 2026-12-20 | 0 |
| 2026-12-21 | 14 |
| 2026-12-22 | 12 |
| 2026-12-23 | 16 |
| 2026-12-24 | 10 |
| 2026-12-25 | 0 |
| 2026-12-26 | 0 |
| 2026-12-27 | 0 |
| 2026-12-28 | 14 |
| 2026-12-29 | 15 |
| 2026-12-30 | 8 |
| 2026-12-31 | 12 |
| 2027-01-01 | 24 |
| 2027-01-02 | 0 |

## Our ingestion assessment

**Model-written ingestion assessment**

Our ingestion of SSA press releases runs through subscription bulletins delivered to the project mailbox. The bulletins carry full item text and are DKIM-verified. The registry notes record that the sibling web newsroom returned HTTP 403 to our identified client, so these bulletins are our working input for this agency. Over the 14-day window the mailbox recorded 107 bulletins and 107 messages, with no errors and no refused messages. We recorded 107 items, or 7.64 per day, with the most recent on 2026-12-04. The displayed days from 2026-11-30 to 2026-12-06 show 22, 8, 1, 4, 9, 0 and 0 items. Item text has a median of 4,263 characters, a minimum of 626 and a maximum of 4,281, averaging 4,087 characters. The collector reports no consecutive errors. Compared with the previous assessment, which recorded 21 items at 1.5 per day with the most recent on 2026-11-03 and a median of 3,292 characters, the item count and daily rate are higher, the most recent item is later, and the median is higher. The maximum is lower (4,281 against 5,215).

_Model-written assessment of our own ingestion, generated 2026-12-06 by haiku, prompt version 1, trigger: age-30d. It restates our measured figures and is not official-record content._
