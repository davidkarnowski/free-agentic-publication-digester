<!-- Markdown twin of https://fapd.info/sources/whitehouse-executive-orders.html · Free Agentic Publication Digester -->
> This is the Markdown form of https://fapd.info/sources/whitehouse-executive-orders.html. Content is licensed CC BY 4.0
> (credit "FAPD — Free Agentic Publication Digester"); quoted official government
> text is public domain. For factual claims, cite the official source each item
> links to. Canonical source: `sources/registry.yaml (id: whitehouse-executive-orders)` in https://github.com/davidkarnowski/free-agentic-publication-digester.

# White House Executive Orders

active · ingestion health: delivering · Executive · Tier 1 · RSS feed · Executive Office of the President

Official site: https://www.whitehouse.gov/presidential-actions/executive-orders/ · All sources: [sources.md](../sources.md)

## What this source is

The executive-orders category of whitehouse.gov's presidential actions. A narrower feed than the parent, and a deeper one: because each feed is capped at 30 items, proclamations crowd executive orders out of the combined feed, so this one reaches substantially further back in time.

**Model-written orientation**

A specialized White House feed publishing executive orders, providing more comprehensive historical coverage than the broader presidential actions feed.

Executive orders are a category of presidential instruments through which the President directs executive-branch agencies and establishes policy within the scope of executive authority. Each executive order has the force of law and typically directs federal agencies to take specific actions, establish procedures, or implement policy changes.

This feed collects executive orders specifically, narrowing the broader presidential actions feed—which includes proclamations, memoranda, and nominations—to focus on orders alone. Because the White House maintains a chronological feed capped at 30 recent items, and because proclamations and memoranda are issued frequently, executive orders can fall out of the main presidential actions feed relatively quickly. This dedicated feed preserves a longer historical window, allowing readers to access a more complete record of recent executive orders without them being displaced by other forms of presidential action.

The orders published here cover the full scope of executive authority: foreign policy and trade, appointments and personnel, regulatory matters, agency organization and operations, national security, emergency declarations, and other matters within presidential purview. Each order is published with its full text, the date signed, and any accompanying explanatory materials.

Executive orders are official government publications with legal force. They serve as the formal record of executive directives and are cited in legal proceedings, agency operations, and policy analysis. This feed represents the real-time publication of executive orders as they are signed, before they are compiled in official registers or legal databases.

Readers accessing this source receive the complete, chronologically ordered record of recent executive orders with minimal lag from the moment of signing.

_Model-written orientation, generated 2026-08-07 by haiku, prompt version 1. It may draw on general knowledge of public institutions and is not official-record content._

## Identity and registry record

| Field | Value |
|---|---|
| Registry id | `whitehouse-executive-orders` |
| Agency / parent organization | Executive Office of the President |
| Branch | executive |
| Type | RSS feed |
| Status | active |
| Tier | 1 |
| URL (feed) | https://www.whitehouse.gov/presidential-actions/executive-orders/feed/ |
| URL (home) | https://www.whitehouse.gov/presidential-actions/executive-orders/ |
| Registered | 2026-08-06 |
| Registry notes | Registered 2026-08-06 alongside whitehouse-presidential-actions (operator decision: two entries). NOT a subset of the parent feed, which is why both are registered: each caps at 30 items, and the parent's slots are consumed by proclamations and memoranda, so executive orders fall out of its window far sooner. Measured 2026-08-06 — parent feed spans 2026-06-25 to 08-06 (~6 weeks); this one spans 2026-03-06 to 08-06 (~5 months), and 24 of its 30 orders are absent from the parent. Probed 2026-08-06: HTTP 200, application/rss+xml, 668,654 bytes, verdict feed-ok, 30 items, 30/30 with pubDate and guid. Gate-3 content evaluation: identical shape to the parent feed — <description> is a teaser, so full mode is required; the sample article extracted at 8,940 characters. Duplication is real and intended: where the two feeds carry the same order the link URL is identical (verified 6/6 on the overlap), so report.corroborate merges them into one listing marked corroborated, and no new dedup code was needed. Editorial register: attributed, per GUIDE §2 (operator, 2026-08-06). |

## How we ingest it

| Term | Description |
|---|---|
| Channel | RSS feed |
| Method | Polls the executive-orders RSS feed via AgencyClient, then fetches each new item's page for the full order text (mode full); overlaps whitehouse-presidential-actions by design — shared items carry identical link URLs and merge through the standing corroboration rule. |
| Adapter | presidential-actions |
| Poll cadence | about every 60 minutes while the collector runs |
| Request budget | the agency class: at most 3,000 requests per day shared across every agency web source, counted from the fetch log (failed requests count too) |
| Politeness | robots.txt is honored as observed — including each host's crawl-delay, exactly — and every request identifies itself as fapd/0.1 (Free Agentic Publication Digester; +https://fapd.info/bot.html; contact: hustleyourcity@gmail.com); a refusal is recorded, never evaded |
| Capture and hash | captured raw content is hashed (SHA-256) into the day's committed provenance manifest, hash-chained day to day (PROVENANCE.md) |

## Ingestion health

**delivering** — 1 item(s) in the last 14 days; most recent 2026-12-23; 0 of 1323 request(s) to www.whitehouse.gov returned no content.

