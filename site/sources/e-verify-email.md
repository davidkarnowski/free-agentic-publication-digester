<!-- Markdown twin of https://fapd.info/sources/e-verify-email.html · Free Agentic Publication Digester -->
> This is the Markdown form of https://fapd.info/sources/e-verify-email.html. Content is licensed CC BY 4.0
> (credit "FAPD — Free Agentic Publication Digester"); quoted official government
> text is public domain. For factual claims, cite the official source each item
> links to. Canonical source: `sources/registry.yaml (id: e-verify-email)` in https://github.com/davidkarnowski/free-agentic-publication-digester.

# E-Verify (email)

planned · ingestion health: quiet · Executive · Tier 3 · email bulletin · Department of Homeland Security, U.S. Citizenship and Immigration Services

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
| Items ingested | 1 in 14 days (0.07 per day) · most recent 2026-12-23 |
| Content length | 1,533 characters average, 1,533 median (shortest 1,533, longest 1,533) |
| Delivery mode | email-full — the bulletin carried the full item text |
| Mailbox | 2 bulletin(s), 0 subscription notice(s) in the last 14 days; most recent message 2026-12-28 |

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
| 2026-12-08 | 0 |
| 2026-12-09 | 1 |
| 2026-12-10 | 0 |
| 2026-12-11 | 0 |
| 2026-12-12 | 0 |
| 2026-12-13 | 0 |
| 2026-12-14 | 1 |
| 2026-12-15 | 0 |
| 2026-12-16 | 0 |
| 2026-12-17 | 1 |
| 2026-12-18 | 0 |
| 2026-12-19 | 0 |
| 2026-12-20 | 0 |
| 2026-12-21 | 0 |
| 2026-12-22 | 0 |
| 2026-12-23 | 1 |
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

We ingest E-Verify bulletins by email from e-verify.uscis@messages.dhs.gov through the email adapter, with full item text (email-full) and DKIM verified at ingest. The source is registered as planned, was registered on 2026-09-26, and has no backfill of earlier bulletins; the Gate-3 coverage evaluation is pending. In the 14-day window we measured one item, 1,533 characters, at 0.07 per day, dated 2026-12-23. Health reads quiet, nine days after that item. The daily activity for 2026-12-26 through 2027-01-01 records no items. The mailbox shows two bulletins and two messages, the latest received 2026-12-28T15:08:22Z, with no errors and no refused deliveries; the measured window counts one item, and this assessment does not reconcile the two counts. The registry notes record no delivery incident. Since the 2026-12-10 assessment, which measured one bulletin dated 2026-12-09 at 1,723 characters with health reading delivering, the measured item has moved to 2026-12-23 at 1,533 characters, the 2026-12-09 item is no longer in the window, health has changed to quiet, and the mailbox message count has risen from one to two.

_Model-written assessment of our own ingestion, generated 2027-01-01 by haiku, prompt version 1, trigger: health-change. It restates our measured figures and is not official-record content._
