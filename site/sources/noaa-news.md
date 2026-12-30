<!-- Markdown twin of https://fapd.info/sources/noaa-news.html · Free Agentic Publication Digester -->
> This is the Markdown form of https://fapd.info/sources/noaa-news.html. Content is licensed CC BY 4.0
> (credit "FAPD — Free Agentic Publication Digester"); quoted official government
> text is public domain. For factual claims, cite the official source each item
> links to. Canonical source: `sources/registry.yaml (id: noaa-news)` in https://github.com/davidkarnowski/free-agentic-publication-digester.

# NOAA News Releases

active · ingestion health: delivering · Executive · Tier 2 · RSS feed · Department of Commerce

Official site: https://www.noaa.gov/news-releases · All sources: [sources.md](../sources.md)

## What this source is

The National Oceanic and Atmospheric Administration, within Commerce, runs the National Weather Service and ocean, climate, and fisheries programs. Its news-release index carries announcements on weather, climate data, fisheries rules, and research, typically several items per week.

**Model-written orientation**

The National Oceanic and Atmospheric Administration, part of the Department of Commerce, operates the National Weather Service and ocean, climate, and fisheries programs and publishes a news-release index with announcements on weather, climate data, fisheries rules, and research.

The National Oceanic and Atmospheric Administration (NOAA) is a federal scientific agency within the Department of Commerce responsible for understanding and predicting changes in the Earth's atmosphere, oceans, and climate, and for managing marine resources. NOAA's primary components include the National Weather Service, which provides weather forecasts and warnings to the public and aviation system; the National Centers for Environmental Prediction; the National Marine Fisheries Service, which manages commercial and recreational fishing; and research divisions focused on oceanography, atmospheric science, and climate. NOAA operates a nationwide network of weather offices, operates ocean observation systems, conducts marine research, and maintains environmental monitoring networks.

NOAA's news-release index serves as the agency's central channel for announcements about its scientific work and operational activities. Releases typically appear several times per week and cover a broad range of topics reflecting NOAA's wide portfolio. Announcements address significant weather events and forecasts, newly available climate and ocean data, fisheries regulations and catch limits, research findings about ocean conditions or atmospheric phenomena, updates to weather forecasting systems or technology, marine conservation actions, updates about fishery closures or openings, coastal hazard warnings, El Niño or La Niña conditions, and information about NOAA's environmental monitoring programs. The agency communicates with fishermen, weather-dependent industries, coastal communities, scientists, and the general public.

In the digest, NOAA announcements represent official scientific documentation from the federal government's primary civilian agency for environmental information. Readers encounter news about weather and climate conditions, new scientific data about oceans and atmosphere, fisheries management decisions, and updates to forecasting and monitoring systems. The releases provide direct access to authoritative federal information about environmental and weather conditions affecting the nation, fishing industries, and coastal areas.

_Model-written orientation, generated 2026-08-04 by haiku, prompt version 1. It may draw on general knowledge of public institutions and is not official-record content._

## Identity and registry record

