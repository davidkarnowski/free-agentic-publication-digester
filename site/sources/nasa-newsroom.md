<!-- Markdown twin of https://fapd.info/sources/nasa-newsroom.html · Free Agentic Publication Digester -->
> This is the Markdown form of https://fapd.info/sources/nasa-newsroom.html. Content is licensed CC BY 4.0
> (credit "FAPD — Free Agentic Publication Digester"); quoted official government
> text is public domain. For factual claims, cite the official source each item
> links to. Canonical source: `sources/registry.yaml (id: nasa-newsroom)` in https://github.com/davidkarnowski/free-agentic-publication-digester.

# NASA News Releases

active · ingestion health: delivering · Executive · Tier 1 · RSS feed · Independent agency

Official site: https://www.nasa.gov/news/ · All sources: [sources.md](../sources.md)

## What this source is

NASA conducts the civil space program and aeronautics research. This RSS feed carries the agency's breaking-news releases — missions, launches, crew activities, and research announcements — as teaser descriptions (10 most recent items, ~300 characters each; article pages extract at ~9,000 characters).

**Model-written orientation**

NASA releases breaking news about space missions, launches, crew activities, and aeronautics research through its official news-release feed.

The National Aeronautics and Space Administration (NASA) is an independent federal agency responsible for the civilian space program of the United States. Established in 1958, NASA conducts human spaceflight operations including the International Space Station; operates robotic missions throughout the solar system and beyond; pursues Earth observation and climate science research from space; conducts aeronautical research and development; and manages research centers and testing facilities across the country. The agency employs scientists, engineers, and support staff at ten major field centers and numerous smaller facilities.

NASA's breaking-news RSS feed serves as the agency's official channel for announcing significant developments to the public and media. The feed covers human spaceflight milestones such as crew launches and returns, activities aboard the International Space Station, and astronaut achievements in orbit. It includes announcements of robotic-mission accomplishments—planetary landings, orbital insertions, data transmissions from deep-space probes, and discoveries from ongoing missions throughout the solar system. Scientific announcements communicate findings from NASA's research programs in Earth science, heliophysics, planetary science, and astrophysics. The feed also carries administrative announcements affecting agency operations, workforce, or strategic direction.

Each feed item provides a brief summary with links to the full press release on NASA's website. Article pages provide detailed background, scientific context, high-resolution imagery, and often supplementary resources such as video or data links. The feed represents NASA's intended disclosure channel for significant news and is updated as events occur throughout the year. Readers of this digest will encounter a cross-section of NASA's activities spanning human spaceflight, robotic exploration, scientific research, and facility operations. Content reflects the agency's dual role as both an operational spaceflight organization and a scientific research institution conducting basic research in space and aeronautics.

_Model-written orientation, generated 2026-08-06 by haiku, prompt version 1. It may draw on general knowledge of public institutions and is not official-record content._

## Identity and registry record

| Field | Value |
|---|---|
| Registry id | `nasa-newsroom` |
| Agency / parent organization | Independent agency |
| Branch | executive |
| Type | RSS feed |
| Status | active |
| Tier | 1 |
| URL (feed) | https://www.nasa.gov/rss/dyn/breaking_news.rss |
| URL (home) | https://www.nasa.gov/news/ |
| Registered | 2026-07-26 |
| Registry notes | Probed 2026-07-26: RSS verified end-to-end — 10 items, avg description 313 chars, sample article extracted (9439 chars text). |

## How we ingest it

| Term | Description |
|---|---|
| Channel | RSS feed |
| Method | Would poll the breaking-news RSS feed daily for new items. |
| Poll cadence | about every 60 minutes while the collector runs |
| Request budget | the agency class: at most 3,000 requests per day shared across every agency web source, counted from the fetch log (failed requests count too) |
| Politeness | robots.txt is honored as observed — including each host's crawl-delay, exactly — and every request identifies itself as fapd/0.1 (Free Agentic Publication Digester; +https://fapd.info/bot.html; contact: hustleyourcity@gmail.com); a refusal is recorded, never evaded |
| Capture and hash | captured raw content is hashed (SHA-256) into the day's committed provenance manifest, hash-chained day to day (PROVENANCE.md) |

## Ingestion health

**delivering** — 149 item(s) in the last 14 days; most recent 2026-12-11; 0 of 418 request(s) to www.nasa.gov returned no content.

This label has held since 2026-08-03T18:46:01Z (UTC) and was last re-checked 2026-12-12T04:49:54Z (UTC).

Counts are of our own requests, retries included. A 4xx or 5xx is the server declining to return content — that may be load, maintenance, on-demand generation, or a limit the publisher sets, and we cannot tell which from outside. Nothing here is a measurement of the publisher.

