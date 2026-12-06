<!-- Markdown twin of https://fapd.info/sources/agriculture-email.html · Free Agentic Publication Digester -->
> This is the Markdown form of https://fapd.info/sources/agriculture-email.html. Content is licensed CC BY 4.0
> (credit "FAPD — Free Agentic Publication Digester"); quoted official government
> text is public domain. For factual claims, cite the official source each item
> links to. Canonical source: `sources/registry.yaml (id: agriculture-email)` in https://github.com/davidkarnowski/free-agentic-publication-digester.

# USDA News (email)

active · ingestion health: delivering · Executive · Tier 1 · email bulletin · Department of Agriculture

Official site: https://www.usda.gov/about-usda/news/press-releases · All sources: [sources.md](../sources.md)

## What this source is

The Department of Agriculture administers farm programs, food-safety inspection, nutrition assistance, and rural development. Its departmental bulletins carry press releases on program funding, disaster designations, trade actions, and regulatory decisions.

**Model-written orientation**

The Department of Agriculture administers federal farm support, food-safety inspection, nutrition assistance, and rural development. Its subscription bulletins carry press releases on program funding, disaster relief, trade actions, and regulatory decisions.

The Department of Agriculture (USDA) is a cabinet-level agency with responsibility for a broad range of domestic and international agricultural and food-related matters. The USDA administers farm-commodity support programs, regulates food safety through inspection, runs the nutrition-assistance programs (including SNAP, formerly food stamps), oversees rural development and lending, and represents U.S. agricultural interests in international trade.

The USDA is organized into multiple agencies and offices, each managing a specific function or commodity: the Food and Nutrition Service administers benefit programs; the Food Safety and Inspection Service conducts meat and poultry inspections; the Foreign Agricultural Service handles agricultural trade and exports; the Natural Resources Conservation Service manages conservation programs; the Farm Service Agency administers commodity programs and disaster assistance; and the Rural Development agency provides loans and grants for rural infrastructure and businesses. The Secretary of Agriculture chairs the department and has authority over agricultural policy, trade negotiations, and resource allocation.

The USDA departmental office distributes a subscription bulletin service to which this project subscribes. The bulletins report on departmental announcements, including press releases on farm-program funding, disaster designations and relief, agricultural trade actions and agreements, rule changes, grant awards, and policy initiatives. The content reflects the department's responsibility for agricultural production, food safety, food assistance, rural economic development, and natural-resource conservation.

Additionally, component agencies may operate their own bulletin services. This project may subscribe to those separately if content evaluation indicates distinct action streams warranting separate coverage.

Readers will see announcements spanning multiple agricultural sectors and programs—commodity-program payments, food-safety recalls or regulatory changes, disaster relief, rural-development funding, and trade actions—reflecting the department's broad jurisdiction over food, agriculture, and rural America.

_Model-written orientation, generated 2026-08-05 by haiku, prompt version 1. It may draw on general knowledge of public institutions and is not official-record content._

## Identity and registry record

| Field | Value |
|---|---|
| Registry id | `agriculture-email` |
| Agency / parent organization | Department of Agriculture |
| Branch | executive |
| Type | email bulletin |
| Status | active |
| Tier | 1 |
| URL (home) | https://www.usda.gov/about-usda/news/press-releases |
| URL (signup) | https://public.govdelivery.com/accounts/USDAOC/subscriber/new |
| Registered | 2026-07-29 |
| Registry notes | Subscribed and confirmed 2026-07-29 (sender [address withheld]). Sibling of agriculture-newsroom, whose web path robots.txt disallows — the first working input for this department. Component lists also subscribed and confirmed, to be split into their own entries if content evaluation shows distinct action streams: Foreign Agricultural Service, Food and Nutrition Service, Agricultural Marketing Service, APHIS, NIFA, Agricultural Research Service, Rural Development, and Farmers.gov. Gate-3 coverage evaluation (2026-07-30, from the 2026-07-29 bulletins): 2 bulletins carried 2 departmental releases, full text, DKIM-verified, with canonical usda.gov URLs. The subscription is the departmental press list; with the web channel refusing our client it is this department's only input, so the bulletin stream is the measure of its own coverage; component-list volume is observed under this entry until the split decision. |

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

