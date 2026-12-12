<!-- Markdown twin of https://fapd.info/sources/defense-newsroom.html · Free Agentic Publication Digester -->
> This is the Markdown form of https://fapd.info/sources/defense-newsroom.html. Content is licensed CC BY 4.0
> (credit "FAPD — Free Agentic Publication Digester"); quoted official government
> text is public domain. For factual claims, cite the official source each item
> links to. Canonical source: `sources/registry.yaml (id: defense-newsroom)` in https://github.com/davidkarnowski/free-agentic-publication-digester.

# Defense News Releases

active · ingestion health: delivering · Executive · Tier 1 · RSS feed · Department of Defense

Official site: https://www.defense.gov/News/ · All sources: [sources.md](../sources.md)

## What this source is

The Department of Defense directs the armed forces and military policy. This RSS feed carries its news releases and stories — operations, contracts, and personnel announcements — as title-only items (10 most recent; no description text), with full text only on article pages that block automated clients.

**Model-written orientation**

The Department of Defense publishes news releases on military operations, personnel, defense contracts, and military policy through an RSS feed, serving as the official channel for defense announcements.

The Department of Defense directs the armed forces and formulates military policy for the United States. The Defense Department's news-release channel serves as an official source for the public and press on matters within its purview: military operations, deployment announcements, defense contracts and procurement, personnel actions, strategic policy guidance, military technology development, and readiness assessments.

The department's organizational structure includes the Office of the Secretary of Defense, the Joint Chiefs of Staff, and the combatant commands—geographic and functional commands responsible for military operations in their areas. The news channel carries announcements from across these components, including statements on military exercises, equipment deployments, personnel appointments, contract awards to defense contractors, and policy announcements addressing military readiness or strategic matters.

Readers will encounter announcements on military operations and exercises, statements on military personnel (retirements of senior officers, promotions), contract awards and defense procurement decisions, technology and weapons development milestones, international military cooperation and joint exercises, and responses to developments requiring military comment. Releases typically include attribution to the specific component issuing the statement.

The news feed carries approximately ten most recent releases, updated regularly as new announcements are published. Titles and publication metadata are available through the feed, with full article text available on the department's website. Releases are published on a rolling basis, with volume varying based on operational tempo and policy priorities. During periods of active military operations or strategic transitions, the department may issue multiple releases per business day.

_Model-written orientation, generated 2026-08-04 by haiku, prompt version 1. It may draw on general knowledge of public institutions and is not official-record content._

## Identity and registry record

| Field | Value |
|---|---|
| Registry id | `defense-newsroom` |
| Agency / parent organization | Department of Defense |
| Branch | executive |
| Type | RSS feed |
| Status | active |
| Tier | 1 |
| URL (feed) | https://www.defense.gov/DesktopModules/ArticleCS/RSS.ashx?ContentType=1&Site=945&max=10 |
| URL (home) | https://www.defense.gov/News/ |
| Registered | 2026-07-26 |
| Registry notes | Probed 2026-07-26: RSS verified — 10 items with GUIDs and dates, avg description 0 chars (title-only); sample article fetch returned HTTP 403: feed accessible; article pages blocked to identified clients — feed-only ingestion candidate. Feed item links resolve to www.war.gov. |

## How we ingest it

| Term | Description |
|---|---|
| Channel | RSS feed |
| Method | Would poll the news-release RSS feed daily for new items. |
| Adapter | rss-feed-only |
| Poll cadence | about every 60 minutes while the collector runs |
| Request budget | the agency class: at most 3,000 requests per day shared across every agency web source, counted from the fetch log (failed requests count too) |
| Politeness | robots.txt is honored as observed — including each host's crawl-delay, exactly — and every request identifies itself as fapd/0.1 (Free Agentic Publication Digester; +https://fapd.info/bot.html; contact: hustleyourcity@gmail.com); a refusal is recorded, never evaded |
| Capture and hash | captured raw content is hashed (SHA-256) into the day's committed provenance manifest, hash-chained day to day (PROVENANCE.md) |

## Ingestion health

**delivering** — 27 item(s) in the last 14 days; most recent 2026-12-11; 0 of 330 request(s) to www.defense.gov returned no content.

This label has held since 2026-08-11T18:00:02Z (UTC) and was last re-checked 2026-12-12T04:49:54Z (UTC).

Counts are of our own requests, retries included. A 4xx or 5xx is the server declining to return content — that may be load, maintenance, on-demand generation, or a limit the publisher sets, and we cannot tell which from outside. Nothing here is a measurement of the publisher.

## Ingestion statistics

