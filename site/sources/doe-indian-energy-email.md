<!-- Markdown twin of https://fapd.info/sources/doe-indian-energy-email.html · Free Agentic Publication Digester -->
> This is the Markdown form of https://fapd.info/sources/doe-indian-energy-email.html. Content is licensed CC BY 4.0
> (credit "FAPD — Free Agentic Publication Digester"); quoted official government
> text is public domain. For factual claims, cite the official source each item
> links to. Canonical source: `sources/registry.yaml (id: doe-indian-energy-email)` in https://github.com/davidkarnowski/free-agentic-publication-digester.

# DOE Office of Indian Energy (email)

planned · ingestion health: delivering · Executive · Tier 3 · email bulletin · Department of Energy, Office of Indian Energy Policy and Programs

Official site: https://www.energy.gov/indianenergy · All sources: [sources.md](../sources.md)

## What this source is

The Department of Energy's Office of Indian Energy funds and supports tribal energy development. Its bulletins carry funding opportunities, grant results, and program updates.

**Model-written orientation**

The DOE Office of Indian Energy funds and supports tribal energy development and sovereignty initiatives. Its emails carry funding announcements, grant results, and program updates.

The Office of Indian Energy Policy and Programs (IEPP) is part of the Department of Energy and works specifically with Native American tribes and Alaska Native villages to advance energy development aligned with tribal priorities and sovereignty. The office recognizes tribal nations as governments and partners with them on energy policy, project development, financing, and capacity building. Its mission centers on supporting tribes in achieving energy independence, building local economic opportunity, and managing energy resources according to tribal values and needs.

The office administers grant programs, technical assistance initiatives, and financing programs that support tribal energy projects. Funded activities include renewable energy development (solar, wind, geothermal), energy efficiency in tribal facilities and homes, grid modernization and resilience projects, feasibility studies and planning, workforce development and training, and institutional capacity building within tribal governments and entities. IEPP also works on broadband deployment in Indian Country, recognizing the connection between energy and digital infrastructure.

Beyond grants, the office provides technical assistance, workforce development resources, and connections to financing mechanisms including loan guarantees and private capital sources. It maintains a knowledge center with resources on renewable energy, energy efficiency, project development, and financing for tribal communities. The office coordinates with other federal agencies and private sector partners to increase support for tribal energy initiatives.

When IEPP appears in the digest, you will see grant solicitations with application deadlines, grant awards and project selections, technical assistance announcements, workforce training opportunity notices, research findings on tribal energy topics, and updates on IEPP initiatives. Documents may also include announcements of partnerships, financing opportunities, or policy developments affecting tribal energy work.

The office's announcements are relevant to tribal governments and their energy entities, tribal nonprofits and enterprises, and organizations supporting tribal energy development.

_Model-written orientation, generated 2026-09-27 by haiku, prompt version 1. It may draw on general knowledge of public institutions and is not official-record content._

## Identity and registry record

| Field | Value |
|---|---|
| Registry id | `doe-indian-energy-email` |
| Agency / parent organization | Department of Energy, Office of Indian Energy Policy and Programs |
| Branch | executive |
| Type | email bulletin |
| Status | planned |
| Tier | 3 |
| URL (home) | https://www.energy.gov/indianenergy |
| URL (signup) | https://public.govdelivery.com/accounts/USDOEIE/subscriber/new |
| Registered | 2026-09-26 |
| Registry notes | Subscription confirmed through the publisher's own signup flow (sender [address withheld]). Bulletins were observed in the project mailbox before registration; registered 2026-09-26 and ingested from the first poll after deploy — earlier bulletins are not backfilled. Gate-3 coverage evaluation pending first ingested bulletins. Related entries that can publish the same news: energy-newsroom. A copy at the same URL merges as corroboration (GUIDE §3); the same event published at a different URL is listed separately, by rule. |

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

**delivering** — 2 item(s) in the last 14 days; most recent 2026-12-09, delivered by email.

This label has held since 2026-12-03T20:21:51Z (UTC) and was last re-checked 2026-12-10T04:57:10Z (UTC).

Counts are of our own requests, retries included. A 4xx or 5xx is the server declining to return content — that may be load, maintenance, on-demand generation, or a limit the publisher sets, and we cannot tell which from outside. Nothing here is a measurement of the publisher.

## Ingestion statistics

These figures describe this project's ingestion of this source — items we recorded and requests we made — and nothing else. They are not a measurement of the publisher.

### Last 24 hours

Last 24 hours: 1 item(s) ingested

### Last 14 days

| Measure | Value |
|---|---|
| Items ingested | 2 in 14 days (0.14 per day) · most recent 2026-12-09 |
| Content length | 232 characters average, 232 median (shortest 224, longest 241) |
| Delivery mode | email-full — the bulletin carried the full item text |
| Mailbox | 3 bulletin(s), 0 subscription notice(s) in the last 14 days; most recent message 2026-12-09 |

Bulletins from this source are delivered to the project mailbox, so there are no requests to report. Its health is read from delivery recency alone.

2 item(s) in the last 14 days; most recent 2026-12-09, delivered by email.

### All time

Bulletins from this source are delivered to the project mailbox, so there are no requests to report. Its health is read from delivery recency alone.

### Last 30 days, day by day

Each day runs midnight to midnight on Eastern time (Washington, D.C.), the publication day the digests use; the stored request stamps remain UTC.

| Day | Items ingested |
|---|---|
| 2026-11-11 | 0 |
| 2026-11-12 | 1 |
| 2026-11-13 | 1 |
| 2026-11-14 | 0 |
| 2026-11-15 | 0 |
| 2026-11-16 | 0 |
| 2026-11-17 | 1 |
| 2026-11-18 | 1 |
| 2026-11-19 | 0 |
| 2026-11-20 | 0 |
| 2026-11-21 | 0 |
| 2026-11-22 | 0 |
| 2026-11-23 | 1 |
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
| 2026-12-04 | 0 |
| 2026-12-05 | 0 |
| 2026-12-06 | 0 |
| 2026-12-07 | 0 |
| 2026-12-08 | 0 |
| 2026-12-09 | 1 |
| 2026-12-10 | 0 |

## Our ingestion assessment

**Model-written ingestion assessment**

We ingest DOE Office of Indian Energy bulletins by email from indianenergy@public.govdelivery.com through the email adapter, with full item text, DKIM verification, and raw capture. Registration was 2026-09-26, and earlier bulletins were not backfilled. The registry status is planned at tier 3, the Gate-3 coverage evaluation is pending, and energy-newsroom is listed as a related entry. The 14-day window holds three items measuring 241 to 328 characters, averaging 291 with a median of 305, at a rate of 0.21 per day. The most recent is dated 2026-12-03, and health reads delivering. The mailbox counters record four bulletins and four messages, with no errors and no refused messages. The bulletin count is one above the measured window count, and this assessment does not reconcile the two. Since the previous assessment dated 2026-12-03, the window count has risen from two items to three, the rate has risen from 0.14 to 0.21, and the most recent date has moved from 2026-11-24 to 2026-12-03. Health has moved from quiet to delivering, and the mailbox has risen from three bulletins to four. The shortest item measures 241 characters, below the earlier 305-character minimum.

_Model-written assessment of our own ingestion, generated 2026-12-04 by haiku, prompt version 1, trigger: health-change. It restates our measured figures and is not official-record content._
