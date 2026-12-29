<!-- Markdown twin of https://fapd.info/sources/pbgc-email.html · Free Agentic Publication Digester -->
> This is the Markdown form of https://fapd.info/sources/pbgc-email.html. Content is licensed CC BY 4.0
> (credit "FAPD — Free Agentic Publication Digester"); quoted official government
> text is public domain. For factual claims, cite the official source each item
> links to. Canonical source: `sources/registry.yaml (id: pbgc-email)` in https://github.com/davidkarnowski/free-agentic-publication-digester.

# PBGC Updates (email)

planned · ingestion health: delivering · Executive · Tier 3 · email bulletin · Pension Benefit Guaranty Corporation

Official site: https://www.pbgc.gov/news · All sources: [sources.md](../sources.md)

## What this source is

The Pension Benefit Guaranty Corporation insures private-sector defined-benefit pension plans and takes over failed plans. Its bulletins carry trusteeship announcements, premium and interest-rate notices, and policy guidance affecting plan sponsors and retirees.

**Model-written orientation**

The Pension Benefit Guaranty Corporation sends email updates on pension plan trusteeship, premium rates, and guidance for plan sponsors and retirees.

The Pension Benefit Guaranty Corporation is a self-financing federal agency that protects the retirement income of American workers covered by private-sector defined-benefit pension plans. When a pension plan has insufficient assets to pay promised benefits and the plan sponsor cannot meet its obligations, the PBGC steps in as trustee, assumes the plan's assets and liabilities, and pays benefits to participants and retirees up to federally insured limits. The PBGC also collects insurance premiums from plan sponsors to fund this guarantee.

The PBGC email subscription delivers official announcements to plan sponsors—employers and unions that sponsor pension plans—and the professional advisors who serve them. Subscribers receive notices when the PBGC takes trusteeship of a failed plan, specifying the plan name, the plan sponsor, and the effective date of the PBGC's assumption. Announcements cover premium-rate adjustments for the coming year (the insurance premiums employers must pay per participant), interest-rate announcements used in calculating pension liabilities and funding requirements, policy guidance on plan administration and compliance with federal law, and notices of changes to benefit-guarantee levels (the maximum benefit the PBGC will pay if a plan fails). Readers also receive statistical releases about the pension insurance program—the number of plans, participants covered, and funding levels—and notices of significant regulatory or legislative changes affecting pension obligations. The feed targets plan sponsors, pension administrators, actuaries, attorneys, and financial advisors managing or advising on defined-benefit plans. Announcements of new trusteeship actions carry operational details for affected plan participants and beneficiaries. Premium-rate notices and funding guidance are essential to plan sponsors' financial planning and compliance obligations. The stream reflects the PBGC's dual role: guaranteeing retirement income for workers and collecting data and premiums to sustain the insurance program.

_Model-written orientation, generated 2026-08-06 by haiku, prompt version 1. It may draw on general knowledge of public institutions and is not official-record content._

## Identity and registry record

| Field | Value |
|---|---|
| Registry id | `pbgc-email` |
| Agency / parent organization | Pension Benefit Guaranty Corporation |
| Branch | executive |
| Type | email bulletin |
| Status | planned |
| Tier | 3 |
| URL (home) | https://www.pbgc.gov/news |
| Registered | 2026-07-29 |
| Registry notes | Subscribed and confirmed 2026-07-29 (sender [address withheld]). New coverage: no registered source before this subscription. Signup URL not recorded: the address inferred from the sender was checked and did not resolve, so only the confirmed sender is asserted here. No bulletin observed as of the 2026-07-29 evening poll (~45-minute window); subscription confirmed, window open — activate on first parsed bulletin. |

## How we ingest it