These figures describe this project's ingestion of this source — items we recorded and requests we made — and nothing else. They are not a measurement of the publisher.

### Last 24 hours

Last 24 hours: 27 request(s) (27 answered, 0 returned no content) · 2 item(s) ingested

### Last 14 days

| Measure | Value |
|---|---|
| Items ingested | 27 in 14 days (1.93 per day) · most recent 2026-12-11 |
| Content length | 267 characters average, 270 median (shortest 166, longest 348) |
| Delivery mode | feed-only — the feed's own summary — the source publishes no more than this through this channel |
| Our requests to www.defense.gov | 330 request(s) · 330 answered · 0 declined (4xx) · 0 server declined (5xx) · 0 no response — 0.0% returned no content |

last answered request 2026-12-12T05:00:15.668+00:00 UTC.

27 item(s) in the last 14 days; most recent 2026-12-11; 0 of 330 request(s) to www.defense.gov returned no content.

### All time

- **Our requests to www.defense.gov, all time (since 2026-07-30):** 3,546 request(s) · 3,535 answered · 11 returned no content

Request counts begin 2026-07-30, the day this service went into production; earlier development-machine traffic is excluded. Counts before 2026-08-03 include unmarked source-probe traffic; probes are labeled and excluded thereafter. Robots.txt checks, about one a day per host, are left out of these figures and of every health label: they fetch no publication, so a source's health rests on the requests that fetch its publications. They are still logged and counted against our request budget.

### Last 30 days, day by day

Each day runs midnight to midnight on Eastern time (Washington, D.C.), the publication day the digests use; the stored request stamps remain UTC.

| Day | Items ingested | Requests to www.defense.gov | Mean response time (ms) |
|---|---|---|---|
| 2026-11-13 | 3 | 26 | 555 |
| 2026-11-14 | 0 | 26 | 351 |
| 2026-11-15 | 0 | 25 | 373 |
| 2026-11-16 | 3 | 25 | 333 |
| 2026-11-17 | 3 | 24 | 466 |
| 2026-11-18 | 3 | 24 | 409 |
| 2026-11-19 | 3 | 25 | 433 |
| 2026-11-20 | 4 | 25 | 392 |
| 2026-11-21 | 0 | 25 | 345 |
| 2026-11-22 | 0 | 24 | 317 |
| 2026-11-23 | 3 | 26 | 295 |
| 2026-11-24 | 2 | 25 | 220 |
| 2026-11-25 | 3 | 26 | 323 |
| 2026-11-26 | 1 | 25 | 326 |
| 2026-11-27 | 0 | 25 | 419 |
| 2026-11-28 | 0 | 24 | 216 |
| 2026-11-29 | 0 | 25 | 229 |
| 2026-11-30 | 3 | 25 | 248 |
| 2026-12-01 | 2 | 26 | 256 |
| 2026-12-02 | 3 | 25 | 359 |
| 2026-12-03 | 3 | 25 | 316 |
| 2026-12-04 | 2 | 25 | 344 |
| 2026-12-05 | 1 | 25 | 374 |
| 2026-12-06 | 0 | 25 | 334 |
| 2026-12-07 | 2 | 25 | 397 |
| 2026-12-08 | 3 | 25 | 353 |
| 2026-12-09 | 3 | 25 | 335 |
| 2026-12-10 | 3 | 26 | 370 |
| 2026-12-11 | 2 | 27 | 354 |
| 2026-12-12 | 0 | 1 | 556 |

## Our ingestion assessment

**Model-written ingestion assessment**

We ingest Defense News Releases in feed-only mode. We poll the RSS feed daily and retain the item summaries, because a sample article request at probe returned HTTP 403 to our identified client. The registry describes the feed items as title-only. Measured summaries average 267 characters (median 270, range 166 to 348). Over the 14-day window we recorded 27 items, or 1.93 per day, the most recent dated 2026-12-11. Daily counts from 2026-12-07 through 2026-12-11 were 2, 3, 3, 3, and 2, with the 2026-12-08 through 2026-12-10 days carrying a high-active status. Of 330 requests to www.defense.gov, all 330 returned content. Health reads delivering. Since the previous assessment, the window count has risen from 24 to 27 items, the rate has risen from 1.71 to 1.93 per day, the most recent date has moved from 2026-11-10 to 2026-12-11, the average summary length has fallen from 289 to 267 characters, and the request count has moved from 332 to 330. In the previous window one request returned no content, and in this window none did.

_Model-written assessment of our own ingestion, generated 2026-12-12 by haiku, prompt version 1, trigger: age-30d. It restates our measured figures and is not official-record content._
