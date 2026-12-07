<!-- Markdown twin of https://fapd.info/sources/usda-rd-email.html · Free Agentic Publication Digester -->
> This is the Markdown form of https://fapd.info/sources/usda-rd-email.html. Content is licensed CC BY 4.0
> (credit "FAPD — Free Agentic Publication Digester"); quoted official government
> text is public domain. For factual claims, cite the official source each item
> links to. Canonical source: `sources/registry.yaml (id: usda-rd-email)` in https://github.com/davidkarnowski/free-agentic-publication-digester.

# USDA Rural Development (email)

planned · ingestion health: quiet · Executive · Tier 2 · email bulletin · Department of Agriculture, Rural Development

Official site: https://www.rd.usda.gov/ · All sources: [sources.md](../sources.md)

## What this source is

USDA Rural Development finances housing, utilities, and business development in rural areas. Its bulletins carry news releases on program funding, rules, and leadership.

**Model-written orientation**

USDA Rural Development publishes bulletins on program funding, policy changes, rules, and announcements affecting rural housing, utilities, and business development.

USDA Rural Development, a division of the Department of Agriculture, finances housing, utilities, and business development in rural areas and small towns. The agency uses federal loan and grant programs to support rural residents and communities in areas where private financing may be limited or unavailable.

Rural Development email bulletins carry news releases on grant awards and funding opportunities, policy changes affecting programs, new rules or guidance, and announcements. Readers of the digest will see announcements of available funding for purposes such as rural housing development or renovation, rural utility infrastructure, rural business expansion and creation, water and waste disposal systems, and community facilities. The agency may also announce changes to program eligibility, application processes, or rules affecting applicants and communities.

Rural Development operates in rural regions of all states. Its work encompasses individual housing loans and grants, cooperative and business lending, utility and water system infrastructure financing, and community facility support. The agency works with local partners, nonprofit organizations, and private lenders to deliver its programs.

The agency's email channel carries announcements from headquarters and may include program updates, policy guidance, or funding opportunities affecting rural development nationwide. A reader of this digest will see the ongoing deployment of federal rural development resources and policy changes affecting rural communities. The agency also publishes notices and rules in the Federal Register; items there appear under separate registry entries.

Unlike regulatory agencies, Rural Development's primary role is financing and support rather than enforcement or standard-setting. Items appear in the digest as the agency publishes them through the email channel and do not include announcements or releases published before the email subscription was activated or through other agency channels.

_Model-written orientation, generated 2026-09-27 by haiku, prompt version 1. It may draw on general knowledge of public institutions and is not official-record content._

## Identity and registry record

| Field | Value |
|---|---|
| Registry id | `usda-rd-email` |
| Agency / parent organization | Department of Agriculture, Rural Development |
| Branch | executive |
| Type | email bulletin |
| Status | planned |
| Tier | 2 |
| URL (home) | https://www.rd.usda.gov/ |
| URL (signup) | https://public.govdelivery.com/accounts/USDARD/subscriber/new |
| Registered | 2026-09-26 |
| Registry notes | Subscription confirmed through the publisher's own signup flow (sender [address withheld]). Bulletins were observed in the project mailbox before registration; registered 2026-09-26 and ingested from the first poll after deploy — earlier bulletins are not backfilled. Gate-3 coverage evaluation pending first ingested bulletins. Related entries that can publish the same news: agriculture-email. A copy at the same URL merges as corroboration (GUIDE §3); the same event published at a different URL is listed separately, by rule. |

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

**quiet** — Most recent item 2026-11-25, 12 days ago (quiet past 7 days).

This label has held since 2026-12-03T05:12:30Z (UTC) and was last re-checked 2026-12-07T04:58:29Z (UTC).

Counts are of our own requests, retries included. A 4xx or 5xx is the server declining to return content — that may be load, maintenance, on-demand generation, or a limit the publisher sets, and we cannot tell which from outside. Nothing here is a measurement of the publisher.

## Ingestion statistics

These figures describe this project's ingestion of this source — items we recorded and requests we made — and nothing else. They are not a measurement of the publisher.

### Last 24 hours

Last 24 hours: no items ingested

### Last 14 days

| Measure | Value |
|---|---|
| Items ingested | 1 in 14 days (0.07 per day) · most recent 2026-11-25 |
| Content length | 2,561 characters average, 2,561 median (shortest 2,561, longest 2,561) |
| Delivery mode | email-full — the bulletin carried the full item text |
| Mailbox | 2 bulletin(s), 0 subscription notice(s) in the last 14 days; most recent message 2026-11-25 |

Bulletins from this source are delivered to the project mailbox, so there are no requests to report. Its health is read from delivery recency alone.

Most recent item 2026-11-25, 12 days ago (quiet past 7 days).

### All time

Bulletins from this source are delivered to the project mailbox, so there are no requests to report. Its health is read from delivery recency alone.

### Last 30 days, day by day

Each day runs midnight to midnight on Eastern time (Washington, D.C.), the publication day the digests use; the stored request stamps remain UTC.

| Day | Items ingested |
|---|---|
| 2026-11-08 | 0 |
| 2026-11-09 | 0 |
| 2026-11-10 | 0 |
| 2026-11-11 | 0 |
| 2026-11-12 | 0 |
| 2026-11-13 | 1 |
| 2026-11-14 | 0 |
| 2026-11-15 | 0 |
| 2026-11-16 | 0 |
| 2026-11-17 | 0 |
| 2026-11-18 | 1 |
| 2026-11-19 | 1 |
| 2026-11-20 | 1 |
| 2026-11-21 | 0 |
| 2026-11-22 | 0 |
| 2026-11-23 | 0 |
| 2026-11-24 | 0 |
| 2026-11-25 | 1 |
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

## Our ingestion assessment

**Model-written ingestion assessment**

We ingest USDA Rural Development bulletins by email from three configured sender addresses, through the project mailbox, with full item text, DKIM verification, and raw capture. Registration was 2026-09-26, and earlier bulletins were not backfilled. The registry status is planned, the Gate-3 coverage evaluation is pending first ingested bulletins, and agriculture-email is listed as a related entry. The 14-day window holds one item measuring 2,561 characters, at a rate of 0.07 per day, dated 2026-11-25. Health reads quiet, nine days after that item. The daily activity for 2026-11-28 through 2026-12-04 records no items. The mailbox counters show two bulletins and two messages in the window, with no errors and no refused deliveries, while the measured window counts one item; this assessment does not reconcile the two counts. Since the 2026-11-14 assessment, the window count has fallen from two items to one, the rate has halved from 0.14 to 0.07, the most recent date has moved from 2026-11-13 to 2026-11-25, and health has moved from delivering to quiet. The two earlier items, measuring 2,182 and 8,537 characters, are no longer in the window.

_Model-written assessment of our own ingestion, generated 2026-12-04 by haiku, prompt version 1, trigger: health-change. It restates our measured figures and is not official-record content._