This label has held since 2026-12-23T23:45:17Z (UTC) and was last re-checked 2026-12-27T04:50:42Z (UTC).

Counts are of our own requests, retries included. A 4xx or 5xx is the server declining to return content — that may be load, maintenance, on-demand generation, or a limit the publisher sets, and we cannot tell which from outside. Nothing here is a measurement of the publisher.

## Ingestion statistics

These figures describe this project's ingestion of this source — items we recorded and requests we made — and nothing else. They are not a measurement of the publisher.

### Last 24 hours

Last 24 hours: 100 request(s) (100 answered, 0 returned no content) · no items ingested

### Last 14 days

| Measure | Value |
|---|---|
| Items ingested | 1 in 14 days (0.07 per day) · most recent 2026-12-23 |
| Content length | 14,638 characters average, 14,638 median (shortest 14,638, longest 14,638) |
| Delivery mode | full — full article text, fetched from the item's own page |
| Our requests to www.whitehouse.gov | 1,323 request(s) · 1,323 answered · 0 declined (4xx) · 0 server declined (5xx) · 0 no response — 0.0% returned no content |

last answered request 2026-12-27T05:00:18.914+00:00 UTC; this host serves 4 registered sources, so these figures are host-wide.

1 item(s) in the last 14 days; most recent 2026-12-23; 0 of 1323 request(s) to www.whitehouse.gov returned no content.

### All time

- **Our requests to www.whitehouse.gov, all time (since 2026-08-06):** 11,829 request(s) · 11,812 answered · 17 returned no content

This host serves 4 registered sources, so these figures are host-wide.

Request counts begin 2026-07-30, the day this service went into production; earlier development-machine traffic is excluded. Counts before 2026-08-03 include unmarked source-probe traffic; probes are labeled and excluded thereafter. Robots.txt checks, about one a day per host, are left out of these figures and of every health label: they fetch no publication, so a source's health rests on the requests that fetch its publications. They are still logged and counted against our request budget.

### Last 30 days, day by day

Each day runs midnight to midnight on Eastern time (Washington, D.C.), the publication day the digests use; the stored request stamps remain UTC.

| Day | Items ingested | Requests to www.whitehouse.gov (host-wide) | Mean response time (ms) |
|---|---|---|---|
| 2026-11-28 | 0 | 100 | 76 |
| 2026-11-29 | 0 | 100 | 70 |
| 2026-11-30 | 0 | 102 | 80 |
| 2026-12-01 | 0 | 100 | 93 |
| 2026-12-02 | 0 | 96 | 83 |
| 2026-12-03 | 0 | 105 | 77 |
| 2026-12-04 | 1 | 103 | 77 |
| 2026-12-05 | 0 | 100 | 66 |
| 2026-12-06 | 0 | 96 | 76 |
| 2026-12-07 | 0 | 100 | 82 |
| 2026-12-08 | 0 | 100 | 78 |
| 2026-12-09 | 1 | 102 | 99 |
| 2026-12-10 | 1 | 103 | 89 |
| 2026-12-11 | 2 | 113 | 71 |
| 2026-12-12 | 0 | 100 | 68 |
| 2026-12-13 | 0 | 100 | 70 |
| 2026-12-14 | 0 | 100 | 90 |
| 2026-12-15 | 0 | 102 | 72 |
| 2026-12-16 | 0 | 100 | 84 |
| 2026-12-17 | 0 | 100 | 82 |
| 2026-12-18 | 0 | 100 | 89 |
| 2026-12-19 | 0 | 100 | 71 |
| 2026-12-20 | 0 | 108 | 69 |
| 2026-12-21 | 0 | 97 | 78 |
| 2026-12-22 | 0 | 100 | 78 |
| 2026-12-23 | 1 | 108 | 66 |
| 2026-12-24 | 0 | 100 | 68 |
| 2026-12-25 | 0 | 104 | 67 |
| 2026-12-26 | 0 | 100 | 73 |
| 2026-12-27 | 0 | 4 | 132 |

## Our ingestion assessment

**Model-written ingestion assessment**

We ingest the executive-orders RSS feed of whitehouse.gov's presidential actions, registered separately from the parent presidential-actions feed. Feed descriptions are teasers, so we fetch each item's page and store the full order text, which in the current measurement averages 10,082 characters, with a median of 9,092 and a range of 6,517 to 14,638. Over the 14-day window we recorded 3 items, a rate of 0.21 per day. The most recent item is dated 2026-12-23, one day before this assessment. Health is reported as delivering. Of 1,332 requests to www.whitehouse.gov, all were answered and none returned no content. Our 2026-08-06 measurement recorded that this feed reaches about five months back and that 24 of its 30 orders are absent from the parent feed. Orders present in both feeds carry identical link URLs and merge through corroboration. The registry notes do not record a delivery incident. Since the previous assessment, the most recent item date moved from 2026-12-11 to 2026-12-23, the window count fell from 4 to 3 items, the average length rose from 8,652 to 10,082 characters, and health moved from quiet to delivering.

_Model-written assessment of our own ingestion, generated 2026-12-24 by haiku, prompt version 1, trigger: health-change. It restates our measured figures and is not official-record content._
