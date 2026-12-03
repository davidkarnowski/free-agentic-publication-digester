<!-- Markdown twin of https://fapd.info/sources/federal-reserve-news.html · Free Agentic Publication Digester -->
> This is the Markdown form of https://fapd.info/sources/federal-reserve-news.html. Content is licensed CC BY 4.0
> (credit "FAPD — Free Agentic Publication Digester"); quoted official government
> text is public domain. For factual claims, cite the official source each item
> links to. Canonical source: `sources/registry.yaml (id: federal-reserve-news)` in https://github.com/davidkarnowski/free-agentic-publication-digester.

# Federal Reserve Press Releases

active · ingestion health: delivering · Executive · Tier 2 · RSS feed · Independent agency

Official site: https://www.federalreserve.gov/newsevents/pressreleases.htm · All sources: [sources.md](../sources.md)

## What this source is

The Board of Governors of the Federal Reserve System conducts monetary policy and regulates bank holding companies. This RSS feed carries all board press releases — FOMC statements, monetary-policy actions, banking regulation, and enforcement — as title-plus-teaser items (20 recent, ~110 characters of description; article pages extract at ~10,000 characters).

**Model-written orientation**

The Federal Reserve's Board of Governors conducts monetary policy and regulates bank holding companies; this feed carries press releases on FOMC statements, policy actions, and banking regulation.

The Federal Reserve System is the nation's central banking system, with the Board of Governors serving as its primary policymaking body based in Washington, D.C. The Board's main responsibilities are conducting monetary policy through the Federal Open Market Committee (FOMC) and supervising bank holding companies. The FOMC meets regularly to set interest-rate targets and determine strategies to influence the money supply and economic activity.

This feed publishes all press releases from the Board of Governors, making it the official channel for announcing monetary-policy decisions, supervisory actions, and regulatory guidance. FOMC statements—the most prominent releases—explain the Committee's interest-rate decisions, economic assessments, and future policy intentions. The feed also includes announcements on banking supervision, regulatory changes, enforcement actions against regulated institutions, and compliance guidance for banks.

Feed items consist of a title and brief description (typically about 110 characters), with full-text articles averaging around 10,000 characters. The feed displays the 20 most recent releases. Publication frequency varies with the FOMC schedule and regulatory developments, typically resulting in a few releases per week, though frequency can increase during policy shifts or financial-market conditions.

Readers will find FOMC policy statements, supervisory guidance and rule changes affecting regulated institutions, enforcement actions, statements on banking-system conditions, and other official Board communications. All releases represent official Board positions and carry institutional authority. The feed serves as the authoritative source for the Board's monetary-policy announcements and supervisory decisions.

_Model-written orientation, generated 2026-08-04 by haiku, prompt version 1. It may draw on general knowledge of public institutions and is not official-record content._

## Identity and registry record

| Field | Value |
|---|---|
| Registry id | `federal-reserve-news` |
| Agency / parent organization | Independent agency |
| Branch | executive |
| Type | RSS feed |
| Status | active |
| Tier | 2 |
| URL (feed) | https://www.federalreserve.gov/feeds/press_all.xml |
| URL (home) | https://www.federalreserve.gov/newsevents/pressreleases.htm |
| Registered | 2026-07-26 |
| Registry notes | Probed 2026-07-26: RSS verified end-to-end — 20 items, avg description 109 chars, sample article extracted (10066 chars text). Email sibling registered 2026-07-29: federal-reserve-email (GUIDE §3 email class; the web status here is unchanged). |

## How we ingest it

| Term | Description |
|---|---|
| Channel | RSS feed |
| Method | RSS poll via AgencyClient (pending content evaluation) |
| Poll cadence | about every 60 minutes while the collector runs |
| Request budget | the agency class: at most 3,000 requests per day shared across every agency web source, counted from the fetch log (failed requests count too) |
| Politeness | robots.txt is honored as observed — including each host's crawl-delay, exactly — and every request identifies itself as fapd/0.1 (Free Agentic Publication Digester; +https://fapd.info/bot.html; contact: hustleyourcity@gmail.com); a refusal is recorded, never evaded |
| Capture and hash | captured raw content is hashed (SHA-256) into the day's committed provenance manifest, hash-chained day to day (PROVENANCE.md) |

## Ingestion health

**delivering** — 6 item(s) in the last 14 days; most recent 2026-12-01; 5 of 334 request(s) to www.federalreserve.gov returned no content.

This label has held since 2026-10-28T18:35:23Z (UTC) and was last re-checked 2026-12-03T04:51:51Z (UTC).

Counts are of our own requests, retries included. A 4xx or 5xx is the server declining to return content — that may be load, maintenance, on-demand generation, or a limit the publisher sets, and we cannot tell which from outside. Nothing here is a measurement of the publisher.

