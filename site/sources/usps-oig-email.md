<!-- Markdown twin of https://fapd.info/sources/usps-oig-email.html · Free Agentic Publication Digester -->
> This is the Markdown form of https://fapd.info/sources/usps-oig-email.html. Content is licensed CC BY 4.0
> (credit "FAPD — Free Agentic Publication Digester"); quoted official government
> text is public domain. For factual claims, cite the official source each item
> links to. Canonical source: `sources/registry.yaml (id: usps-oig-email)` in https://github.com/davidkarnowski/free-agentic-publication-digester.

# USPS Inspector General (email)

active · ingestion health: delivering · Executive · Tier 3 · email bulletin · U.S. Postal Service Office of Inspector General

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

**delivering** — 11 item(s) in the last 14 days; most recent 2026-12-02, delivered by email.

This label has held since 2026-08-03T18:46:01Z (UTC) and was last re-checked 2026-12-06T04:58:07Z (UTC).

Counts are of our own requests, retries included. A 4xx or 5xx is the server declining to return content — that may be load, maintenance, on-demand generation, or a limit the publisher sets, and we cannot tell which from outside. Nothing here is a measurement of the publisher.

## Ingestion statistics

These figures describe this project's ingestion of this source — items we recorded and requests we made — and nothing else. They are not a measurement of the publisher.

### Last 24 hours

Last 24 hours: no items ingested

### Last 14 days

| Measure | Value |
|---|---|
| Items ingested | 11 in 14 days (0.79 per day) · most recent 2026-12-02 |
| Content length | 1,048 characters average, 796 median (shortest 539, longest 2,756) |
| Delivery mode | email-full — the bulletin carried the full item text |
| Mailbox | 11 bulletin(s), 0 subscription notice(s) in the last 14 days; most recent message 2026-12-02 |

Bulletins from this source are delivered to the project mailbox, so there are no requests to report. Its health is read from delivery recency alone.

11 item(s) in the last 14 days; most recent 2026-12-02, delivered by email.

### All time

Bulletins from this source are delivered to the project mailbox, so there are no requests to report. Its health is read from delivery recency alone.

### Last 30 days, day by day

Each day runs midnight to midnight on Eastern time (Washington, D.C.), the publication day the digests use; the stored request stamps remain UTC.

| Day | Items ingested |
|---|---|
| 2026-11-07 | 0 |
| 2026-11-08 | 0 |
| 2026-11-09 | 0 |
| 2026-11-10 | 1 |
| 2026-11-11 | 0 |
| 2026-11-12 | 2 |
| 2026-11-13 | 0 |
| 2026-11-14 | 0 |
| 2026-11-15 | 0 |
| 2026-11-16 | 1 |
| 2026-11-17 | 1 |
| 2026-11-18 | 0 |
| 2026-11-19 | 2 |
| 2026-11-20 | 2 |
| 2026-11-21 | 0 |
| 2026-11-22 | 0 |
| 2026-11-23 | 3 |
| 2026-11-24 | 1 |
| 2026-11-25 | 1 |
| 2026-11-26 | 0 |
| 2026-11-27 | 1 |
| 2026-11-28 | 0 |
| 2026-11-29 | 0 |
| 2026-11-30 | 0 |
| 2026-12-01 | 0 |
| 2026-12-02 | 5 |
| 2026-12-03 | 0 |
| 2026-12-04 | 0 |
| 2026-12-05 | 0 |
| 2026-12-06 | 0 |

## Our ingestion assessment

**Model-written ingestion assessment**

USPS Inspector General bulletins are ingested by email with full text carried in each message, DKIM-verified and archived. Over the 14-day window we ingested 11 items at 0.79 per day, with the most recent dated 2026-12-02. The mailbox recorded 11 bulletins with no administrative messages, errors, or refused deliveries. Item length ranged from 539 to 2,756 characters, averaging 1,048 with a median of 796. In the daily records shown for 2026-11-30 through 2026-12-06, 5 items fall on 2026-12-02; the other 6 items in the window fall on days outside that display. The collector reports no consecutive errors, and health reads delivering. Since the previous assessment on 2026-11-05, the 14-day count fell from 18 items at 1.29 per day, the most recent item moved from 2026-11-04 to 2026-12-02, and the length range moved from 511 to 2,035 characters to 539 to 2,756, with the average rising from 858 to 1,048. The registry notes record that this subscription overlaps the planned oversight.gov aggregator, and that the aggregator rule applies if both are activated.

_Model-written assessment of our own ingestion, generated 2026-12-06 by haiku, prompt version 1, trigger: age-30d. It restates our measured figures and is not official-record content._
