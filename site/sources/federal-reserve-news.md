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

**delivering** — 5 item(s) in the last 14 days; most recent 2026-12-29; 4 of 335 request(s) to www.federalreserve.gov returned no content.

This label has held since 2026-12-29T19:43:09Z (UTC) and was last re-checked 2026-12-30T04:49:43Z (UTC).

Counts are of our own requests, retries included. A 4xx or 5xx is the server declining to return content — that may be load, maintenance, on-demand generation, or a limit the publisher sets, and we cannot tell which from outside. Nothing here is a measurement of the publisher.

## Ingestion statistics

These figures describe this project's ingestion of this source — items we recorded and requests we made — and nothing else. They are not a measurement of the publisher.

### Last 24 hours

Last 24 hours: 27 request(s) (27 answered, 0 returned no content) · 1 item(s) ingested

### Last 14 days

| Measure | Value |
|---|---|
| Items ingested | 5 in 14 days (0.36 per day) · most recent 2026-12-29 |
| Content length | 9,752 characters average, 9,559 median (shortest 9,143, longest 10,495) |
| Delivery mode | full — full article text, fetched from the item's own page |
| Our requests to www.federalreserve.gov | 335 request(s) · 331 answered · 4 declined (4xx) · 0 server declined (5xx) · 0 no response — 1.2% returned no content |

last answered request 2026-12-30T05:00:12.660+00:00 UTC.

5 item(s) in the last 14 days; most recent 2026-12-29; 4 of 335 request(s) to www.federalreserve.gov returned no content.

### All time

- **Our requests to www.federalreserve.gov, all time (since 2026-07-30):** 4,057 request(s) · 4,013 answered · 44 returned no content

Request counts begin 2026-07-30, the day this service went into production; earlier development-machine traffic is excluded. Counts before 2026-08-03 include unmarked source-probe traffic; probes are labeled and excluded thereafter. Robots.txt checks, about one a day per host, are left out of these figures and of every health label: they fetch no publication, so a source's health rests on the requests that fetch its publications. They are still logged and counted against our request budget.

### Last 30 days, day by day

Each day runs midnight to midnight on Eastern time (Washington, D.C.), the publication day the digests use; the stored request stamps remain UTC.

| Day | Items ingested | Requests to www.federalreserve.gov | Mean response time (ms) |
|---|---|---|---|
| 2026-12-01 | 1 | 26 | 101 |
| 2026-12-02 | 0 | 25 | 67 |
| 2026-12-03 | 0 | 25 | 74 |
| 2026-12-04 | 1 | 25 | 79 |
| 2026-12-05 | 0 | 25 | 66 |
| 2026-12-06 | 0 | 26 | 67 |
| 2026-12-07 | 0 | 25 | 63 |
| 2026-12-08 | 0 | 25 | 81 |
| 2026-12-09 | 2 | 27 | 77 |
| 2026-12-10 | 1 | 26 | 79 |
| 2026-12-11 | 1 | 28 | 73 |
| 2026-12-12 | 0 | 25 | 72 |
| 2026-12-13 | 0 | 25 | 65 |
| 2026-12-14 | 0 | 25 | 63 |
| 2026-12-15 | 0 | 25 | 67 |
| 2026-12-16 | 0 | 25 | 76 |
| 2026-12-17 | 3 | 28 | 116 |
| 2026-12-18 | 0 | 25 | 90 |
| 2026-12-19 | 0 | 25 | 78 |
| 2026-12-20 | 0 | 27 | 83 |
| 2026-12-21 | 1 | 27 | 73 |
| 2026-12-22 | 0 | 24 | 86 |
| 2026-12-23 | 0 | 25 | 80 |
| 2026-12-24 | 0 | 25 | 58 |
| 2026-12-25 | 0 | 26 | 51 |
| 2026-12-26 | 0 | 25 | 63 |
| 2026-12-27 | 0 | 25 | 67 |
| 2026-12-28 | 0 | 25 | 53 |
| 2026-12-29 | 1 | 27 | 69 |
| 2026-12-30 | 0 | 1 | 71 |

## Our ingestion assessment

**Model-written ingestion assessment**

We ingest Federal Reserve Press Releases through its RSS feed in full delivery mode, fetching article text from each linked page. Feed items carry a title and a teaser of about 109 characters, as recorded in the 2026-07-26 probe. In the current 14-day window we recorded 5 items, a rate of 0.36 per day, with the most recent dated 2026-12-29. Health reads delivering. Extracted article text averages 9,752 characters (median 9,559, range 9,143 to 10,495). Of 335 requests to www.federalreserve.gov, 331 returned content and 4 returned no content, recorded as client errors, an error rate of 1.2 percent. The seven-day daily view shows one such failure, on 2026-12-27. The collector shows no consecutive errors. The registry notes record the 2026-07-26 probe and the 2026-07-29 registration of the email sibling federal-reserve-email, with the web status unchanged. Compared with the previous assessment of 2026-12-29, the item count rose from 4 to 5, the most recent date moved from 2026-12-21 to 2026-12-29, average extracted length rose from 9,566 to 9,752 characters, the error rate stayed at 1.2 percent, and health changed from quiet to delivering.

_Model-written assessment of our own ingestion, generated 2026-12-30 by haiku, prompt version 1, trigger: health-change. It restates our measured figures and is not official-record content._
