<!-- Markdown twin of https://fapd.info/sources/dea-email.html · Free Agentic Publication Digester -->
> This is the Markdown form of https://fapd.info/sources/dea-email.html. Content is licensed CC BY 4.0
> (credit "FAPD — Free Agentic Publication Digester"); quoted official government
> text is public domain. For factual claims, cite the official source each item
> links to. Canonical source: `sources/registry.yaml (id: dea-email)` in https://github.com/davidkarnowski/free-agentic-publication-digester.

# DEA Updates (email)

active · ingestion health: delivering · Executive · Tier 2 · email bulletin · Department of Justice (DEA)

Official site: https://www.dea.gov/press-releases · All sources: [sources.md](../sources.md)

## What this source is

The Drug Enforcement Administration enforces controlled-substance law. Its bulletins carry enforcement announcements, scheduling actions, and public-safety alerts on emerging drug threats.

**Model-written orientation**

The Drug Enforcement Administration enforces federal controlled-substance law and coordinates drug-policy operations. Its subscription bulletins report enforcement actions, drug-scheduling decisions, and public-safety advisories on emerging drug threats.

The Drug Enforcement Administration (DEA) is a bureau of the Department of Justice charged with enforcing federal drug laws. The DEA investigates drug trafficking, clandestine drug laboratories, and diversion of controlled substances from the legal supply chain to the illicit market. It also administers the controlled-substances registration program, which licenses practitioners, researchers, manufacturers, and distributors to handle regulated drugs.

The DEA operates through a network of field offices and overseas posts covering the United States and major drug-trafficking regions. The agency coordinates with state and local law enforcement, the Postal Inspection Service, and international law-enforcement partners on drug cases.

The DEA distributes a subscription bulletin service to which this project subscribes. The bulletins report on enforcement operations, including major drug seizures, arrest announcements, and dismantled drug-production sites. They announce regulatory actions such as temporary or permanent scheduling of new substances under the Controlled Substances Act, changes to diversion-control requirements for practitioners and manufacturers, and regulatory guidance.

The bulletins may also alert the public to emerging drug threats identified through enforcement activity or surveillance: new synthetic drugs entering communities, novel distribution methods, or public-health concerns related to specific substances. These advisories are informational, aimed at law enforcement, medical practitioners, public-health officials, and community leaders.

The content of the bulletins reflects the DEA's investigative priorities and the pace of regulatory decisions, resulting in variable bulletin frequency. Readers will see a mix of major enforcement announcements, new scheduling actions, regulatory guidance, and emerging-threat advisories, with a geographic and substance-type variety reflecting the national and international scope of the DEA's jurisdiction.

_Model-written orientation, generated 2026-08-05 by haiku, prompt version 1. It may draw on general knowledge of public institutions and is not official-record content._

## Identity and registry record

| Field | Value |
|---|---|
| Registry id | `dea-email` |
| Agency / parent organization | Department of Justice (DEA) |
| Branch | executive |
| Type | email bulletin |
| Status | active |
| Tier | 2 |
| URL (home) | https://www.dea.gov/press-releases |
| URL (signup) | https://public.govdelivery.com/accounts/USDOJDEA/subscriber/new |
| Registered | 2026-07-29 |
| Registry notes | Subscribed and confirmed 2026-07-29 (sender [address withheld]). Sibling of dea-press, which returns HTTP 403 to our identified client — the first working input for this agency. The Diversion Control Division list is subscribed but awaiting email confirmation. Gate-3 coverage evaluation (2026-07-30, from live delivery): 1 bulletin -> 1 item on 2026-07-30 (main DEA account; the Diversion Control list remains unconfirmed separately). DKIM-verified with the key archived; the bulletin stream is the subscription's own measure of coverage, observed continuously by the collector. |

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

**delivering** — 3 item(s) in the last 14 days; most recent 2026-12-31, delivered by email.

This label has held since 2026-12-31T21:22:14Z (UTC) and was last re-checked 2027-01-01T04:46:49Z (UTC).

Counts are of our own requests, retries included. A 4xx or 5xx is the server declining to return content — that may be load, maintenance, on-demand generation, or a limit the publisher sets, and we cannot tell which from outside. Nothing here is a measurement of the publisher.

## Ingestion statistics

These figures describe this project's ingestion of this source — items we recorded and requests we made — and nothing else. They are not a measurement of the publisher.

### Last 24 hours

Last 24 hours: 1 item(s) ingested

### Last 14 days

| Measure | Value |
|---|---|
| Items ingested | 3 in 14 days (0.21 per day) · most recent 2026-12-31 |
| Content length | 1,083 characters average, 1,097 median (shortest 723, longest 1,428) |
| Delivery mode | email-full — the bulletin carried the full item text |
| Mailbox | 3 bulletin(s), 0 subscription notice(s) in the last 14 days; most recent message 2026-12-31 |

Bulletins from this source are delivered to the project mailbox, so there are no requests to report. Its health is read from delivery recency alone.

3 item(s) in the last 14 days; most recent 2026-12-31, delivered by email.

### All time

Bulletins from this source are delivered to the project mailbox, so there are no requests to report. Its health is read from delivery recency alone.

### Last 30 days, day by day

Each day runs midnight to midnight on Eastern time (Washington, D.C.), the publication day the digests use; the stored request stamps remain UTC.

| Day | Items ingested |
|---|---|
| 2026-12-03 | 0 |
| 2026-12-04 | 0 |
| 2026-12-05 | 0 |
| 2026-12-06 | 0 |
| 2026-12-07 | 0 |
| 2026-12-08 | 0 |
| 2026-12-09 | 0 |
| 2026-12-10 | 3 |
| 2026-12-11 | 0 |
| 2026-12-12 | 0 |
| 2026-12-13 | 0 |
| 2026-12-14 | 0 |
| 2026-12-15 | 2 |
| 2026-12-16 | 0 |
| 2026-12-17 | 0 |
| 2026-12-18 | 0 |
| 2026-12-19 | 0 |
| 2026-12-20 | 0 |
| 2026-12-21 | 1 |
| 2026-12-22 | 0 |
| 2026-12-23 | 1 |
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

We ingest DEA Updates from subscription bulletins sent by dea@public.govdelivery.com to the project mailbox, through the email adapter with raw capture and DKIM verification. Bulletins arrive in full-text delivery mode, so each message carries the item text. The subscription was confirmed on 2026-07-29. The registry notes record that the sibling endpoint dea-press returned HTTP 403 to our identified client, so this subscription is the first working input for the agency. The registry notes also record the Diversion Control Division list as subscribed and awaiting email confirmation. In the current 14-day window we recorded three bulletins, a rate of 0.21 per day, with the most recent dated 2026-12-31. Health reads delivering. Bulletin text averages 1,083 characters, with a median of 1,097 and a range of 723 to 1,428. The mailbox shows three messages and three bulletins, with no errors, refused deliveries, or administrative messages. Compared with the previous assessment dated 2026-12-11, which recorded six bulletins at 0.43 per day with the most recent dated 2026-12-10 and an average of 2,195 characters, the count has fallen from six to three, the rate from 0.43 to 0.21 per day, the most recent date has advanced to 2026-12-31, and the average has fallen to 1,083 characters. Health remains delivering.

_Model-written assessment of our own ingestion, generated 2027-01-01 by haiku, prompt version 1, trigger: health-change. It restates our measured figures and is not official-record content._
