<!-- Markdown twin of https://fapd.info/sources/uscg-email.html · Free Agentic Publication Digester -->
> This is the Markdown form of https://fapd.info/sources/uscg-email.html. Content is licensed CC BY 4.0
> (credit "FAPD — Free Agentic Publication Digester"); quoted official government
> text is public domain. For factual claims, cite the official source each item
> links to. Canonical source: `sources/registry.yaml (id: uscg-email)` in https://github.com/davidkarnowski/free-agentic-publication-digester.

# Coast Guard News (email)

planned · ingestion health: quiet · Executive · Tier 2 · email bulletin · Department of Homeland Security (U.S. Coast Guard)

Official site: https://www.news.uscg.mil/ · All sources: [sources.md](../sources.md)

## What this source is

The United States Coast Guard conducts maritime search and rescue, law enforcement, and marine safety and environmental response. Its bulletins carry operational announcements, safety alerts, and marine-casualty and enforcement news.

**Model-written orientation**

The United States Coast Guard distributes operational announcements, safety alerts, and maritime-casualty news by email subscription.

The United States Coast Guard, a component of the Department of Homeland Security, operates as the nation's maritime law-enforcement and safety agency. The Coast Guard conducts search and rescue operations at sea; enforces federal maritime laws and international maritime treaties; maintains aids to navigation; inspects commercial vessels and facilities; responds to marine pollution incidents; and conducts coastal and offshore security operations. The service operates a fleet of cutters, boats, and aircraft deployed at stations, sectors, and districts throughout U.S. coastal waters and the Great Lakes.

The Coast Guard's email bulletins carry operational announcements about significant Coast Guard activities, enforcement actions, and personnel developments. Safety alerts communicate maritime hazards to commercial mariners, recreational boaters, and the public—including weather hazards, navigation obstructions, facility closures, and safety procedures or requirements. The bulletins also report significant marine casualties such as vessel accidents, injuries, or environmental incidents; enforcement operations including boardings, arrests, or regulatory actions; and search and rescue activities. These communications inform stakeholders including maritime industry operators, state and local authorities, recreational boating organizations, and the general public about conditions affecting maritime operations and public safety.

The bulletins reflect the Coast Guard's operational tempo and mission across multiple areas of responsibility. Readers of this digest will encounter safety information relevant to maritime commerce and recreation, reports of enforcement and rescue activities, and operational updates from Coast Guard units and facilities throughout the United States. Content spans activities from coastal regions to offshore waters and includes announcements from all Coast Guard districts and field commanders. The email list serves as the service's official channel for communicating safety-critical information and operational developments to mariners and the public.

_Model-written orientation, generated 2026-08-06 by haiku, prompt version 1. It may draw on general knowledge of public institutions and is not official-record content._

## Identity and registry record

| Field | Value |
|---|---|
| Registry id | `uscg-email` |
| Agency / parent organization | Department of Homeland Security (U.S. Coast Guard) |
| Branch | executive |
| Type | email bulletin |
| Status | planned |
| Tier | 2 |
| URL (home) | https://www.news.uscg.mil/ |
| Registered | 2026-07-29 |
| Registry notes | Subscribed and confirmed 2026-07-29 (sender [address withheld]). Sibling of uscg-news, whose robots.txt disallows our client. A second consent-based path alongside the planned DVIDS API integration; content evaluation will determine which carries the fuller record. Signup URL not recorded: the address inferred from the sender was checked and did not resolve, so only the confirmed sender is asserted here. No bulletin observed as of the 2026-07-29 evening poll (~45-minute window); subscription confirmed, window open — activate on first parsed bulletin. |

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

**quiet** — Most recent item 2026-10-30, 43 days ago (quiet past 7 days).

This label has held since 2026-11-07T05:22:07Z (UTC) and was last re-checked 2026-12-12T04:49:54Z (UTC).

Counts are of our own requests, retries included. A 4xx or 5xx is the server declining to return content — that may be load, maintenance, on-demand generation, or a limit the publisher sets, and we cannot tell which from outside. Nothing here is a measurement of the publisher.

## Ingestion statistics

These figures describe this project's ingestion of this source — items we recorded and requests we made — and nothing else. They are not a measurement of the publisher.

### Last 24 hours

Last 24 hours: no items ingested

### Last 14 days

| Measure | Value |
|---|---|
| Items ingested | none in the last 14 days — most recent 2026-10-30 |
| Mailbox | no message from this sender in the last 14 days |

Bulletins from this source are delivered to the project mailbox, so there are no requests to report. Its health is read from delivery recency alone.

Most recent item 2026-10-30, 43 days ago (quiet past 7 days).

### All time

Bulletins from this source are delivered to the project mailbox, so there are no requests to report. Its health is read from delivery recency alone.

### Last 30 days, day by day

No requests and no items were recorded in the last 30 days, so there is nothing to chart.

## Our ingestion assessment

**Model-written ingestion assessment**

We ingest Coast Guard News through the email adapter from GovDelivery bulletins sent by uscoastguard@service.govdelivery.com. The subscription was confirmed on 2026-07-29, and the registry status remains planned at tier 2. The 14-day window holds no bulletins. The most recent item is dated 2026-10-30, 40 days before this assessment, so health reads quiet. The mailbox block reports zero messages and zero bulletins, with no errors or refused deliveries, and the collector reports no consecutive errors. The most recent bulletin previously measured 8,597 characters, but no length statistics are available for the current window. The registry records no delivery incidents and no signup URL, because the address inferred from the sender did not resolve. Since the 2026-11-08 assessment, which recorded one bulletin dated 2026-10-30 in the window, the 14-day count has fallen from 1 to 0 and the mailbox message and bulletin counts from 1 to 0. Health reads quiet in both assessments.

_Model-written assessment of our own ingestion, generated 2026-12-09 by haiku, prompt version 1, trigger: age-30d. It restates our measured figures and is not official-record content._
