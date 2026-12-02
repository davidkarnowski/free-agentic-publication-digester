<!-- Markdown twin of https://fapd.info/sources/fsis-email.html · Free Agentic Publication Digester -->
> This is the Markdown form of https://fapd.info/sources/fsis-email.html. Content is licensed CC BY 4.0
> (credit "FAPD — Free Agentic Publication Digester"); quoted official government
> text is public domain. For factual claims, cite the official source each item
> links to. Canonical source: `sources/registry.yaml (id: fsis-email)` in https://github.com/davidkarnowski/free-agentic-publication-digester.

# FSIS Recalls and Public Health Alerts (email)

active · ingestion health: quiet · Executive · Tier 2 · email bulletin · Department of Agriculture (FSIS)

Official site: https://www.fsis.usda.gov/recalls · All sources: [sources.md](../sources.md)

## What this source is

The Food Safety and Inspection Service inspects meat, poultry, and egg products. Its bulletins carry recall notices and public-health alerts naming specific products and establishments, a document class distinct from departmental press releases.

**Model-written orientation**

The Food Safety and Inspection Service distributes recall notices and public-health alerts for meat, poultry, and egg products by email subscription.

The Food Safety and Inspection Service (FSIS), located within the Department of Agriculture, holds statutory responsibility for the safety and labeling of meat, poultry, and egg products sold in the United States. The agency conducts continuous inspection at processing plants nationwide, establishes and enforces food-safety standards based on federal statute and regulations, investigates foodborne-illness outbreaks, and coordinates public-health responses with state and local authorities when safety concerns arise. FSIS maintains inspection offices in all states and operates a national network of laboratories for testing and analysis.

FSIS maintains a dedicated email subscription list for recall notices and public-health alerts—documents distinct from general departmental press releases. These bulletins identify specific products and establishments affected by food-safety issues and provide guidance for consumers, retailers, and food-service operators on appropriate response actions. Recalls may address contamination such as bacteria or foreign materials, mishandling or mislabeling, or other safety issues. Public-health alerts communicate investigation findings, testing results, and interim guidance when a potential hazard is identified. The bulletins provide product descriptions, establishment names and locations, distribution channels, and specific guidance on product identification and consumer actions such as disposal or return.

These bulletins represent urgent, product-specific safety communications issued when FSIS identifies a potential hazard or receives consumer complaints indicating a safety concern. They may affect products ranging from fresh meat and poultry to processed convenience foods and prepared meals sold across retail and food-service channels nationwide. Readers of this digest will see notifications about product recalls, epidemiological investigation findings, and public-health guidance issued by FSIS as safety matters arise, enabling consumers, retailers, and food-service operators to respond immediately to potential health risks. The bulletins provide the specific product information and establishment details necessary for targeted response.

_Model-written orientation, generated 2026-08-06 by haiku, prompt version 1. It may draw on general knowledge of public institutions and is not official-record content._

## Identity and registry record

| Field | Value |
|---|---|
| Registry id | `fsis-email` |
| Agency / parent organization | Department of Agriculture (FSIS) |
| Branch | executive |
| Type | email bulletin |
| Status | active |
| Tier | 2 |
| URL (home) | https://www.fsis.usda.gov/recalls |
| URL (signup) | https://public.govdelivery.com/accounts/USFSIS/subscriber/new |
| Registered | 2026-07-29 |
| Registry notes | Subscribed and confirmed 2026-07-29 (sender [address withheld]). Registered separately from agriculture-email because recalls are a distinct, time-critical document class rather than press material. Gate-3 coverage evaluation (2026-07-30, from the 2026-07-29 bulletins): 1 bulletin carried 1 recall/alert, full text, DKIM-verified, with its canonical fsis.usda.gov URL. The subscription is FSIS's own recall-and-alert distribution list — the channel the agency operates for exactly this document class; the public recalls page remains the visible cross-check. |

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

**quiet** — Most recent item 2026-11-23, 9 days ago (quiet past 7 days).

