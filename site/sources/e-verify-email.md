<!-- Markdown twin of https://fapd.info/sources/e-verify-email.html · Free Agentic Publication Digester -->
> This is the Markdown form of https://fapd.info/sources/e-verify-email.html. Content is licensed CC BY 4.0
> (credit "FAPD — Free Agentic Publication Digester"); quoted official government
> text is public domain. For factual claims, cite the official source each item
> links to. Canonical source: `sources/registry.yaml (id: e-verify-email)` in https://github.com/davidkarnowski/free-agentic-publication-digester.

# E-Verify (email)

planned · ingestion health: delivering · Executive · Tier 3 · email bulletin · Department of Homeland Security, U.S. Citizenship and Immigration Services

Official site: https://www.e-verify.gov/ · All sources: [sources.md](../sources.md)

## What this source is

E-Verify is the USCIS program employers use to confirm employment eligibility. Its bulletins carry program updates, including changes to work-authorization documents such as Temporary Protected Status terminations.

**Model-written orientation**

E-Verify is a U.S. Citizenship and Immigration Services program that allows employers to confirm the employment eligibility of their employees. This email source carries bulletins about program updates and changes to work authorization requirements.

E-Verify is a program operated jointly by the U.S. Citizenship and Immigration Services (USCIS) and the Social Security Administration (SSA) that provides employers with an electronic means to confirm that employees are legally authorized to work in the United States. Employers use the system to verify information from Form I-9, the employment eligibility verification form, against federal databases maintained by SSA and USCIS.

The program operates through a web-based interface that allows employers to check employee eligibility information in real time or near-real time. While use is voluntary for most private-sector employers, federal contractors and federal agencies are required to use E-Verify. The program supports employers' compliance with employment eligibility verification requirements and provides the government with a tool for immigration enforcement by allowing verification of work authorization status.

Email bulletins from E-Verify notify subscribers about program updates, changes to the types of work authorization documents accepted for verification, changes to employment eligibility or immigration statuses, technical updates to the E-Verify system, procedural guidance for employers, and announcements of agency actions. Readers may see notifications about changes to temporary protected status designations or terminations, updates to the documents accepted for employment verification, notices of E-Verify system maintenance or enhancements, guidance documents for employers on compliance procedures, and announcements about document changes or eligibility category updates. The bulletins reflect the program's role in providing employers with accurate employment eligibility information and regulatory compliance tools.

_Model-written orientation, generated 2026-09-27 by haiku, prompt version 1. It may draw on general knowledge of public institutions and is not official-record content._

## Identity and registry record

| Field | Value |
|---|---|
| Registry id | `e-verify-email` |
| Agency / parent organization | Department of Homeland Security, U.S. Citizenship and Immigration Services |
| Branch | executive |
| Type | email bulletin |
| Status | planned |
| Tier | 3 |
| URL (home) | https://www.e-verify.gov/ |
| URL (signup) | https://public.govdelivery.com/accounts/USDHSCISEVERIFY/subscriber/new |
| Registered | 2026-09-26 |
| Registry notes | Subscription confirmed through the publisher's own signup flow (sender [address withheld]). Bulletins were observed in the project mailbox before registration; registered 2026-09-26 and ingested from the first poll after deploy — earlier bulletins are not backfilled. Gate-3 coverage evaluation pending first ingested bulletins. Related entries that can publish the same news: uscis-email. A copy at the same URL merges as corroboration (GUIDE §3); the same event published at a different URL is listed separately, by rule. |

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

**delivering** — 1 item(s) in the last 14 days; most recent 2026-12-09, delivered by email.

This label has held since 2026-12-09T15:20:24Z (UTC) and was last re-checked 2026-12-10T04:57:10Z (UTC).

Counts are of our own requests, retries included. A 4xx or 5xx is the server declining to return content — that may be load, maintenance, on-demand generation, or a limit the publisher sets, and we cannot tell which from outside. Nothing here is a measurement of the publisher.

## Ingestion statistics

These figures describe this project's ingestion of this source — items we recorded and requests we made — and nothing else. They are not a measurement of the publisher.

### Last 24 hours

Last 24 hours: 1 item(s) ingested

### Last 14 days

| Measure | Value |
|---|---|
| Items ingested | 1 in 14 days (0.07 per day) · most recent 2026-12-09 |
| Content length | 1,723 characters average, 1,723 median (shortest 1,723, longest 1,723) |
| Delivery mode | email-full — the bulletin carried the full item text |
| Mailbox | 1 bulletin(s), 0 subscription notice(s) in the last 14 days; most recent message 2026-12-09 |

Bulletins from this source are delivered to the project mailbox, so there are no requests to report. Its health is read from delivery recency alone.

1 item(s) in the last 14 days; most recent 2026-12-09, delivered by email.

### All time

Bulletins from this source are delivered to the project mailbox, so there are no requests to report. Its health is read from delivery recency alone.

### Last 30 days, day by day

Each day runs midnight to midnight on Eastern time (Washington, D.C.), the publication day the digests use; the stored request stamps remain UTC.

| Day | Items ingested |
|---|---|
| 2026-11-11 | 0 |
| 2026-11-12 | 1 |
| 2026-11-13 | 0 |
| 2026-11-14 | 0 |
| 2026-11-15 | 0 |
| 2026-11-16 | 0 |
| 2026-11-17 | 0 |
| 2026-11-18 | 0 |
| 2026-11-19 | 0 |
| 2026-11-20 | 0 |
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
| 2026-12-02 | 0 |
| 2026-12-03 | 0 |
| 2026-12-04 | 0 |
| 2026-12-05 | 0 |
| 2026-12-06 | 0 |
| 2026-12-07 | 0 |
| 2026-12-08 | 0 |
| 2026-12-09 | 1 |
| 2026-12-10 | 0 |

## Our ingestion assessment

**Model-written ingestion assessment**

We ingest E-Verify bulletins by email from e-verify.uscis@messages.dhs.gov through the email adapter. Bulletins are delivered with full item text, and DKIM is verified at ingest. The subscription was confirmed through the publisher's signup flow and registered on 2026-09-26, and earlier bulletins were not backfilled. The registry status is planned, and the Gate-3 coverage evaluation is pending. In the 14-day window we measured one bulletin, dated 2026-12-09, at 1,723 characters. The mailbox shows one message and one bulletin, with no errors and no refused deliveries, last received 2026-12-09T15:14:22Z. Health reads delivering, with one day since the last item. The registry notes record no delivery incident. The previous assessment, dated 2026-11-21, measured one bulletin dated 2026-11-12 at 1,719 characters and recorded health as quiet. Since then the item date has moved to 2026-12-09, the length is now 1,723 characters, and health has changed to delivering.

_Model-written assessment of our own ingestion, generated 2026-12-10 by haiku, prompt version 1, trigger: health-change. It restates our measured figures and is not official-record content._