## Ingestion statistics

These figures describe this project's ingestion of this source — items we recorded and requests we made — and nothing else. They are not a measurement of the publisher.

### Last 24 hours

Last 24 hours: 25 request(s) (25 answered, 0 returned no content) · no items ingested

### Last 14 days

| Measure | Value |
|---|---|
| Items ingested | 6 in 14 days (0.43 per day) · most recent 2026-12-01 |
| Content length | 9,951 characters average, 10,011 median (shortest 9,215, longest 10,713) |
| Delivery mode | full — full article text, fetched from the item's own page |
| Our requests to www.federalreserve.gov | 334 request(s) · 329 answered · 5 declined (4xx) · 0 server declined (5xx) · 0 no response — 1.5% returned no content |

last answered request 2026-12-03T05:00:32.575+00:00 UTC.

6 item(s) in the last 14 days; most recent 2026-12-01; 5 of 334 request(s) to www.federalreserve.gov returned no content.

### All time

- **Our requests to www.federalreserve.gov, all time (since 2026-07-30):** 3,366 request(s) · 3,331 answered · 35 returned no content

Request counts begin 2026-07-30, the day this service went into production; earlier development-machine traffic is excluded. Counts before 2026-08-03 include unmarked source-probe traffic; probes are labeled and excluded thereafter. Robots.txt checks, about one a day per host, are left out of these figures and of every health label: they fetch no publication, so a source's health rests on the requests that fetch its publications. They are still logged and counted against our request budget.

### Last 30 days, day by day

Each day runs midnight to midnight on Eastern time (Washington, D.C.), the publication day the digests use; the stored request stamps remain UTC.

| Day | Items ingested | Requests to www.federalreserve.gov | Mean response time (ms) |
|---|---|---|---|
| 2026-11-04 | 0 | 25 | 128 |
| 2026-11-05 | 1 | 27 | 94 |
| 2026-11-06 | 0 | 25 | 113 |
| 2026-11-07 | 0 | 25 | 117 |
| 2026-11-08 | 0 | 26 | 162 |
| 2026-11-09 | 1 | 27 | 157 |
| 2026-11-10 | 0 | 25 | 113 |
| 2026-11-11 | 0 | 25 | 90 |
| 2026-11-12 | 3 | 32 | 118 |
| 2026-11-13 | 1 | 28 | 93 |
| 2026-11-14 | 0 | 25 | 88 |
| 2026-11-15 | 0 | 25 | 78 |
| 2026-11-16 | 0 | 25 | 84 |
| 2026-11-17 | 0 | 25 | 131 |
| 2026-11-18 | 1 | 25 | 86 |
| 2026-11-19 | 1 | 26 | 84 |
| 2026-11-20 | 2 | 27 | 77 |
| 2026-11-21 | 0 | 25 | 79 |
| 2026-11-22 | 0 | 25 | 80 |
| 2026-11-23 | 0 | 25 | 83 |
| 2026-11-24 | 1 | 27 | 98 |
| 2026-11-25 | 2 | 28 | 85 |
| 2026-11-26 | 0 | 25 | 52 |
| 2026-11-27 | 0 | 25 | 65 |
| 2026-11-28 | 0 | 25 | 94 |
| 2026-11-29 | 0 | 25 | 69 |
| 2026-11-30 | 0 | 25 | 81 |
| 2026-12-01 | 1 | 26 | 101 |
| 2026-12-02 | 0 | 25 | 67 |
| 2026-12-03 | 0 | 1 | 128 |

## Our ingestion assessment

**Model-written ingestion assessment**

We ingest the Federal Reserve Press Releases RSS feed (registered 2026-07-26, status active, tier 2). Feed items carry a title and a teaser averaging about 109 characters, and we fetch full article text from each linked page in full delivery mode. Over the 14-day window we recorded 7 items, a rate of 0.5 per day, with the most recent dated 2026-11-25. Extracted article text averaged 9,728 characters (median 9,710; range 9,090 to 10,713). Of 334 requests to www.federalreserve.gov, 329 returned content and 5 returned no content, recorded as client errors, for an error rate of 1.5%. The seven-day daily view shows one such failure, on 2026-11-22. The collector shows no consecutive errors. The registry notes record the 2026-07-26 probe and the registration on 2026-07-29 of the email sibling federal-reserve-email, with the web status unchanged. Compared with the previous assessment dated 2026-10-29, the 14-day item count rose from 2 to 7, the most recent item date moved from 2026-10-28 to 2026-11-25, average extracted length rose from 9,586 to 9,728 characters, and the error rate rose from 0.3% to 1.5%. Health is recorded as delivering.

_Model-written assessment of our own ingestion, generated 2026-11-28 by haiku, prompt version 1, trigger: age-30d. It restates our measured figures and is not official-record content._
