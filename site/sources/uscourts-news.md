<!-- Markdown twin of https://fapd.info/sources/uscourts-news.html · Free Agentic Publication Digester -->
> This is the Markdown form of https://fapd.info/sources/uscourts-news.html. Content is licensed CC BY 4.0
> (credit "FAPD — Free Agentic Publication Digester"); quoted official government
> text is public domain. For factual claims, cite the official source each item
> links to. Canonical source: `sources/registry.yaml (id: uscourts-news)` in https://github.com/davidkarnowski/free-agentic-publication-digester.

# U.S. Courts News

active · ingestion health: quiet · Judicial · Tier 2 · RSS feed · Administrative Office of the U.S. Courts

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

**quiet** — Most recent item 2026-11-02, 43 days ago (quiet past 7 days).

This label has held since 2026-11-10T05:21:28Z (UTC) and was last re-checked 2026-12-15T04:55:48Z (UTC).

Counts are of our own requests, retries included. A 4xx or 5xx is the server declining to return content — that may be load, maintenance, on-demand generation, or a limit the publisher sets, and we cannot tell which from outside. Nothing here is a measurement of the publisher.

## Ingestion statistics

These figures describe this project's ingestion of this source — items we recorded and requests we made — and nothing else. They are not a measurement of the publisher.

### Last 24 hours

Last 24 hours: 25 request(s) (25 answered, 0 returned no content) · no items ingested

### Last 14 days

| Measure | Value |
|---|---|
| Items ingested | none in the last 14 days — most recent 2026-11-02 |
| Our requests to news.uscourts.gov | 330 request(s) · 330 answered · 0 declined (4xx) · 0 server declined (5xx) · 0 no response — 0.0% returned no content |

last answered request 2026-12-15T05:00:16.556+00:00 UTC.

Most recent item 2026-11-02, 43 days ago (quiet past 7 days).

### All time

- **Our requests to news.uscourts.gov, all time (since 2026-07-30):** 3,620 request(s) · 3,620 answered · 0 returned no content

Request counts begin 2026-07-30, the day this service went into production; earlier development-machine traffic is excluded. Counts before 2026-08-03 include unmarked source-probe traffic; probes are labeled and excluded thereafter. Robots.txt checks, about one a day per host, are left out of these figures and of every health label: they fetch no publication, so a source's health rests on the requests that fetch its publications. They are still logged and counted against our request budget.

### Last 30 days, day by day

Each day runs midnight to midnight on Eastern time (Washington, D.C.), the publication day the digests use; the stored request stamps remain UTC.

| Day | Items ingested | Requests to news.uscourts.gov | Mean response time (ms) |
|---|---|---|---|
| 2026-11-16 | 0 | 26 | 350 |
| 2026-11-17 | 0 | 25 | 360 |
| 2026-11-18 | 0 | 24 | 545 |
| 2026-11-19 | 0 | 25 | 668 |
| 2026-11-20 | 0 | 25 | 422 |
| 2026-11-21 | 0 | 25 | 515 |
| 2026-11-22 | 0 | 25 | 375 |
| 2026-11-23 | 0 | 25 | 378 |
| 2026-11-24 | 0 | 25 | 350 |
| 2026-11-25 | 0 | 26 | 448 |
| 2026-11-26 | 0 | 24 | 422 |
| 2026-11-27 | 0 | 25 | 507 |
| 2026-11-28 | 0 | 25 | 280 |
| 2026-11-29 | 0 | 25 | 288 |
| 2026-11-30 | 0 | 25 | 500 |
| 2026-12-01 | 0 | 26 | 464 |
| 2026-12-02 | 0 | 25 | 700 |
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
| 2026-12-15 | 0 | 1 | 1150 |

## Our ingestion assessment

**Model-written ingestion assessment**

We ingest U.S. Courts News from the Judiciary News feed at news.uscourts.gov/feed, activated 2026-07-28. The registry notes record that an earlier probe of the uscourts.gov index returned HTTP 404, attributed to the site having moved, and that the documented feed was verified at its new host. In the 14-day window we measured no items, so no item lengths or delivery mode are recorded for this window. The most recent item is dated 2026-11-02, 40 days before this assessment. Our daily view shows no items from 2026-12-06 through 2026-12-12. Of 330 requests to news.uscourts.gov, all 330 returned content, with no client, server, or no-response errors. Health reads quiet, as it did in the previous assessment. Since the previous assessment, the window count has fallen from one item to none. The 2026-11-02 item, which measured 19,496 characters at that time, has left the window, and the request count has moved from 333 to 330.

_Model-written assessment of our own ingestion, generated 2026-12-12 by haiku, prompt version 1, trigger: age-30d. It restates our measured figures and is not official-record content._
