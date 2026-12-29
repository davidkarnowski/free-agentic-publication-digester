<!-- Markdown twin of https://fapd.info/sources/cms-email.html · Free Agentic Publication Digester -->
> This is the Markdown form of https://fapd.info/sources/cms-email.html. Content is licensed CC BY 4.0
> (credit "FAPD — Free Agentic Publication Digester"); quoted official government
> text is public domain. For factual claims, cite the official source each item
> links to. Canonical source: `sources/registry.yaml (id: cms-email)` in https://github.com/davidkarnowski/free-agentic-publication-digester.

# CMS Newsroom (email)

active · ingestion health: quiet · Executive · Tier 2 · email bulletin · Department of Health and Human Services (CMS)

Official site: https://www.cms.gov/newsroom · All sources: [sources.md](../sources.md)

## What this source is

The Centers for Medicare and Medicaid Services administer Medicare, Medicaid, and the health-insurance marketplaces. Its bulletins carry payment-rule announcements, coverage decisions, program guidance to states and providers, and enrollment data.

**Model-written orientation**

CMS distributes payment-rule announcements, coverage decisions, guidance, and enrollment data affecting Medicare, Medicaid, and health-insurance marketplaces.

The Centers for Medicare and Medicaid Services (CMS), part of the Department of Health and Human Services, administers Medicare—the federal health-insurance program for seniors aged 65 and older and certain disabled individuals; Medicaid—the joint federal-state program providing health coverage to low-income individuals and families; and the health-insurance marketplaces established under federal law. CMS operates nationwide with regional offices and maintains substantial data systems for enrollment, claims processing, and program analytics. The agency also oversees quality reporting and performance measurement for providers participating in its programs.

CMS email bulletins communicate changes to Medicare and Medicaid payment rates and rules that determine reimbursement to hospitals, physicians, and other healthcare providers for medical services. Coverage decisions establish which treatments, procedures, and technologies are paid for under Medicare and Medicaid, directly affecting what care beneficiaries can access and what providers can deliver. Payment announcements communicate annual updates to physician fee schedules, hospital payment rates, and skilled-nursing facility rates—changes affecting provider revenue and operational planning. Medicaid guidance addresses eligibility rules, enrollment procedures, and program requirements to state Medicaid agencies, enabling states to administer their programs consistently with federal law. Enrollment data releases communicate the number of beneficiaries in each program, demographic breakdowns, and trends in program participation.

These bulletins affect multiple audiences with different interests: healthcare providers care about payment rates and coverage decisions affecting their operations; state Medicaid agencies need guidance on program administration; health plans need to understand coverage policies; and beneficiaries and advocates monitor enrollment numbers and policy changes affecting access to care. Readers of this digest will encounter announcements about changes to Medicare and Medicaid payment rates, new or modified coverage policies, quarterly enrollment updates, and guidance affecting how providers, states, and beneficiaries interact with the nation's largest health-insurance programs. Content reflects CMS's role in program administration, payment policy, and healthcare financing.

_Model-written orientation, generated 2026-08-06 by haiku, prompt version 1. It may draw on general knowledge of public institutions and is not official-record content._

## Identity and registry record

| Field | Value |
|---|---|
| Registry id | `cms-email` |
| Agency / parent organization | Department of Health and Human Services (CMS) |
| Branch | executive |
| Type | email bulletin |
| Status | active |
| Tier | 2 |
| URL (home) | https://www.cms.gov/newsroom |
| URL (signup) | https://public.govdelivery.com/accounts/USCMS/subscriber/new |
| Registered | 2026-07-29 |
| Registry notes | Subscribed and confirmed 2026-07-29 (sender [address withheld]). Sibling of the planned cms-newsroom web entry. The HHS departmental subscription is awaiting email confirmation; NIH Office of Research on Women's Health, the Office on Women's Health, and ODPHP lists are also confirmed and may be registered after evaluation. No bulletin observed as of the 2026-07-29 evening poll (~45-minute window); subscription confirmed, window open — activate on first parsed bulletin. |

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

**quiet** — Most recent item 2026-12-17, 12 days ago (quiet past 7 days).

This label has held since 2026-12-25T05:07:00Z (UTC) and was last re-checked 2026-12-29T04:56:52Z (UTC).

Counts are of our own requests, retries included. A 4xx or 5xx is the server declining to return content — that may be load, maintenance, on-demand generation, or a limit the publisher sets, and we cannot tell which from outside. Nothing here is a measurement of the publisher.

## Ingestion statistics

These figures describe this project's ingestion of this source — items we recorded and requests we made — and nothing else. They are not a measurement of the publisher.

### Last 24 hours

Last 24 hours: no items ingested

### Last 14 days

| Measure | Value |
|---|---|
| Items ingested | 2 in 14 days (0.14 per day) · most recent 2026-12-17 |
| Content length | 1,402 characters average, 1,402 median (shortest 1,375, longest 1,428) |
| Delivery mode | email-full — the bulletin carried the full item text |
| Mailbox | 2 bulletin(s), 0 subscription notice(s) in the last 14 days; most recent message 2026-12-17 |

Bulletins from this source are delivered to the project mailbox, so there are no requests to report. Its health is read from delivery recency alone.

Most recent item 2026-12-17, 12 days ago (quiet past 7 days).

### All time

Bulletins from this source are delivered to the project mailbox, so there are no requests to report. Its health is read from delivery recency alone.

### Last 30 days, day by day

Each day runs midnight to midnight on Eastern time (Washington, D.C.), the publication day the digests use; the stored request stamps remain UTC.

| Day | Items ingested |
|---|---|
| 2026-11-30 | 0 |
| 2026-12-01 | 0 |
| 2026-12-02 | 0 |
| 2026-12-03 | 1 |
| 2026-12-04 | 0 |
| 2026-12-05 | 0 |
| 2026-12-06 | 0 |
| 2026-12-07 | 0 |
| 2026-12-08 | 0 |
| 2026-12-09 | 0 |
| 2026-12-10 | 2 |
| 2026-12-11 | 0 |
| 2026-12-12 | 0 |
| 2026-12-13 | 0 |
| 2026-12-14 | 0 |
| 2026-12-15 | 0 |
| 2026-12-16 | 0 |
| 2026-12-17 | 2 |
| 2026-12-18 | 0 |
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

## Our ingestion assessment

**Model-written ingestion assessment**

We ingest CMS Newsroom bulletins by email from cmslists@subscriptions.cms.hhs.gov through the project mailbox, with raw capture, DKIM verification, and full item text in each message. The registry notes record the subscription as confirmed on 2026-07-29 and as a sibling of the planned cms-newsroom web entry. They also record that the HHS departmental subscription was awaiting email confirmation, and that the NIH Office of Research on Women's Health, the Office on Women's Health, and ODPHP lists were confirmed and may be registered after evaluation. The 14-day window holds two bulletins measuring between 1,375 and 1,428 characters, averaging 1,402, at a rate of 0.14 per day. The most recent is dated 2026-12-17, compared with 2026-12-03 previously. The mailbox records two bulletins and two messages, with no errors and no refused deliveries. Health reads quiet, 9 days after the last item, where the previous assessment read delivering. The window count and rate are unchanged, and the bulletin lengths have moved from 961 and 1,271 characters to the current range.

_Model-written assessment of our own ingestion, generated 2026-12-26 by haiku, prompt version 1, trigger: health-change. It restates our measured figures and is not official-record content._
