<!-- Markdown twin of https://fapd.info/sources/uscis-email.html · Free Agentic Publication Digester -->
> This is the Markdown form of https://fapd.info/sources/uscis-email.html. Content is licensed CC BY 4.0
> (credit "FAPD — Free Agentic Publication Digester"); quoted official government
> text is public domain. For factual claims, cite the official source each item
> links to. Canonical source: `sources/registry.yaml (id: uscis-email)` in https://github.com/davidkarnowski/free-agentic-publication-digester.

# USCIS Updates (email)

active · ingestion health: delivering · Executive · Tier 2 · email bulletin · Department of Homeland Security (USCIS)

Official site: https://www.uscis.gov/newsroom · All sources: [sources.md](../sources.md)

## What this source is

United States Citizenship and Immigration Services adjudicates immigration and naturalization benefits. Its bulletins carry policy-manual updates, form revisions, filing-fee and processing changes, and program announcements that determine how applications are handled.

**Model-written orientation**

USCIS distributes policy updates, form revisions, and program announcements affecting immigration and naturalization adjudication.

United States Citizenship and Immigration Services (USCIS), a component of the Department of Homeland Security, adjudicates applications and petitions for immigration and naturalization benefits under federal immigration law. The agency processes visa petitions from employers, family members, and individuals; determines employment authorization; adjudicates asylum and refugee claims; processes applications for permanent residence (green cards); conducts naturalization proceedings and citizenship ceremonies; and administers humanitarian programs. USCIS maintains field offices in every state and maintains processing centers for applications and supporting documentation.

USCIS email bulletins communicate updates to immigration policy and procedures that directly affect how applicants are served and cases are adjudicated. Bulletins announce revisions to application forms—such as new versions of visa petition forms or naturalization application forms—and explain the changes and their effective dates. Announcements address filing fees and processing times, communicating fee increases or reductions and revised estimates for case processing. Policy updates cover manual procedures, eligibility criteria, interview requirements, and documentary requirements that immigration attorneys, employers, nonprofit organizations, and individuals need to understand. Program announcements address new initiatives, temporary programs, or pilot projects affecting specific visa categories or immigration benefits.

These bulletins ensure that stakeholders—including immigration attorneys, employers sponsoring workers, nonprofit organizations assisting immigrants, state agencies, and individuals pursuing immigration benefits—understand current procedures, applicable fees and forms, and policy changes. Implementation dates and transition information allow applicants and service providers to plan accordingly. Readers of this digest will see official guidance on how immigration procedures work, what forms and fees apply to different benefit types, and how policies and procedures evolve as the agency administers the immigration system. Content reflects USCIS's role in both routine benefit adjudication and policy-level decisions affecting immigration law implementation.

_Model-written orientation, generated 2026-08-06 by haiku, prompt version 1. It may draw on general knowledge of public institutions and is not official-record content._

## Identity and registry record

| Field | Value |
|---|---|
| Registry id | `uscis-email` |
| Agency / parent organization | Department of Homeland Security (USCIS) |
| Branch | executive |
| Type | email bulletin |
| Status | active |
| Tier | 2 |
| URL (home) | https://www.uscis.gov/newsroom |
| URL (signup) | https://public.govdelivery.com/accounts/USDHSCIS/subscriber/new |
| Registered | 2026-07-29 |
| Registry notes | Subscribed and confirmed 2026-07-29 (sender [address withheld]). Sibling of the planned uscis-newsroom web entry. Department-level DHS and ICE subscriptions are awaiting email confirmation. Gate-3 coverage evaluation (2026-07-30, from the 2026-07-29 bulletins): 1 bulletin carried 1 update, full text, DKIM-verified, with its canonical uscis.gov URL. The subscription is the agency's own update list covering policy-manual, form, and processing changes — document classes the newsroom page also lists; per-topic subscription scope means the newsroom comparison stays part of coverage accounting as volume accrues. |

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

**delivering** — 4 item(s) in the last 14 days; most recent 2026-12-17, delivered by email.