This label has held since 2026-12-01T05:16:54Z (UTC) and was last re-checked 2026-12-02T04:46:07Z (UTC).

Counts are of our own requests, retries included. A 4xx or 5xx is the server declining to return content — that may be load, maintenance, on-demand generation, or a limit the publisher sets, and we cannot tell which from outside. Nothing here is a measurement of the publisher.

## Ingestion statistics

These figures describe this project's ingestion of this source — items we recorded and requests we made — and nothing else. They are not a measurement of the publisher.

### Last 24 hours

Last 24 hours: no items ingested

### Last 14 days

| Measure | Value |
|---|---|
| Items ingested | 2 in 14 days (0.14 per day) · most recent 2026-11-23 |
| Content length | 3,408 characters average, 3,408 median (shortest 746, longest 6,069) |
| Delivery mode | email-full — the bulletin carried the full item text |
| Mailbox | 2 bulletin(s), 0 subscription notice(s) in the last 14 days; most recent message 2026-11-23 |

Bulletins from this source are delivered to the project mailbox, so there are no requests to report. Its health is read from delivery recency alone.

Most recent item 2026-11-23, 9 days ago (quiet past 7 days).

### All time

Bulletins from this source are delivered to the project mailbox, so there are no requests to report. Its health is read from delivery recency alone.

### Last 30 days, day by day

Each day runs midnight to midnight on Eastern time (Washington, D.C.), the publication day the digests use; the stored request stamps remain UTC.

| Day | Items ingested |
|---|---|
| 2026-11-03 | 3 |
| 2026-11-04 | 1 |
| 2026-11-05 | 0 |
| 2026-11-06 | 2 |
| 2026-11-07 | 0 |
| 2026-11-08 | 0 |
| 2026-11-09 | 0 |
| 2026-11-10 | 0 |
| 2026-11-11 | 0 |
| 2026-11-12 | 0 |
| 2026-11-13 | 2 |
| 2026-11-14 | 1 |
| 2026-11-15 | 0 |
| 2026-11-16 | 0 |
| 2026-11-17 | 0 |
| 2026-11-18 | 0 |
| 2026-11-19 | 0 |
| 2026-11-20 | 0 |
| 2026-11-21 | 0 |
| 2026-11-22 | 1 |
| 2026-11-23 | 1 |
| 2026-11-24 | 0 |
| 2026-11-25 | 0 |
| 2026-11-26 | 0 |
| 2026-11-27 | 0 |
| 2026-11-28 | 0 |
| 2026-11-29 | 0 |
| 2026-11-30 | 0 |
| 2026-12-01 | 0 |
| 2026-12-02 | 0 |

## Our ingestion assessment

**Model-written ingestion assessment**

FSIS recall and public-health alert bulletins reach us through the email adapter from usfsis@public.govdelivery.com, delivered in full-text mode with DKIM recorded at ingest. The subscription was confirmed 2026-07-29. A 2026-07-30 coverage evaluation of the 2026-07-29 bulletins found one recall or alert, delivered as full text with its canonical fsis.usda.gov URL. The 14-day window now holds two items, a rate of 0.14 per day, with the most recent dated 2026-11-23. Measured lengths range from 746 to 6,069 characters, with a median of 3,408. The mailbox shows two messages and two bulletins, with no administrative messages, errors, or refused messages; the last arrived 2026-11-23T14:51:17Z. The collector reports no consecutive errors. Health reads quiet, with the most recent item 9 days old, and the daily records from 2026-11-26 through 2026-12-02 show no items or requests. Compared with the 2026-11-23 assessment, the window count fell from 4 to 2, the mailbox bulletin count from 5 to 2, the rate from 0.29 to 0.14 per day, and the most recent date moved from 2026-11-22 to 2026-11-23. The length range is now 746 to 6,069 characters rather than 100 to 6,668, and health moved from delivering to quiet.

_Model-written assessment of our own ingestion, generated 2026-12-02 by haiku, prompt version 1, trigger: health-change. It restates our measured figures and is not official-record content._
