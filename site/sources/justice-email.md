<!-- Markdown twin of https://fapd.info/sources/justice-email.html · Free Agentic Publication Digester -->
> This is the Markdown form of https://fapd.info/sources/justice-email.html. Content is licensed CC BY 4.0
> (credit "FAPD — Free Agentic Publication Digester"); quoted official government
> text is public domain. For factual claims, cite the official source each item
> links to. Canonical source: `sources/registry.yaml (id: justice-email)` in https://github.com/davidkarnowski/free-agentic-publication-digester.

# Justice Department News (email)

active · ingestion health: delivering · Executive · Tier 1 · email bulletin · Department of Justice

Official site: https://www.justice.gov/news · All sources: [sources.md](../sources.md)

## What this source is

The Department of Justice enforces federal law. Its departmental bulletins carry Office of Public Affairs releases — indictments, plea agreements, settlements, and policy announcements — as the department distributes them, providing a second independent channel alongside the department's news feed.

**Model-written orientation**

The Justice Department's Office of Public Affairs delivers news releases via email bulletins, covering indictments, plea agreements, settlements, and policy announcements as they are issued.

The Department of Justice is the federal executive agency responsible for enforcing the law and defending the interests of the United States according to law. The department supervises 93 U.S. Attorneys' offices nationwide responsible for criminal prosecution in federal courts, litigates civil cases on behalf of the United States, enforces antitrust laws, represents the nation in Supreme Court proceedings, administers federal prisons through the Bureau of Prisons, and oversees law enforcement agencies including the Federal Bureau of Investigation, Drug Enforcement Administration, Bureau of Alcohol, Tobacco, Firearms and Explosives, and U.S. Marshals Service.

The department's Office of Public Affairs issues press releases announcing significant law enforcement actions, policy decisions, and departmental activities. These releases describe major criminal indictments and prosecutions, civil settlements and enforcement actions, policy announcements affecting the federal justice system and law enforcement, organizational decisions, and other significant departmental news. Press releases are the primary means by which the public and media learn of major federal prosecutions, departmental positions, and Justice Department policy initiatives.

The Department distributes press releases through multiple channels: an RSS news feed from the main Justice website and email subscription bulletins. The email bulletins deliver the same announcements to subscribers on the day they are released, providing an independent notification channel. Because some days generate many releases—particularly during active prosecution periods or during policy announcements—the email subscription provides an additional coverage mechanism to capture announcements that might exceed the depth available through other feeds. The email subscription was confirmed in 2026 as a corroborating channel to the existing RSS feed.

The email subscription is confirmed and actively receiving bulletins. Release text includes links to official DOJ sources, enabling readers to access the full official statement and supporting documents.

_Model-written orientation, generated 2026-08-05 by haiku, prompt version 1. It may draw on general knowledge of public institutions and is not official-record content._

## Identity and registry record

| Field | Value |
|---|---|
| Registry id | `justice-email` |
| Agency / parent organization | Department of Justice |
| Branch | executive |
| Type | email bulletin |
| Status | active |
| Tier | 1 |
| URL (home) | https://www.justice.gov/news |
| URL (signup) | https://public.govdelivery.com/accounts/USDOJ/subscriber/new |
| Registered | 2026-07-29 |
| Registry notes | Subscribed and confirmed 2026-07-29 (sender [address withheld]). Corroborating sibling of the active justice-newsroom feed, whose 25-item depth can under-cover heavy days; the bulletin stream is expected to close part of that gap. Gate-3 coverage evaluation (2026-07-30, from the 2026-07-29 bulletins): 7 bulletins yielded 3 ingested items after cross-channel dedup — most releases had already arrived via the justice-newsroom RSS feed and dedup is first-recorded-wins, which is the intended behavior for a corroborating channel. Coverage adds depth beyond the feed's 25-item window rather than new document classes; both channels are counted in coverage accounting. |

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

**delivering** — 101 item(s) in the last 14 days; most recent 2026-12-16, delivered by email.

