<!-- Markdown twin of https://fapd.info/sources/fda-email.html · Free Agentic Publication Digester -->
> This is the Markdown form of https://fapd.info/sources/fda-email.html. Content is licensed CC BY 4.0
> (credit "FAPD — Free Agentic Publication Digester"); quoted official government
> text is public domain. For factual claims, cite the official source each item
> links to. Canonical source: `sources/registry.yaml (id: fda-email)` in https://github.com/davidkarnowski/free-agentic-publication-digester.

# FDA Email Updates (email)

active · ingestion health: delivering · Executive · Tier 2 · email bulletin · Department of Health and Human Services (FDA)

Official site: https://www.fda.gov/news-events/fda-newsroom · All sources: [sources.md](../sources.md)

## What this source is

The Food and Drug Administration regulates food, drugs, medical devices, and tobacco. Its bulletins carry approvals, safety communications, recalls, and warning letters as the agency issues them.

**Model-written orientation**

The FDA distributes drug approvals, safety communications, recalls, and enforcement actions by email subscription.

The Food and Drug Administration (FDA), part of the Department of Health and Human Services, regulates the safety and efficacy of pharmaceuticals, biological products, medical devices, food safety, dietary supplements, and tobacco products in the United States. The agency reviews applications for new drugs and devices before market entry; inspects manufacturing and distribution facilities; monitors product safety and adverse events after products reach the market; and takes enforcement action when products or manufacturers fail to meet legal standards. FDA maintains laboratories, field offices, and review divisions nationwide and employs scientists, physicians, engineers, and compliance specialists.

FDA email bulletins communicate drug and device approvals—including new molecular entities, new indications for existing drugs, and novel medical devices cleared or approved for marketing. Safety communications address identified safety concerns affecting marketed products, providing healthcare professionals and the public with updated guidance about risks, appropriate use, or monitoring. The bulletins also communicate product recalls when safety defects, contamination, or other issues are identified, specifying affected product batches and distribution channels. Warning letters to manufacturers or distributors communicate regulatory violations and enforcement expectations. Fast-track designations, breakthrough-therapy designations, and accelerated-approval pathways are also announced.

These bulletins reach healthcare professionals—including physicians, nurses, and pharmacists—as well as manufacturers, industry, and the general public with urgent or significant safety and regulatory information. They communicate FDA's regulatory decisions and findings from post-market surveillance activities. Readers of this digest will encounter notifications about new approved treatments becoming available; safety warnings about existing products requiring action by healthcare providers or consumers; product recalls; and enforcement actions against manufacturers or distributors of drugs, devices, or food products. Content reflects FDA's role in both pre-market approval and post-market safety monitoring across the products it regulates.

_Model-written orientation, generated 2026-08-06 by haiku, prompt version 1. It may draw on general knowledge of public institutions and is not official-record content._

## Identity and registry record

| Field | Value |
|---|---|
| Registry id | `fda-email` |
| Agency / parent organization | Department of Health and Human Services (FDA) |
| Branch | executive |
| Type | email bulletin |
| Status | active |
| Tier | 2 |
| URL (home) | https://www.fda.gov/news-events/fda-newsroom |
| URL (signup) | https://public.govdelivery.com/accounts/USFDA/subscriber/new |
| Registered | 2026-07-29 |
| Registry notes | Subscribed and confirmed 2026-07-29 (sender [address withheld]). Corroborating sibling of the active fda-press feed; content evaluation will establish whether the bulletins carry material the feed omits. No bulletin observed as of the 2026-07-29 evening poll (~45-minute window); subscription confirmed, window open — activate on first parsed bulletin. |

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

**delivering** — 22 item(s) in the last 14 days; most recent 2026-12-08, delivered by email.

This label has held since 2026-08-03T18:46:01Z (UTC) and was last re-checked 2026-12-09T04:42:07Z (UTC).

Counts are of our own requests, retries included. A 4xx or 5xx is the server declining to return content — that may be load, maintenance, on-demand generation, or a limit the publisher sets, and we cannot tell which from outside. Nothing here is a measurement of the publisher.

## Ingestion statistics

These figures describe this project's ingestion of this source — items we recorded and requests we made — and nothing else. They are not a measurement of the publisher.

### Last 24 hours

Last 24 hours: 1 item(s) ingested

### Last 14 days

| Measure | Value |
|---|---|
| Items ingested | 22 in 14 days (1.57 per day) · most recent 2026-12-08 |
| Content length | 1,657 characters average, 1,570 median (shortest 245, longest 3,441) |
| Delivery mode | email-full — the bulletin carried the full item text |
| Mailbox | 22 bulletin(s), 0 subscription notice(s) in the last 14 days; most recent message 2026-12-08 |

Bulletins from this source are delivered to the project mailbox, so there are no requests to report. Its health is read from delivery recency alone.

22 item(s) in the last 14 days; most recent 2026-12-08, delivered by email.

### All time

Bulletins from this source are delivered to the project mailbox, so there are no requests to report. Its health is read from delivery recency alone.

### Last 30 days, day by day

Each day runs midnight to midnight on Eastern time (Washington, D.C.), the publication day the digests use; the stored request stamps remain UTC.

| Day | Items ingested |
|---|---|
| 2026-11-10 | 2 |
| 2026-11-11 | 1 |
| 2026-11-12 | 0 |
| 2026-11-13 | 1 |
| 2026-11-14 | 0 |
| 2026-11-15 | 0 |
| 2026-11-16 | 0 |
| 2026-11-17 | 2 |
| 2026-11-18 | 10 |
| 2026-11-19 | 1 |
| 2026-11-20 | 6 |
| 2026-11-21 | 0 |
| 2026-11-22 | 0 |
| 2026-11-23 | 7 |
| 2026-11-24 | 2 |
| 2026-11-25 | 3 |
| 2026-11-26 | 0 |
| 2026-11-27 | 0 |
| 2026-11-28 | 0 |
| 2026-11-29 | 0 |
| 2026-11-30 | 1 |
| 2026-12-01 | 1 |
| 2026-12-02 | 11 |
| 2026-12-03 | 3 |
| 2026-12-04 | 1 |
| 2026-12-05 | 0 |
| 2026-12-06 | 0 |
| 2026-12-07 | 4 |
| 2026-12-08 | 1 |
| 2026-12-09 | 0 |

## Our ingestion assessment

**Model-written ingestion assessment**

Our ingestion of FDA Email Updates runs through subscription bulletins delivered to the project mailbox. Full text is carried in each message, and the messages are DKIM-verified and archived. The registry records this stream as a corroborating sibling of the fda-press feed. Over the 14-day window the mailbox recorded 30 bulletins and 30 messages, with no errors and no refused messages. We recorded 29 items, or 2.07 per day, with the most recent on 2026-12-04. The measured statistics do not break down the one-item difference between messages and items. The displayed days from 2026-11-30 to 2026-12-06 show 1, 1, 11, 3, 1, 0 and 0 items. Item text has a median of 1,757 characters, a minimum of 245 and a maximum of 2,808, averaging 1,698 characters. The collector reports no consecutive errors. Compared with the previous assessment, which recorded 22 items at 1.57 per day with 23 bulletin messages and the most recent on 2026-11-04, the item count, daily rate and most recent item date are higher or later. The median (1,757 against 1,942), minimum (245 against 510), maximum (2,808 against 3,492) and average (1,698 against 1,979) are all lower.

_Model-written assessment of our own ingestion, generated 2026-12-06 by haiku, prompt version 1, trigger: age-30d. It restates our measured figures and is not official-record content._
