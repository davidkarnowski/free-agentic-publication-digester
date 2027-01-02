<!-- Markdown twin of https://fapd.info/sources/usps-oig-email.html · Free Agentic Publication Digester -->
> This is the Markdown form of https://fapd.info/sources/usps-oig-email.html. Content is licensed CC BY 4.0
> (credit "FAPD — Free Agentic Publication Digester"); quoted official government
> text is public domain. For factual claims, cite the official source each item
> links to. Canonical source: `sources/registry.yaml (id: usps-oig-email)` in https://github.com/davidkarnowski/free-agentic-publication-digester.

# USPS Inspector General (email)

active · ingestion health: quiet · Executive · Tier 3 · email bulletin · U.S. Postal Service Office of Inspector General

Official site: https://www.uspsoig.gov/ · All sources: [sources.md](../sources.md)

## What this source is

The Postal Service Office of Inspector General audits and investigates postal operations. Its bulletins carry audit reports, investigative findings, and white papers on postal finances, delivery performance, and program integrity.

**Model-written orientation**

The United States Postal Service Office of Inspector General publishes audit reports, investigative findings, and policy research through email bulletins. This digest includes items from the OIG's subscription release list.

The United States Postal Service Office of Inspector General is an independent office within the Postal Service created by statute to conduct audits and investigations of postal operations. The OIG operates independently from Postal Service management to provide oversight of the agency's finances, programs, and operations.

The OIG publishes audit reports examining postal programs and functions. These audits review how the Postal Service manages its delivery network, processes mail, manages personnel and labor relations, procures goods and services, manages information systems, and operates its financial controls. Audits may focus on operations at the national level, regional operations, or specific facilities and programs. Each report presents findings about program performance and compliance, identifies issues, and recommends corrective actions.

The OIG also publishes investigative reports on fraud and misconduct. These investigations examine allegations including employee misconduct, contractor fraud, mail theft, and other violations of law or policy within postal operations. Published investigation reports describe scope and findings.

The OIG publishes white papers and research reports analyzing postal finances, delivery performance, and program integrity issues. These materials provide evidence-based analysis of operational data and policy questions.

The email bulletins in this digest represent the OIG's official release list—a curated stream of completed audits, investigative findings, and research publications. The Postal Service is unique among federal agencies as the only independent agency with a statutory obligation to provide mail delivery service to every address in the United States. The OIG's audits and investigations provide insight into the operational and financial challenges of maintaining universal mail service. Readers interested in federal government audits, postal operations, or oversight of federal agencies will find substantive material here.

_Model-written orientation, generated 2026-08-06 by haiku, prompt version 1. It may draw on general knowledge of public institutions and is not official-record content._

## Identity and registry record

| Field | Value |
|---|---|
| Registry id | `usps-oig-email` |
| Agency / parent organization | U.S. Postal Service Office of Inspector General |
| Branch | executive |
| Type | email bulletin |
| Status | active |
| Tier | 3 |
| URL (home) | https://www.uspsoig.gov/ |
| URL (signup) | https://public.govdelivery.com/accounts/USPSOIG/subscriber/new |
| Registered | 2026-07-29 |
| Registry notes | Subscribed and confirmed 2026-07-29 (sender [address withheld]); a real audit-release bulletin arrived the same day. Overlaps the planned oversight.gov aggregator, which collects IG reports government-wide; the aggregator rule applies if both are activated. Gate-3 coverage evaluation (2026-07-30, from the 2026-07-29 bulletins): 1 bulletin carried 1 audit release, full text, DKIM-verified, with its canonical uspsoig.gov URL. The subscription is the OIG's own release list; its published output (audits, white papers) is low-volume and the bulletin stream matches the classes the site publishes. |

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

**quiet** — Most recent item 2026-12-23, 10 days ago (quiet past 7 days).

This label has held since 2026-12-31T05:13:15Z (UTC) and was last re-checked 2027-01-02T04:54:39Z (UTC).

Counts are of our own requests, retries included. A 4xx or 5xx is the server declining to return content — that may be load, maintenance, on-demand generation, or a limit the publisher sets, and we cannot tell which from outside. Nothing here is a measurement of the publisher.

## Ingestion statistics

These figures describe this project's ingestion of this source — items we recorded and requests we made — and nothing else. They are not a measurement of the publisher.

### Last 24 hours

Last 24 hours: no items ingested

### Last 14 days

| Measure | Value |
|---|---|
| Items ingested | 3 in 14 days (0.21 per day) · most recent 2026-12-23 |
| Content length | 1,079 characters average, 1,066 median (shortest 947, longest 1,225) |
| Delivery mode | email-full — the bulletin carried the full item text |
| Mailbox | 3 bulletin(s), 0 subscription notice(s) in the last 14 days; most recent message 2026-12-23 |

Bulletins from this source are delivered to the project mailbox, so there are no requests to report. Its health is read from delivery recency alone.

Most recent item 2026-12-23, 10 days ago (quiet past 7 days).

### All time

Bulletins from this source are delivered to the project mailbox, so there are no requests to report. Its health is read from delivery recency alone.

### Last 30 days, day by day

Each day runs midnight to midnight on Eastern time (Washington, D.C.), the publication day the digests use; the stored request stamps remain UTC.

| Day | Items ingested |
|---|---|
| 2026-12-04 | 0 |
| 2026-12-05 | 0 |
| 2026-12-06 | 0 |
| 2026-12-07 | 0 |
| 2026-12-08 | 2 |
| 2026-12-09 | 1 |
| 2026-12-10 | 4 |
| 2026-12-11 | 1 |
| 2026-12-12 | 0 |
| 2026-12-13 | 0 |
| 2026-12-14 | 2 |
| 2026-12-15 | 3 |
| 2026-12-16 | 0 |
| 2026-12-17 | 0 |
| 2026-12-18 | 2 |
| 2026-12-19 | 0 |
| 2026-12-20 | 0 |
| 2026-12-21 | 0 |
| 2026-12-22 | 1 |
| 2026-12-23 | 2 |
| 2026-12-24 | 0 |
| 2026-12-25 | 0 |
| 2026-12-26 | 0 |
| 2026-12-27 | 0 |
| 2026-12-28 | 0 |
| 2026-12-29 | 0 |
| 2026-12-30 | 0 |
| 2026-12-31 | 0 |
| 2027-01-01 | 0 |
| 2027-01-02 | 0 |

## Our ingestion assessment

**Model-written ingestion assessment**

We ingest USPS Inspector General bulletins from uspsoig@public.govdelivery.com through the email adapter, with full text carried in each message, DKIM verification, and archiving. The subscription was confirmed on 2026-07-29. The registry notes record that it overlaps the planned oversight.gov aggregator, and that the aggregator rule applies if both are activated. In the current 14-day window we recorded three bulletins, a rate of 0.21 per day, with the most recent dated 2026-12-23 and nine days since the last item. Health reads quiet. Item text averages 1,079 characters, with a median of 1,066 and a range of 947 to 1,225. The mailbox shows three messages and three bulletins, with no errors, refused deliveries, or administrative messages. Compared with the previous assessment dated 2026-12-06, which recorded 11 bulletins at 0.79 per day with the most recent dated 2026-12-02, an average of 1,048 characters, and health reading delivering, the count has fallen from 11 to 3, the rate from 0.79 to 0.21 per day, the most recent date has advanced to 2026-12-23, the average has risen to 1,079 characters, and health has moved from delivering to quiet.

_Model-written assessment of our own ingestion, generated 2027-01-01 by haiku, prompt version 1, trigger: health-change. It restates our measured figures and is not official-record content._
