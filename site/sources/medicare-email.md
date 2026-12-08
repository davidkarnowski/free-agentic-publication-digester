<!-- Markdown twin of https://fapd.info/sources/medicare-email.html · Free Agentic Publication Digester -->
> This is the Markdown form of https://fapd.info/sources/medicare-email.html. Content is licensed CC BY 4.0
> (credit "FAPD — Free Agentic Publication Digester"); quoted official government
> text is public domain. For factual claims, cite the official source each item
> links to. Canonical source: `sources/registry.yaml (id: medicare-email)` in https://github.com/davidkarnowski/free-agentic-publication-digester.

# Medicare (email)

active · ingestion health: delivering · Executive · Tier 2 · email bulletin · Department of Health and Human Services (CMS)

Official site: https://www.cms.gov/newsroom · All sources: [sources.md](../sources.md)

## What this source is

The Centers for Medicare & Medicaid Services administers Medicare. Its subscriber bulletins carry beneficiary-facing announcements — plan previews, enrollment periods, coverage changes, and program news — as CMS distributes them.

**Model-written orientation**

The Centers for Medicare & Medicaid Services publishes beneficiary-facing announcements about Medicare plans, enrollment periods, and coverage changes.

The Centers for Medicare & Medicaid Services (CMS), part of the Department of Health and Human Services, administers the Medicare program that provides health coverage to Americans age 65 and older and some younger people with disabilities or end-stage renal disease. Medicare is a major federal health insurance program serving tens of millions of beneficiaries through several program components: Original Medicare (Parts A and B), Medicare Advantage (Part C), and prescription drug coverage (Part D). CMS distributes subscriber bulletins with announcements and information relevant to Medicare beneficiaries and those considering Medicare enrollment. These bulletins include notifications about the annual enrollment period each fall when beneficiaries can change health plans and prescription drug coverage, previews of plan options for the coming year with details on premiums, deductibles, and covered services, notices of coverage changes or benefit updates that may affect current beneficiaries, and updates on Medicare programs and services. Readers will encounter straightforward, beneficiary-focused information about when enrollment periods occur, how to compare and select plans, what coverage options are available, and any changes to existing benefits or program rules. The content is designed for current Medicare beneficiaries seeking to stay informed about their options and any changes affecting their coverage, as well as those approaching eligibility for Medicare who are learning about the program. The announcements help beneficiaries make informed decisions about their health coverage and understand changes to the programs that provide their health insurance.

_Model-written orientation, generated 2026-10-02 by haiku, prompt version 1. It may draw on general knowledge of public institutions and is not official-record content._

## Identity and registry record

| Field | Value |
|---|---|
| Registry id | `medicare-email` |
| Agency / parent organization | Department of Health and Human Services (CMS) |
| Branch | executive |
| Type | email bulletin |
| Status | active |
| Tier | 2 |
| URL (home) | https://www.cms.gov/newsroom |
| Registered | 2026-10-01 |
| Registry notes | Activated 2026-10-01 on observed delivery (operator approval). The project mailbox received Medicare bulletins over the changeover window (e.g. 'Attention, preview 2027 plans now'). Subscribed through the publisher's own flow (sender [address withheld]); exact topic selection is in the operator's subscription records, not transcribed here. Content is beneficiary-facing program news; DKIM recorded per message at ingest. |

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

**delivering** — 3 item(s) in the last 14 days; most recent 2026-12-07, delivered by email.

This label has held since 2026-12-03T17:22:57Z (UTC) and was last re-checked 2026-12-08T04:54:28Z (UTC).

Counts are of our own requests, retries included. A 4xx or 5xx is the server declining to return content — that may be load, maintenance, on-demand generation, or a limit the publisher sets, and we cannot tell which from outside. Nothing here is a measurement of the publisher.

## Ingestion statistics

These figures describe this project's ingestion of this source — items we recorded and requests we made — and nothing else. They are not a measurement of the publisher.

### Last 24 hours

Last 24 hours: 1 item(s) ingested

### Last 14 days

| Measure | Value |
|---|---|
| Items ingested | 3 in 14 days (0.21 per day) · most recent 2026-12-07 |
| Content length | 1,433 characters average, 1,301 median (shortest 1,255, longest 1,744) |
| Delivery mode | email-full — the bulletin carried the full item text |
| Mailbox | 3 bulletin(s), 0 subscription notice(s) in the last 14 days; most recent message 2026-12-07 |

Bulletins from this source are delivered to the project mailbox, so there are no requests to report. Its health is read from delivery recency alone.

3 item(s) in the last 14 days; most recent 2026-12-07, delivered by email.

### All time

Bulletins from this source are delivered to the project mailbox, so there are no requests to report. Its health is read from delivery recency alone.

### Last 30 days, day by day

Each day runs midnight to midnight on Eastern time (Washington, D.C.), the publication day the digests use; the stored request stamps remain UTC.

| Day | Items ingested |
|---|---|
| 2026-11-09 | 0 |
| 2026-11-10 | 0 |
| 2026-11-11 | 0 |
| 2026-11-12 | 1 |
| 2026-11-13 | 0 |
| 2026-11-14 | 0 |
| 2026-11-15 | 0 |
| 2026-11-16 | 0 |
| 2026-11-17 | 0 |
| 2026-11-18 | 0 |
| 2026-11-19 | 1 |
| 2026-11-20 | 0 |
| 2026-11-21 | 0 |
| 2026-11-22 | 0 |
| 2026-11-23 | 0 |
| 2026-11-24 | 1 |
| 2026-11-25 | 0 |
| 2026-11-26 | 0 |
| 2026-11-27 | 0 |
| 2026-11-28 | 0 |
| 2026-11-29 | 0 |
| 2026-11-30 | 0 |
| 2026-12-01 | 0 |
| 2026-12-02 | 0 |
| 2026-12-03 | 1 |
| 2026-12-04 | 1 |
| 2026-12-05 | 0 |
| 2026-12-06 | 0 |
| 2026-12-07 | 1 |
| 2026-12-08 | 0 |

## Our ingestion assessment

**Model-written ingestion assessment**

We ingest Medicare bulletins by email from medicare@subscriptions.medicare.gov through the email adapter in full-text delivery mode, capturing each raw message and recording its DKIM result at ingest. The source was activated on 2026-10-01 on observed delivery, and the subscription was made through the publisher's own flow. The registry notes record no delivery incident. The 14-day window holds two bulletins measuring 1,255 and 1,915 characters, averaging 1,585, at a rate of 0.14 per day. The most recent is dated 2026-12-03. The mailbox records two bulletins and two messages, with no errors and no refused messages, and health reads delivering. Since the 2026-12-03 assessment, the window count has risen from one bulletin to two, the rate has doubled from 0.07 to 0.14, and the most recent date has moved from 2026-11-24 to 2026-12-03. Health has moved from quiet to delivering, and the mailbox count has risen from one message to two. The 1,915-character bulletin from 2026-11-24 remains in the window, and the new bulletin measures 1,255 characters.

_Model-written assessment of our own ingestion, generated 2026-12-04 by haiku, prompt version 1, trigger: health-change. It restates our measured figures and is not official-record content._