**delivering** — 19 item(s) in the last 14 days; most recent 2026-12-05, delivered by email.

This label has held since 2026-08-03T18:46:01Z (UTC) and was last re-checked 2026-12-06T04:58:07Z (UTC).

Counts are of our own requests, retries included. A 4xx or 5xx is the server declining to return content — that may be load, maintenance, on-demand generation, or a limit the publisher sets, and we cannot tell which from outside. Nothing here is a measurement of the publisher.

## Ingestion statistics

These figures describe this project's ingestion of this source — items we recorded and requests we made — and nothing else. They are not a measurement of the publisher.

### Last 24 hours

Last 24 hours: 1 item(s) ingested

### Last 14 days

| Measure | Value |
|---|---|
| Items ingested | 19 in 14 days (1.36 per day) · most recent 2026-12-05 |
| Content length | 472 characters average, 349 median (shortest 124, longest 1,139) |
| Delivery mode | email-full — the bulletin carried the full item text |
| Mailbox | 19 bulletin(s), 0 subscription notice(s) in the last 14 days; most recent message 2026-12-05 |

Bulletins from this source are delivered to the project mailbox, so there are no requests to report. Its health is read from delivery recency alone.

19 item(s) in the last 14 days; most recent 2026-12-05, delivered by email.

### All time

Bulletins from this source are delivered to the project mailbox, so there are no requests to report. Its health is read from delivery recency alone.

### Last 30 days, day by day

Each day runs midnight to midnight on Eastern time (Washington, D.C.), the publication day the digests use; the stored request stamps remain UTC.

| Day | Items ingested |
|---|---|
| 2026-11-07 | 0 |
| 2026-11-08 | 0 |
| 2026-11-09 | 2 |
| 2026-11-10 | 6 |
| 2026-11-11 | 0 |
| 2026-11-12 | 1 |
| 2026-11-13 | 2 |
| 2026-11-14 | 0 |
| 2026-11-15 | 0 |
| 2026-11-16 | 2 |
| 2026-11-17 | 3 |
| 2026-11-18 | 1 |
| 2026-11-19 | 1 |
| 2026-11-20 | 2 |
| 2026-11-21 | 0 |
| 2026-11-22 | 0 |
| 2026-11-23 | 1 |
| 2026-11-24 | 3 |
| 2026-11-25 | 1 |
| 2026-11-26 | 0 |
| 2026-11-27 | 0 |
| 2026-11-28 | 0 |
| 2026-11-29 | 0 |
| 2026-11-30 | 2 |
| 2026-12-01 | 4 |
| 2026-12-02 | 3 |
| 2026-12-03 | 3 |
| 2026-12-04 | 1 |
| 2026-12-05 | 1 |
| 2026-12-06 | 0 |

## Our ingestion assessment

**Model-written ingestion assessment**

Our ingestion of USDA News runs through subscription bulletins delivered to the project mailbox. The bulletins carry full item text, are DKIM-verified, and the registry notes record usda.gov URLs. Over the 14-day window the mailbox recorded 19 bulletins and 19 messages, with no errors and no refused messages. We recorded 19 items, or 1.36 per day, with the most recent on 2026-12-05. The displayed days from 2026-11-30 to 2026-12-06 show 2, 4, 3, 3, 1, 1 and 0 items. Item text has a median of 349 characters, a minimum of 124 and a maximum of 1,139, averaging 472 characters. The registry notes record that component-list subscriptions are confirmed and that their volume is measured under this entry until a separation decision is made. Compared with the previous assessment, which recorded 25 items at 1.79 per day with the most recent on 2026-11-04, the item count and daily rate are lower and the most recent item is later. The median is higher (349 against 299) and the maximum is higher (1,139 against 859).

_Model-written assessment of our own ingestion, generated 2026-12-06 by haiku, prompt version 1, trigger: age-30d. It restates our measured figures and is not official-record content._
