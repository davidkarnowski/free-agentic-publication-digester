<!-- Markdown twin of https://fapd.info/sources/ttb-email.html · Free Agentic Publication Digester -->
> This is the Markdown form of https://fapd.info/sources/ttb-email.html. Content is licensed CC BY 4.0
> (credit "FAPD — Free Agentic Publication Digester"); quoted official government
> text is public domain. For factual claims, cite the official source each item
> links to. Canonical source: `sources/registry.yaml (id: ttb-email)` in https://github.com/davidkarnowski/free-agentic-publication-digester.

# Alcohol and Tobacco Tax and Trade Bureau (email)

planned · ingestion health: delivering · Executive · Tier 3 · email bulletin · Department of the Treasury, Alcohol and Tobacco Tax and Trade Bureau

Official site: https://www.ttb.gov/ · All sources: [sources.md](../sources.md)

## What this source is

The Alcohol and Tobacco Tax and Trade Bureau collects federal excise taxes on alcohol, tobacco, firearms, and ammunition and regulates alcohol labeling and trade. Its weekly newsletter carries regulatory and guidance updates.

**Model-written orientation**

The Alcohol and Tobacco Tax and Trade Bureau collects federal excise taxes on alcohol, tobacco, firearms, and ammunition and regulates alcohol beverage labeling and trade. This email source carries weekly bulletins about regulatory updates and guidance.

The Alcohol and Tobacco Tax and Trade Bureau (TTB) is an agency within the Department of the Treasury that administers federal excise taxes and regulations for alcohol beverages, tobacco products, firearms, and ammunition. The TTB collects excise taxes on these products and enforces federal tax and regulatory requirements governing their production, distribution, and sale.

TTB's regulatory responsibilities include reviewing and approving the formula and label of alcoholic beverages before they enter commerce; establishing and enforcing standards for alcohol and tobacco production and trade; issuing permits to producers, importers, and wholesalers; and ensuring compliance with federal tax obligations and regulatory requirements. The agency develops and publishes regulations, guidance, and technical information to clarify federal requirements for industry participants and the public.

Email bulletins from TTB communicate regulatory changes, provide guidance on compliance with federal requirements, announce approved label formats or formula approvals, publicize agency actions, offer technical or procedural updates, and provide notices of public meetings or rulemaking. Readers may see announcements of changes to alcohol labeling requirements or formula approval decisions, new or updated guidance on tax obligations or regulatory compliance, notices of public meetings or opportunities to comment on proposed rules, updates to TTB procedures, systems, or forms, and other regulatory information affecting producers, importers, wholesalers, and retailers of alcohol, tobacco, firearms, and ammunition. The bulletins reflect the agency's regulatory role in overseeing industries subject to federal excise tax and trade regulations.

_Model-written orientation, generated 2026-09-27 by haiku, prompt version 1. It may draw on general knowledge of public institutions and is not official-record content._

## Identity and registry record

| Field | Value |
|---|---|
| Registry id | `ttb-email` |
| Agency / parent organization | Department of the Treasury, Alcohol and Tobacco Tax and Trade Bureau |
| Branch | executive |
| Type | email bulletin |
| Status | planned |
| Tier | 3 |
| URL (home) | https://www.ttb.gov/ |
| URL (signup) | https://public.govdelivery.com/accounts/USTTB/subscriber/new |
| Registered | 2026-09-26 |
| Registry notes | Subscription confirmed through the publisher's own signup flow (sender [address withheld]). Bulletins were observed in the project mailbox before registration; registered 2026-09-26 and ingested from the first poll after deploy — earlier bulletins are not backfilled. Gate-3 coverage evaluation pending first ingested bulletins. Related entries that can publish the same news: treasury-email, treasury-newsroom. A copy at the same URL merges as corroboration (GUIDE §3); the same event published at a different URL is listed separately, by rule. |

## How we ingest it

| Term | Description |
|---|---|
| Channel | email bulletin |
| Method | Subscription bulletins to the project mailbox, ingested by the email adapter (src/fapd/email_sources.py; raw RFC-5322 capture, DKIM verify-and-archive). |
| Adapter | govdelivery |
| Requests | none — bulletins are delivered to the project mailbox by the agency's own subscription service |
| Authenticity | every message's DKIM signature is checked on arrival and the result is disclosed on each item; in the inbox a failing signature is labeled, never silently dropped; in the junk folder, which is read too, only a message whose signature verifies and matches the sender's domain is accepted, and the rest are refused and counted |
| Capture and hash | captured raw content is hashed (SHA-256) into the day's committed provenance manifest, hash-chained day to day (PROVENANCE.md) |