This label has held since 2026-12-01T21:49:04Z (UTC) and was last re-checked 2026-12-21T04:56:53Z (UTC).

Counts are of our own requests, retries included. A 4xx or 5xx is the server declining to return content — that may be load, maintenance, on-demand generation, or a limit the publisher sets, and we cannot tell which from outside. Nothing here is a measurement of the publisher.

## Ingestion statistics

These figures describe this project's ingestion of this source — items we recorded and requests we made — and nothing else. They are not a measurement of the publisher.

### Last 24 hours

Last 24 hours: no items ingested

### Last 14 days

| Measure | Value |
|---|---|
| Items ingested | 4 in 14 days (0.29 per day) · most recent 2026-12-17 |
| Content length | 2,707 characters average, 2,400 median (shortest 1,127, longest 4,903) |
| Delivery mode | email-full — the bulletin carried the full item text |
| Mailbox | 5 bulletin(s), 0 subscription notice(s) in the last 14 days; most recent message 2026-12-17 |

Bulletins from this source are delivered to the project mailbox, so there are no requests to report. Its health is read from delivery recency alone.

4 item(s) in the last 14 days; most recent 2026-12-17, delivered by email.

### All time

Bulletins from this source are delivered to the project mailbox, so there are no requests to report. Its health is read from delivery recency alone.

### Last 30 days, day by day

Each day runs midnight to midnight on Eastern time (Washington, D.C.), the publication day the digests use; the stored request stamps remain UTC.

| Day | Items ingested |
|---|---|
| 2026-11-22 | 0 |
| 2026-11-23 | 0 |
| 2026-11-24 | 0 |
| 2026-11-25 | 0 |
| 2026-11-26 | 0 |
| 2026-11-27 | 0 |
| 2026-11-28 | 0 |
| 2026-11-29 | 0 |
| 2026-11-30 | 0 |
| 2026-12-01 | 2 |
| 2026-12-02 | 0 |
| 2026-12-03 | 0 |
| 2026-12-04 | 0 |
| 2026-12-05 | 0 |
| 2026-12-06 | 0 |
| 2026-12-07 | 2 |
| 2026-12-08 | 0 |
| 2026-12-09 | 1 |
| 2026-12-10 | 1 |
| 2026-12-11 | 0 |
| 2026-12-12 | 0 |
| 2026-12-13 | 0 |
| 2026-12-14 | 0 |
| 2026-12-15 | 0 |
| 2026-12-16 | 1 |
| 2026-12-17 | 1 |
| 2026-12-18 | 0 |
| 2026-12-19 | 0 |
| 2026-12-20 | 0 |
| 2026-12-21 | 0 |

## Our ingestion assessment

**Model-written ingestion assessment**

USCIS Updates reach us from uscis@messages.dhs.gov through the email adapter, delivered in full-text mode with DKIM recorded at ingest. The subscription was confirmed 2026-07-29, and the registry status is active at tier 2. A 2026-07-30 coverage evaluation of the 2026-07-29 bulletins found one update, delivered as full text with its canonical uscis.gov URL. The registry notes say this subscription's scope overlaps the uscis.gov newsroom page, so that comparison remains part of coverage accounting. Over the 14-day window we ingested three bulletins, a rate of 0.21 per day, with measured lengths from 154 to 519 characters, a median of 492, and an average of 388. Two of the bulletins arrived on 2026-12-01, and the hourly record for that day marks the 16:00 hour as high. The mailbox shows three messages and three bulletins, with no administrative messages, errors, or refused messages; the last arrived 2026-12-01T21:42:42Z. Compared with the 2026-11-28 assessment, which recorded one bulletin of 519 characters dated 2026-11-19 with health reading quiet, the window count rose from one to three, the most recent date moved to 2026-12-01, the shortest measured bulletin is now 154 characters, and health moved from quiet to delivering.

_Model-written assessment of our own ingestion, generated 2026-12-02 by haiku, prompt version 1, trigger: health-change. It restates our measured figures and is not official-record content._