| Term | Description |
|---|---|
| Channel | email bulletin |
| Method | Subscription bulletins to the project mailbox, ingested by the email adapter (src/fapd/email_sources.py; raw RFC-5322 capture, DKIM verify-and-archive). |
| Requests | none — bulletins are delivered to the project mailbox by the agency's own subscription service |
| Authenticity | every message's DKIM signature is checked on arrival and the result is disclosed on each item; in the inbox a failing signature is labeled, never silently dropped; in the junk folder, which is read too, only a message whose signature verifies and matches the sender's domain is accepted, and the rest are refused and counted |
| Capture and hash | captured raw content is hashed (SHA-256) into the day's committed provenance manifest, hash-chained day to day (PROVENANCE.md) |

## Ingestion health

**delivering** — 1 item(s) in the last 14 days; most recent 2026-12-28, delivered by email.

This label has held since 2026-12-28T16:58:13Z (UTC) and was last re-checked 2026-12-29T04:56:52Z (UTC).

Counts are of our own requests, retries included. A 4xx or 5xx is the server declining to return content — that may be load, maintenance, on-demand generation, or a limit the publisher sets, and we cannot tell which from outside. Nothing here is a measurement of the publisher.

## Ingestion statistics

These figures describe this project's ingestion of this source — items we recorded and requests we made — and nothing else. They are not a measurement of the publisher.

### Last 24 hours

Last 24 hours: 1 item(s) ingested

### Last 14 days

| Measure | Value |
|---|---|
| Items ingested | 1 in 14 days (0.07 per day) · most recent 2026-12-28 |
| Content length | 3,858 characters average, 3,858 median (shortest 3,858, longest 3,858) |
| Delivery mode | email-full — the bulletin carried the full item text |
| Mailbox | 1 bulletin(s), 0 subscription notice(s) in the last 14 days; most recent message 2026-12-28 |

Bulletins from this source are delivered to the project mailbox, so there are no requests to report. Its health is read from delivery recency alone.

1 item(s) in the last 14 days; most recent 2026-12-28, delivered by email.

### All time

Bulletins from this source are delivered to the project mailbox, so there are no requests to report. Its health is read from delivery recency alone.

### Last 30 days, day by day

Each day runs midnight to midnight on Eastern time (Washington, D.C.), the publication day the digests use; the stored request stamps remain UTC.

| Day | Items ingested |
|---|---|
| 2026-11-30 | 1 |
| 2026-12-01 | 0 |
| 2026-12-02 | 1 |
| 2026-12-03 | 0 |
| 2026-12-04 | 0 |
| 2026-12-05 | 0 |
| 2026-12-06 | 0 |
| 2026-12-07 | 1 |
| 2026-12-08 | 0 |
| 2026-12-09 | 0 |
| 2026-12-10 | 0 |
| 2026-12-11 | 0 |
| 2026-12-12 | 0 |
| 2026-12-13 | 0 |
| 2026-12-14 | 1 |
| 2026-12-15 | 0 |
| 2026-12-16 | 0 |
| 2026-12-17 | 0 |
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
| 2026-12-28 | 1 |
| 2026-12-29 | 0 |

## Our ingestion assessment

**Model-written ingestion assessment**

We ingest PBGC Updates from subscription bulletins sent by the PBGC subscription sender to the project mailbox, through the email adapter in email-full mode, with raw capture and DKIM verification. The subscription was confirmed on 2026-07-29. The registry status reads planned. The registry notes record that the signup URL was not recorded, because an address inferred from the sender did not resolve. In the 14-day window we recorded one item, dated 2026-12-28 and 3,858 characters long, a rate of 0.07 per day, and health reads delivering. The mailbox shows one message and one bulletin, with no administrative messages, errors, or refused deliveries, and the last message arrived 2026-12-28. Compared with the previous assessment of 2026-12-23, which recorded one bulletin dated 2026-12-14 at 4,242 characters with health reading quiet, the window count is unchanged at one, the most recent date moved from 2026-12-14 to 2026-12-28, the item length moved from 4,242 to 3,858 characters, mailbox counts are unchanged at one message and one bulletin, and health changed from quiet to delivering.

_Model-written assessment of our own ingestion, generated 2026-12-29 by haiku, prompt version 1, trigger: health-change. It restates our measured figures and is not official-record content._
