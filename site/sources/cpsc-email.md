<!-- Markdown twin of https://fapd.info/sources/cpsc-email.html · Free Agentic Publication Digester -->
> This is the Markdown form of https://fapd.info/sources/cpsc-email.html. Content is licensed CC BY 4.0
> (credit "FAPD — Free Agentic Publication Digester"); quoted official government
> text is public domain. For factual claims, cite the official source each item
> links to. Canonical source: `sources/registry.yaml (id: cpsc-email)` in https://github.com/davidkarnowski/free-agentic-publication-digester.

# CPSC Recalls and News (email)

planned · ingestion health: delivering · Executive · Tier 2 · email bulletin · Consumer Product Safety Commission

Official site: https://www.cpsc.gov/Newsroom · All sources: [sources.md](../sources.md)

## What this source is

The Consumer Product Safety Commission regulates consumer product safety and orders recalls. Its bulletins carry recall announcements naming specific products and hazards, safety warnings, and civil-penalty settlements.

**Model-written orientation**

The Consumer Product Safety Commission sends email notifications of product recalls, safety hazards, and enforcement actions affecting consumer products.

The Consumer Product Safety Commission is an independent federal regulatory agency established to protect the public against unsafe consumer products. The CPSC has the authority to set safety standards for thousands of consumer products—from toys and children's products to household appliances, electronics, and furniture—and to order recalls when products pose hazards. The commission also enforces compliance with safety standards and imposes civil penalties on manufacturers and distributors who violate regulations.

The CPSC email subscription notifies readers of recalls and safety actions. Each announcement identifies the specific product being recalled (brand, model, or product line), describes the hazard that prompted the recall (structural failure, choking risk, fire or burn danger, chemical exposure, electrical hazard), and provides instructions for consumers—whether to stop using the product, return it for a refund or replacement, or await a repair kit. Readers also receive notices of import refusals (products the CPSC blocked from entering U.S. commerce because they failed safety testing), safety warnings about product defects or misuse risks, and announcements of civil-penalty settlements against manufacturers for safety violations. The feed covers the full range of the CPSC's regulatory authority: children's products (toys, cribs, car seats, clothing), household products (appliances, furniture, tools), electronics (chargers, batteries, cordless devices), and leisure products (bicycles, sporting goods, recreational equipment). A single day may bring recalls of toys, furniture, and appliances as manufacturers discover defects through field reports or testing. The stream serves consumers seeking recall alerts, media outlets reporting on product safety, retail and e-commerce businesses managing inventory compliance, and manufacturers monitoring the regulatory environment. Each bulletin reflects the CPSC's core mission: identifying unsafe products and removing them from commerce or requiring remediation.

_Model-written orientation, generated 2026-08-06 by haiku, prompt version 1. It may draw on general knowledge of public institutions and is not official-record content._

## Identity and registry record

| Field | Value |
|---|---|
| Registry id | `cpsc-email` |
| Agency / parent organization | Consumer Product Safety Commission |
| Branch | executive |
| Type | email bulletin |
| Status | planned |
| Tier | 2 |
| URL (home) | https://www.cpsc.gov/Newsroom |
| URL (signup) | https://www.cpsc.gov/Newsroom/Subscribe |
| Registered | 2026-07-29 |
| Registry notes | Subscribed and confirmed 2026-07-29 (sender [address withheld]). New coverage: the commission had no registered source before this subscription. No bulletin observed as of the 2026-07-29 evening poll (~45-minute window); subscription confirmed, window open — activate on first parsed bulletin. |

## How we ingest it

| Term | Description |
|---|---|
| Channel | email bulletin |
| Method | Subscription bulletins to the project mailbox, ingested by the email adapter (src/fapd/email_sources.py; raw RFC-5322 capture, DKIM verify-and-archive). |
| Requests | none — bulletins are delivered to the project mailbox by the agency's own subscription service |
| Authenticity | every message's DKIM signature is checked on arrival and the result is disclosed on each item; in the inbox a failing signature is labeled, never silently dropped; in the junk folder, which is read too, only a message whose signature verifies and matches the sender's domain is accepted, and the rest are refused and counted |
| Capture and hash | captured raw content is hashed (SHA-256) into the day's committed provenance manifest, hash-chained day to day (PROVENANCE.md) |