## Ingestion statistics

These figures describe this project's ingestion of this source — items we recorded and requests we made — and nothing else. They are not a measurement of the publisher.

### Last 24 hours

Last 24 hours: 88 request(s) (88 answered, 0 returned no content) · 63 item(s) ingested

### Last 14 days

| Measure | Value |
|---|---|
| Items ingested | 149 in 14 days (10.64 per day) · most recent 2026-12-11 |
| Content length | 11,473 characters average, 10,883 median (shortest 7,085, longest 28,980) |
| Delivery mode | full — full article text, fetched from the item's own page |
| Our requests to www.nasa.gov | 418 request(s) · 418 answered · 0 declined (4xx) · 0 server declined (5xx) · 0 no response — 0.0% returned no content |

last answered request 2026-12-12T05:00:15.582+00:00 UTC.

149 item(s) in the last 14 days; most recent 2026-12-11; 0 of 418 request(s) to www.nasa.gov returned no content.

### All time

- **Our requests to www.nasa.gov, all time (since 2026-07-30):** 3,997 request(s) · 3,977 answered · 20 returned no content

Request counts begin 2026-07-30, the day this service went into production; earlier development-machine traffic is excluded. Counts before 2026-08-03 include unmarked source-probe traffic; probes are labeled and excluded thereafter. Robots.txt checks, about one a day per host, are left out of these figures and of every health label: they fetch no publication, so a source's health rests on the requests that fetch its publications. They are still logged and counted against our request budget.

### Last 30 days, day by day

Each day runs midnight to midnight on Eastern time (Washington, D.C.), the publication day the digests use; the stored request stamps remain UTC.

| Day | Items ingested | Requests to www.nasa.gov | Mean response time (ms) |
|---|---|---|---|
| 2026-11-13 | 4 | 28 | 122 |
| 2026-11-14 | 0 | 25 | 148 |
| 2026-11-15 | 0 | 25 | 103 |
| 2026-11-16 | 8 | 29 | 112 |
| 2026-11-17 | 11 | 30 | 94 |
| 2026-11-18 | 9 | 29 | 143 |
| 2026-11-19 | 7 | 29 | 130 |
| 2026-11-20 | 6 | 28 | 139 |
| 2026-11-21 | 1 | 25 | 130 |
| 2026-11-22 | 2 | 26 | 101 |
| 2026-11-23 | 7 | 31 | 111 |
| 2026-11-24 | 10 | 28 | 87 |
| 2026-11-25 | 7 | 29 | 114 |
| 2026-11-26 | 2 | 25 | 111 |
| 2026-11-27 | 4 | 26 | 100 |
| 2026-11-28 | 1 | 25 | 84 |
| 2026-11-29 | 2 | 26 | 79 |
| 2026-11-30 | 3 | 25 | 91 |
| 2026-12-01 | 5 | 27 | 124 |
| 2026-12-02 | 6 | 28 | 103 |
| 2026-12-03 | 9 | 29 | 110 |
| 2026-12-04 | 6 | 28 | 110 |
| 2026-12-05 | 1 | 25 | 108 |
| 2026-12-06 | 1 | 25 | 100 |
| 2026-12-07 | 14 | 28 | 122 |
| 2026-12-08 | 18 | 29 | 109 |
| 2026-12-09 | 15 | 30 | 98 |
| 2026-12-10 | 6 | 29 | 132 |
| 2026-12-11 | 63 | 88 | 60 |
| 2026-12-12 | 0 | 1 | 115 |

## Our ingestion assessment

**Model-written ingestion assessment**

We ingest the NASA News Releases RSS feed in full mode, fetching each item's page for article text; the feed descriptions are teasers of about 300 characters. Over the 14-day window we recorded 63 items at 4.5 per day, down from 78 items at 5.57 per day in the prior assessment. Article text averaged 10,370 characters (median 10,243, range 7,085 to 16,499), compared with 10,974 characters in the prior assessment. The most recent item is dated 2026-12-05, compared with 2026-11-04. Of 353 requests to www.nasa.gov, 352 returned content and one returned no content (0.3 percent). The prior assessment recorded 369 requests with no errors. Daily counts across the seven displayed days were 3, 5, 6, 9, 6, 1 and 0, from 2026-11-30 through 2026-12-06. In the 01:00 hour, one or two items were recorded on each of the first five displayed days.

_Model-written assessment of our own ingestion, generated 2026-12-06 by haiku, prompt version 1, trigger: age-30d. It restates our measured figures and is not official-record content._
