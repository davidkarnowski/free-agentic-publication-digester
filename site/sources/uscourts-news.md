<!-- Markdown twin of https://fapd.info/sources/uscourts-news.html · Free Agentic Publication Digester -->
> This is the Markdown form of https://fapd.info/sources/uscourts-news.html. Content is licensed CC BY 4.0
> (credit "FAPD — Free Agentic Publication Digester"); quoted official government
> text is public domain. For factual claims, cite the official source each item
> links to. Canonical source: `sources/registry.yaml (id: uscourts-news)` in https://github.com/davidkarnowski/free-agentic-publication-digester.

# U.S. Courts News

active · ingestion health: delivering · Judicial · Tier 2 · RSS feed · Administrative Office of the U.S. Courts

Official site: https://www.uscourts.gov/data-news/judiciary-news · All sources: [sources.md](../sources.md)

## What this source is

The Administrative Office of the U.S. Courts supports the federal judiciary's administration. Its news index on uscourts.gov carries articles on judiciary operations, rulemaking, and Judicial Conference actions, typically a few items per week.

**Model-written orientation**

The Administrative Office of the U.S. Courts publishes news about federal judiciary operations, rulemaking, and governance decisions.

The United States federal judiciary operates through a complex administrative structure that supports the federal courts and judges across the country. The Administrative Office of the U.S. Courts (AO), a statutory agency created to provide administrative support to the federal judiciary, maintains a public news feed about the operations and governance of the federal court system.

The AO coordinates administrative services that enable the federal courts to function, including budget and financial management, personnel administration, procurement, and information systems support. As the administrative center of the judiciary, the AO publishes announcements and information about how the federal court system operates.

The news feed covers several categories of information. One category includes announcements from the Judicial Conference of the United States, the policy-making body of the federal judiciary. Another includes information about rulemaking—the process by which rules governing federal court procedures are developed and amended. The AO also publishes updates on administrative initiatives, personnel matters affecting the judiciary, statistics and reports about court operations, and other announcements related to how the federal court system functions.

The feed typically produces a few items per week. Items in this digest come from the AO's official news feed and reflect the AO's own publications about judiciary administration. The feed focuses on the machinery of the courts—how they operate and are governed—rather than individual cases or court decisions.

This source is valuable for readers interested in understanding how the federal court system is administered, how procedural rules are developed, and major governance decisions affecting the judiciary as an institution. The source covers an area of federal activity that the pipeline does not otherwise include.

_Model-written orientation, generated 2026-08-05 by haiku, prompt version 1. It may draw on general knowledge of public institutions and is not official-record content._

## Identity and registry record