## Ingestion health

**delivering** — 3 item(s) in the last 14 days; most recent 2026-12-11, delivered by email.

This label has held since 2026-12-02T14:59:49Z (UTC) and was last re-checked 2026-12-12T04:49:54Z (UTC).

Counts are of our own requests, retries included. A 4xx or 5xx is the server declining to return content — that may be load, maintenance, on-demand generation, or a limit the publisher sets, and we cannot tell which from outside. Nothing here is a measurement of the publisher.

## Ingestion statistics

These figures describe this project's ingestion of this source — items we recorded and requests we made — and nothing else. They are not a measurement of the publisher.

### Last 24 hours

Last 24 hours: 1 item(s) ingested

### Last 14 days

| Measure | Value |
|---|---|
| Items ingested | 3 in 14 days (0.21 per day) · most recent 2026-12-11 |
| Content length | 181 characters average, 179 median (shortest 163, longest 201) |
| Delivery mode | email-full — the bulletin carried the full item text |
| Mailbox | 3 bulletin(s), 0 subscription notice(s) in the last 14 days; most recent message 2026-12-11 |

Bulletins from this source are delivered to the project mailbox, so there are no requests to report. Its health is read from delivery recency alone.

3 item(s) in the last 14 days; most recent 2026-12-11, delivered by email.

### All time

Bulletins from this source are delivered to the project mailbox, so there are no requests to report. Its health is read from delivery recency alone.

### Last 30 days, day by day

Each day runs midnight to midnight on Eastern time (Washington, D.C.), the publication day the digests use; the stored request stamps remain UTC.

| Day | Items ingested |
|---|---|
| 2026-11-13 | 1 |
| 2026-11-14 | 0 |
| 2026-11-15 | 0 |
| 2026-11-16 | 0 |
| 2026-11-17 | 0 |
| 2026-11-18 | 0 |
| 2026-11-19 | 0 |
| 2026-11-20 | 1 |
| 2026-11-21 | 0 |
| 2026-11-22 | 0 |
| 2026-11-23 | 0 |
| 2026-11-24 | 0 |
| 2026-11-25 | 0 |
| 2026-11-26 | 0 |
| 2026-11-27 | 0 |
| 2026-11-28 | 0 |
| 2026-11-29 | 0 |
| 2026-11-30 | 0 |
| 2026-12-01 | 0 |
| 2026-12-02 | 1 |
| 2026-12-03 | 0 |
| 2026-12-04 | 1 |
| 2026-12-05 | 0 |
| 2026-12-06 | 0 |
| 2026-12-07 | 0 |
| 2026-12-08 | 0 |
| 2026-12-09 | 0 |
| 2026-12-10 | 0 |
| 2026-12-11 | 1 |
| 2026-12-12 | 0 |

## Our ingestion assessment

**Model-written ingestion assessment**

We ingest Alcohol and Tobacco Tax and Trade Bureau bulletins sent by usttb@public.govdelivery.com through the email adapter, with full item text in each message and raw capture and archiving at ingest. The subscription was registered on 2026-09-26, and earlier bulletins were not backfilled. The registry status is planned, and the Gate-3 coverage evaluation is pending. The registry lists treasury-email and treasury-newsroom as related entries that can publish the same news. In the 14-day window we recorded two items, a rate of 0.14 per day, with lengths from 170 to 201 characters (median 186, average 186). The most recent item is dated 2026-12-02. The mailbox holds two bulletins and two messages, with zero errors and zero refused messages. Health reads delivering. Compared with the 2026-11-29 assessment, which recorded one item dated 2026-11-20 at 170 characters with health reading quiet, the window now holds two items, the most recent date has moved to 2026-12-02, the average length is 186 characters, and health has changed to delivering.

_Model-written assessment of our own ingestion, generated 2026-12-03 by haiku, prompt version 1, trigger: health-change. It restates our measured figures and is not official-record content._