This label has held since 2026-08-03T18:46:01Z (UTC) and was last re-checked 2026-12-17T04:56:10Z (UTC).

Counts are of our own requests, retries included. A 4xx or 5xx is the server declining to return content — that may be load, maintenance, on-demand generation, or a limit the publisher sets, and we cannot tell which from outside. Nothing here is a measurement of the publisher.

## Ingestion statistics

These figures describe this project's ingestion of this source — items we recorded and requests we made — and nothing else. They are not a measurement of the publisher.

### Last 24 hours

Last 24 hours: 16 item(s) ingested

### Last 14 days

| Measure | Value |
|---|---|
| Items ingested | 101 in 14 days (7.21 per day) · most recent 2026-12-16 |
| Content length | 897 characters average, 762 median (shortest 34, longest 4,593) |
| Delivery mode | email-full — the bulletin carried the full item text |
| Mailbox | 235 bulletin(s), 0 subscription notice(s) in the last 14 days; most recent message 2026-12-16 |

Bulletins from this source are delivered to the project mailbox, so there are no requests to report. Its health is read from delivery recency alone.

101 item(s) in the last 14 days; most recent 2026-12-16, delivered by email.

### All time

Bulletins from this source are delivered to the project mailbox, so there are no requests to report. Its health is read from delivery recency alone.

### Last 30 days, day by day

Each day runs midnight to midnight on Eastern time (Washington, D.C.), the publication day the digests use; the stored request stamps remain UTC.

| Day | Items ingested |
|---|---|
| 2026-11-18 | 12 |
| 2026-11-19 | 12 |
| 2026-11-20 | 14 |
| 2026-11-21 | 0 |
| 2026-11-22 | 0 |
| 2026-11-23 | 13 |
| 2026-11-24 | 15 |
| 2026-11-25 | 12 |
| 2026-11-26 | 0 |
| 2026-11-27 | 1 |
| 2026-11-28 | 0 |
| 2026-11-29 | 4 |
| 2026-11-30 | 9 |
| 2026-12-01 | 18 |
| 2026-12-02 | 10 |
| 2026-12-03 | 17 |
| 2026-12-04 | 17 |
| 2026-12-05 | 0 |
| 2026-12-06 | 0 |
| 2026-12-07 | 6 |
| 2026-12-08 | 16 |
| 2026-12-09 | 3 |
| 2026-12-10 | 9 |
| 2026-12-11 | 10 |
| 2026-12-12 | 0 |
| 2026-12-13 | 0 |
| 2026-12-14 | 7 |
| 2026-12-15 | 17 |
| 2026-12-16 | 16 |
| 2026-12-17 | 0 |

## Our ingestion assessment

**Model-written ingestion assessment**

Our ingestion of Justice Department News runs through subscription bulletins delivered to the project mailbox. The bulletins carry full item text and are DKIM-verified. The registry notes describe this stream as a corroborating channel alongside the justice-newsroom feed, with cross-channel dedup that keeps the first-recorded item. Over the 14-day window the mailbox recorded 203 bulletins and 203 messages, with no errors and no refused messages. We recorded 116 items, or 8.29 per day, with the most recent on 2026-12-04. The measured statistics do not break down the gap between bulletins and items. The displayed days from 2026-11-30 to 2026-12-06 show 9, 18, 10, 17, 17, 0 and 0 items. Item text has a median of 746 characters, a minimum of 34 and a maximum of 2,603, averaging 788 characters. Compared with the previous assessment, which recorded 130 items at 9.29 per day with 248 bulletins and the most recent on 2026-11-04, the item count, daily rate and bulletin count are lower, and the most recent item is later. The median is lower (746 against 768), the minimum is higher (34 against 27), and the maximum is lower (2,603 against 3,299).

_Model-written assessment of our own ingestion, generated 2026-12-06 by haiku, prompt version 1, trigger: age-30d. It restates our measured figures and is not official-record content._