## Ingestion health

**delivering** — 1 item(s) in the last 14 days; most recent 2026-12-31, delivered by email.

This label has held since 2026-12-31T16:00:34Z (UTC) and was last re-checked 2027-01-01T04:46:49Z (UTC).

Counts are of our own requests, retries included. A 4xx or 5xx is the server declining to return content — that may be load, maintenance, on-demand generation, or a limit the publisher sets, and we cannot tell which from outside. Nothing here is a measurement of the publisher.

## Ingestion statistics

These figures describe this project's ingestion of this source — items we recorded and requests we made — and nothing else. They are not a measurement of the publisher.

### Last 24 hours

Last 24 hours: 1 item(s) ingested

### Last 14 days

| Measure | Value |
|---|---|
| Items ingested | 1 in 14 days (0.07 per day) · most recent 2026-12-31 |
| Content length | 263 characters average, 263 median (shortest 263, longest 263) |
| Delivery mode | email-full — the bulletin carried the full item text |
| Mailbox | 1 bulletin(s), 0 subscription notice(s) in the last 14 days; most recent message 2026-12-31 |

Bulletins from this source are delivered to the project mailbox, so there are no requests to report. Its health is read from delivery recency alone.

1 item(s) in the last 14 days; most recent 2026-12-31, delivered by email.

### All time

Bulletins from this source are delivered to the project mailbox, so there are no requests to report. Its health is read from delivery recency alone.

### Last 30 days, day by day

Each day runs midnight to midnight on Eastern time (Washington, D.C.), the publication day the digests use; the stored request stamps remain UTC.

| Day | Items ingested |
|---|---|
| 2026-12-03 | 1 |
| 2026-12-04 | 1 |
| 2026-12-05 | 0 |
| 2026-12-06 | 0 |
| 2026-12-07 | 0 |
| 2026-12-08 | 0 |
| 2026-12-09 | 0 |
| 2026-12-10 | 1 |
| 2026-12-11 | 1 |
| 2026-12-12 | 0 |
| 2026-12-13 | 0 |
| 2026-12-14 | 0 |
| 2026-12-15 | 0 |
| 2026-12-16 | 0 |
| 2026-12-17 | 1 |
| 2026-12-18 | 1 |
| 2026-12-19 | 0 |
| 2026-12-20 | 0 |
| 2026-12-21 | 0 |
| 2026-12-22 | 0 |
| 2026-12-23 | 0 |
| 2026-12-24 | 0 |
| 2026-12-25 | 0 |
| 2026-12-26 | 0 |
| 2026-12-27 | 0 |
| 2026-12-28 | 0 |
| 2026-12-29 | 0 |
| 2026-12-30 | 0 |
| 2026-12-31 | 1 |
| 2027-01-01 | 0 |

## Our ingestion assessment

**Model-written ingestion assessment**

We ingest CPSC Recalls and News bulletins from uscpsc@info.cpsc.gov through the email adapter, with raw capture and DKIM verification. Delivery mode is email-full, so each bulletin carries the full item text. The subscription was confirmed on 2026-07-29. The registry notes record that activation was to follow the first parsed bulletin, and the registry status remains planned. In the current 14-day window we recorded one bulletin, dated 2026-12-31 and measuring 263 characters, a rate of 0.07 per day. Health reads delivering. The mailbox shows one message and one bulletin, with no errors, refused messages, or administrative messages, and the collector reports no consecutive errors. Compared with the previous assessment dated 2026-12-27, which recorded two bulletins at 0.14 per day, both 333 characters long, with the most recent dated 2026-12-18 and health reading quiet, the count has fallen from two to one, the rate from 0.14 to 0.07 per day, the most recent date has advanced to 2026-12-31, the length has changed from 333 to 263 characters, and health has moved from quiet to delivering.

_Model-written assessment of our own ingestion, generated 2027-01-01 by haiku, prompt version 1, trigger: health-change. It restates our measured figures and is not official-record content._