| Field | Value |
|---|---|
| Registry id | `uscourts-news` |
| Agency / parent organization | Administrative Office of the U.S. Courts |
| Branch | judicial |
| Type | RSS feed |
| Status | active |
| Tier | 2 |
| URL (feed) | http://news.uscourts.gov/feed |
| URL (home) | https://www.uscourts.gov/data-news/judiciary-news |
| Registered | 2026-07-26 |
| Registry notes | Probed 2026-07-26: HTTP 404 — the site had moved, not blocked. Re-probed 2026-07-28 at the documented feed (news.uscourts.gov/feed, from uscourts.gov's official RSS page): verified end-to-end — 10 items, ~174-char descriptions, sample article extracted from the relocated index host. Covers AO announcements, Judicial Conference actions, and rulemaking — judiciary administration previously uncovered. Content evaluation: a few items/week; 10-item depth ample. Activated 2026-07-28. |

## How we ingest it

| Term | Description |
|---|---|
| Channel | RSS feed |
| Method | Polls the documented Judiciary News RSS feed via AgencyClient. |
| Poll cadence | about every 60 minutes while the collector runs |
| Request budget | the agency class: at most 3,000 requests per day shared across every agency web source, counted from the fetch log (failed requests count too) |
| Politeness | robots.txt is honored as observed — including each host's crawl-delay, exactly — and every request identifies itself as fapd/0.1 (Free Agentic Publication Digester; +https://fapd.info/bot.html; contact: hustleyourcity@gmail.com); a refusal is recorded, never evaded |
| Capture and hash | captured raw content is hashed (SHA-256) into the day's committed provenance manifest, hash-chained day to day (PROVENANCE.md) |

## Ingestion health

**delivering** — 1 item(s) in the last 14 days; most recent 2026-12-31; 0 of 329 request(s) to news.uscourts.gov returned no content.

This label has held since 2026-12-31T23:43:39Z (UTC) and was last re-checked 2027-01-01T04:46:49Z (UTC).

Counts are of our own requests, retries included. A 4xx or 5xx is the server declining to return content — that may be load, maintenance, on-demand generation, or a limit the publisher sets, and we cannot tell which from outside. Nothing here is a measurement of the publisher.

## Ingestion statistics

These figures describe this project's ingestion of this source — items we recorded and requests we made — and nothing else. They are not a measurement of the publisher.

### Last 24 hours

Last 24 hours: 25 request(s) (25 answered, 0 returned no content) · 1 item(s) ingested

### Last 14 days

| Measure | Value |
|---|---|
| Items ingested | 1 in 14 days (0.07 per day) · most recent 2026-12-31 |
| Content length | 17,154 characters average, 17,154 median (shortest 17,154, longest 17,154) |
| Delivery mode | full — full article text, fetched from the item's own page |
| Our requests to news.uscourts.gov | 329 request(s) · 329 answered · 0 declined (4xx) · 0 server declined (5xx) · 0 no response — 0.0% returned no content |

last answered request 2027-01-01T05:00:20.116+00:00 UTC.

1 item(s) in the last 14 days; most recent 2026-12-31; 0 of 329 request(s) to news.uscourts.gov returned no content.

### All time

- **Our requests to news.uscourts.gov, all time (since 2026-07-30):** 4,048 request(s) · 4,048 answered · 0 returned no content

Request counts begin 2026-07-30, the day this service went into production; earlier development-machine traffic is excluded. Counts before 2026-08-03 include unmarked source-probe traffic; probes are labeled and excluded thereafter. Robots.txt checks, about one a day per host, are left out of these figures and of every health label: they fetch no publication, so a source's health rests on the requests that fetch its publications. They are still logged and counted against our request budget.

### Last 30 days, day by day

Each day runs midnight to midnight on Eastern time (Washington, D.C.), the publication day the digests use; the stored request stamps remain UTC.

| Day | Items ingested | Requests to news.uscourts.gov | Mean response time (ms) |
|---|---|---|---|
| 2026-12-03 | 0 | 25 | 423 |
| 2026-12-04 | 0 | 25 | 452 |
| 2026-12-05 | 0 | 25 | 421 |
| 2026-12-06 | 0 | 25 | 390 |
| 2026-12-07 | 0 | 25 | 512 |
| 2026-12-08 | 0 | 25 | 590 |
| 2026-12-09 | 0 | 25 | 439 |
| 2026-12-10 | 0 | 26 | 473 |
| 2026-12-11 | 0 | 27 | 500 |
| 2026-12-12 | 0 | 24 | 473 |
| 2026-12-13 | 0 | 27 | 495 |
| 2026-12-14 | 0 | 25 | 433 |
| 2026-12-15 | 0 | 25 | 486 |
| 2026-12-16 | 0 | 25 | 939 |
| 2026-12-17 | 0 | 25 | 780 |
| 2026-12-18 | 0 | 25 | 447 |
| 2026-12-19 | 0 | 25 | 573 |
| 2026-12-20 | 0 | 28 | 478 |
| 2026-12-21 | 0 | 24 | 420 |
| 2026-12-22 | 0 | 25 | 534 |
| 2026-12-23 | 0 | 25 | 761 |
| 2026-12-24 | 0 | 26 | 299 |
| 2026-12-25 | 0 | 25 | 304 |
| 2026-12-26 | 0 | 25 | 441 |
| 2026-12-27 | 0 | 24 | 352 |
| 2026-12-28 | 0 | 26 | 416 |
| 2026-12-29 | 0 | 25 | 425 |
| 2026-12-30 | 0 | 25 | 465 |
| 2026-12-31 | 1 | 25 | 383 |
| 2027-01-01 | 0 | 1 | 373 |

## Our ingestion assessment

**Model-written ingestion assessment**

We ingest U.S. Courts News from the Judiciary News feed at news.uscourts.gov/feed, activated on 2026-07-28, and fetch each new article's full text from its own page. The registry notes record that an earlier probe of the uscourts.gov index returned HTTP 404, and that the documented feed was later verified at news.uscourts.gov. In the current 14-day window we recorded one item, dated 2026-12-31 and measuring 17,154 characters, a rate of 0.07 per day. Health reads delivering. Of 329 requests to news.uscourts.gov, all were answered, with no client errors, server errors, or no-response results. Compared with the previous assessment dated 2026-12-12, which recorded no items in its window and a most recent item dated 2026-11-02, the window count has risen from zero to one, the most recent date has advanced to 2026-12-31, health has moved from quiet to delivering, and the request count has moved from 330 to 329, all answered. The registry notes record no delivery incident.

_Model-written assessment of our own ingestion, generated 2027-01-01 by haiku, prompt version 1, trigger: health-change. It restates our measured figures and is not official-record content._