| Field | Value |
|---|---|
| Registry id | `noaa-news` |
| Agency / parent organization | Department of Commerce |
| Branch | executive |
| Type | RSS feed |
| Status | active |
| Tier | 2 |
| URL (feed) | https://www.noaa.gov/rss.xml |
| URL (home) | https://www.noaa.gov/news-releases |
| Registered | 2026-07-26 |
| Registry notes | Probed 2026-07-26: HTTP 403 (WAF) on the /news-releases index. Re-probed 2026-07-28: the documented main feed (noaa.gov/rss.xml, per NOAA's own RSS docs page — a path distinct from the blocked one) is open: HTTP 200, 10 items with rich ~6,700-char descriptions. Sample article page returned 403 — same WAF as the index — so this is feed-only ingestion (adapter rss-feed-only), honestly disclosed per item; the long descriptions carry the substance. Component feed libraries (oceanservice, climate.gov, nhc.noaa.gov) remain tier-3 candidates. Activated 2026-07-28. |

## How we ingest it

| Term | Description |
|---|---|
| Channel | RSS feed |
| Method | Polls the documented main RSS feed via AgencyClient, feed metadata only (article pages 403 identified clients). |
| Adapter | rss-feed-only |
| Poll cadence | about every 60 minutes while the collector runs |
| Request budget | the agency class: at most 3,000 requests per day shared across every agency web source, counted from the fetch log (failed requests count too) |
| Politeness | robots.txt is honored as observed — including each host's crawl-delay, exactly — and every request identifies itself as fapd/0.1 (Free Agentic Publication Digester; +https://fapd.info/bot.html; contact: hustleyourcity@gmail.com); a refusal is recorded, never evaded |
| Capture and hash | captured raw content is hashed (SHA-256) into the day's committed provenance manifest, hash-chained day to day (PROVENANCE.md) |

## Ingestion health

**delivering** — 3 item(s) in the last 14 days; most recent 2026-12-29; 20 of 348 request(s) to www.noaa.gov returned no content.

This label has held since 2026-12-15T20:36:28Z (UTC) and was last re-checked 2026-12-30T04:49:43Z (UTC).

Counts are of our own requests, retries included. A 4xx or 5xx is the server declining to return content — that may be load, maintenance, on-demand generation, or a limit the publisher sets, and we cannot tell which from outside. Nothing here is a measurement of the publisher.

## Ingestion statistics

These figures describe this project's ingestion of this source — items we recorded and requests we made — and nothing else. They are not a measurement of the publisher.

### Last 24 hours

Last 24 hours: 26 request(s) (26 answered, 0 returned no content) · 1 item(s) ingested

### Last 14 days

| Measure | Value |
|---|---|
| Items ingested | 3 in 14 days (0.21 per day) · most recent 2026-12-29 |
| Content length | 2,042 characters average, 420 median (shortest 323, longest 5,382) |
| Delivery mode | feed-only — the feed's own summary — the source publishes no more than this through this channel |
| Our requests to www.noaa.gov | 348 request(s) · 328 answered · 0 declined (4xx) · 20 server declined (5xx) · 0 no response — 5.7% returned no content |

last answered request 2026-12-30T05:00:14.527+00:00 UTC.

3 item(s) in the last 14 days; most recent 2026-12-29; 20 of 348 request(s) to www.noaa.gov returned no content.

### All time

- **Our requests to www.noaa.gov, all time (since 2026-07-30):** 4,110 request(s) · 3,981 answered · 129 returned no content

Request counts begin 2026-07-30, the day this service went into production; earlier development-machine traffic is excluded. Counts before 2026-08-03 include unmarked source-probe traffic; probes are labeled and excluded thereafter. Robots.txt checks, about one a day per host, are left out of these figures and of every health label: they fetch no publication, so a source's health rests on the requests that fetch its publications. They are still logged and counted against our request budget.

### Last 30 days, day by day

Each day runs midnight to midnight on Eastern time (Washington, D.C.), the publication day the digests use; the stored request stamps remain UTC.

| Day | Items ingested | Requests to www.noaa.gov | Mean response time (ms) |
|---|---|---|---|
| 2026-12-01 | 0 | 24 | 131 |
| 2026-12-02 | 1 | 26 | 188 |
| 2026-12-03 | 1 | 25 | 248 |
| 2026-12-04 | 2 | 25 | 182 |
| 2026-12-05 | 0 | 25 | 170 |
| 2026-12-06 | 0 | 24 | 167 |
| 2026-12-07 | 1 | 25 | 194 |
| 2026-12-08 | 0 | 25 | 169 |
| 2026-12-09 | 0 | 25 | 175 |
| 2026-12-10 | 0 | 26 | 183 |
| 2026-12-11 | 0 | 27 | 173 |
| 2026-12-12 | 0 | 26 | 169 |
| 2026-12-13 | 0 | 25 | 227 |
| 2026-12-14 | 0 | 25 | 178 |
| 2026-12-15 | 3 | 25 | 176 |
| 2026-12-16 | 0 | 25 | 173 |
| 2026-12-17 | 0 | 25 | 216 |
| 2026-12-18 | 0 | 25 | 97 |
| 2026-12-19 | 0 | 26 | 148 |
| 2026-12-20 | 0 | 27 | 181 |
| 2026-12-21 | 1 | 26 | 174 |
| 2026-12-22 | 1 | 25 | 187 |
| 2026-12-23 | 0 | 25 | 180 |
| 2026-12-24 | 0 | 25 | 203 |
| 2026-12-25 | 0 | 25 | 194 |
| 2026-12-26 | 0 | 25 | 185 |
| 2026-12-27 | 0 | 41 | 1894 |
| 2026-12-28 | 0 | 26 | 173 |
| 2026-12-29 | 1 | 26 | 177 |
| 2026-12-30 | 0 | 1 | 210 |

## Our ingestion assessment

**Model-written ingestion assessment**

We ingest NOAA News Releases through the rss-feed-only adapter, polling the documented main feed at noaa.gov/rss.xml and retaining feed metadata and descriptions only. Article pages returned HTTP 403 to our identified client, so the feed descriptions are the retained content. The source was activated on 2026-07-28. Over the 14-day window we recorded 7 items, a rate of 0.5 per day, with the most recent dated 2026-12-15. Descriptions averaged 1,146 characters, with a median of 360 and a range of 135 to 4,689. Of 329 requests to www.noaa.gov, all returned content and none recorded an error. Health reads delivering. The registry notes record HTTP 403 responses on the news-release index (probed 2026-07-26) and on a sample article page, and no other incidents. Since the previous assessment dated 2026-12-03, the item count has risen from 6 to 7, the rate from 0.43 to 0.5 per day, and the most recent date has moved from 2026-12-02 to 2026-12-15. Description lengths have fallen: the average from 3,607 to 1,146 characters, the median from 1,308 to 360, and the maximum from 14,585 to 4,689.

_Model-written assessment of our own ingestion, generated 2026-12-16 by haiku, prompt version 1, trigger: health-change. It restates our measured figures and is not official-record content._
