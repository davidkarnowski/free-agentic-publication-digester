<!-- Markdown twin of https://fapd.info/sources/va-newsroom.html · Free Agentic Publication Digester -->
> This is the Markdown form of https://fapd.info/sources/va-newsroom.html. Content is licensed CC BY 4.0
> (credit "FAPD — Free Agentic Publication Digester"); quoted official government
> text is public domain. For factual claims, cite the official source each item
> links to. Canonical source: `sources/registry.yaml (id: va-newsroom)` in https://github.com/davidkarnowski/free-agentic-publication-digester.

# VA News Releases

active · ingestion health: delivering · Executive · Tier 1 · RSS feed · Department of Veterans Affairs

Official site: https://news.va.gov/ · All sources: [sources.md](../sources.md)

## What this source is

The Department of Veterans Affairs provides health care, benefits, and memorial services to veterans. This WordPress feed carries VA news releases and feature stories with teaser-length descriptions (30 most recent items, ~140 characters each; article pages extract at ~6,000 characters).

**Model-written orientation**

The Department of Veterans Affairs publishes news releases and feature stories on veterans benefits, health care programs, and veteran services.

The Department of Veterans Affairs (VA) is the federal executive agency responsible for providing health care, disability compensation, education benefits, home loan assistance, life insurance, burial benefits, and other services to veterans and their eligible family members. The VA operates the largest integrated health care system in the United States, with medical centers and clinics nationwide, and administers a portfolio of benefit and service programs serving millions of veterans.

Through its news site, the VA publishes press releases, announcements, and feature stories on departmental programs, policy changes, and initiatives affecting veterans. Readers will find content covering topics such as new or expanded benefits programs, benefits program changes and eligibility updates, health care facility announcements and service expansions, new initiatives to serve specific veteran populations or address veteran needs, policy implementations affecting veteran services, departmental leadership announcements, ceremony and commemoration announcements, and stories about individual veterans and VA programs.

The VA news content serves multiple audiences: veterans seeking information about available benefits and services, veterans organizations and advocates, government employees administering veterans benefits, and the broader public with an interest in veterans affairs. The feed includes both official press releases announcing policy or program changes and longer feature stories providing context about veterans' experiences and VA services. The content emphasizes official program information, eligibility details, implementation timelines, and statements from departmental leadership. Content dates reflect the VA's publisher-supplied publication dates for each release or story. The news site serves as the primary official channel for departmental announcements, though specific VA medical centers and regional offices also communicate program-level updates and local services through their own channels.

_Model-written orientation, generated 2026-08-04 by haiku, prompt version 1. It may draw on general knowledge of public institutions and is not official-record content._

## Identity and registry record

| Field | Value |
|---|---|
| Registry id | `va-newsroom` |
| Agency / parent organization | Department of Veterans Affairs |
| Branch | executive |
| Type | RSS feed |
| Status | active |
| Tier | 1 |
| URL (feed) | https://news.va.gov/feed/ |
| URL (home) | https://news.va.gov/ |
| Registered | 2026-07-26 |
| Registry notes | Probed 2026-07-26: RSS verified end-to-end — 30 items, avg description 144 chars, sample article extracted (6366 chars text). Sampled item was a feature story, not a press release — the feed mixes both; a content evaluation should decide filtering. Email sibling registered 2026-07-29: va-email (GUIDE §3 email class; the web status here is unchanged). |

## How we ingest it

| Term | Description |
|---|---|
| Channel | RSS feed |
| Method | Would poll the VA news site RSS feed daily for new items. |
| Poll cadence | about every 60 minutes while the collector runs |
| Request budget | the agency class: at most 3,000 requests per day shared across every agency web source, counted from the fetch log (failed requests count too) |
| Politeness | robots.txt is honored as observed — including each host's crawl-delay, exactly — and every request identifies itself as fapd/0.1 (Free Agentic Publication Digester; +https://fapd.info/bot.html; contact: hustleyourcity@gmail.com); a refusal is recorded, never evaded |
| Capture and hash | captured raw content is hashed (SHA-256) into the day's committed provenance manifest, hash-chained day to day (PROVENANCE.md) |

## Ingestion health

**delivering** — 37 item(s) in the last 14 days; most recent 2026-12-09; 0 of 362 request(s) to news.va.gov returned no content.

This label has held since 2026-08-03T18:46:01Z (UTC) and was last re-checked 2026-12-10T04:57:10Z (UTC).

Counts are of our own requests, retries included. A 4xx or 5xx is the server declining to return content — that may be load, maintenance, on-demand generation, or a limit the publisher sets, and we cannot tell which from outside. Nothing here is a measurement of the publisher.

## Ingestion statistics

These figures describe this project's ingestion of this source — items we recorded and requests we made — and nothing else. They are not a measurement of the publisher.

### Last 24 hours

Last 24 hours: 28 request(s) (28 answered, 0 returned no content) · 3 item(s) ingested

### Last 14 days

| Measure | Value |
|---|---|
| Items ingested | 37 in 14 days (2.64 per day) · most recent 2026-12-09 |
| Content length | 7,354 characters average, 6,998 median (shortest 5,260, longest 10,433) |
| Delivery mode | full — full article text, fetched from the item's own page |
| Our requests to news.va.gov | 362 request(s) · 362 answered · 0 declined (4xx) · 0 server declined (5xx) · 0 no response — 0.0% returned no content |

last answered request 2026-12-10T05:02:20.541+00:00 UTC.

37 item(s) in the last 14 days; most recent 2026-12-09; 0 of 362 request(s) to news.va.gov returned no content.

### All time

- **Our requests to news.va.gov, all time (since 2026-07-30):** 3,879 request(s) · 3,873 answered · 6 returned no content

Request counts begin 2026-07-30, the day this service went into production; earlier development-machine traffic is excluded. Counts before 2026-08-03 include unmarked source-probe traffic; probes are labeled and excluded thereafter. Robots.txt checks, about one a day per host, are left out of these figures and of every health label: they fetch no publication, so a source's health rests on the requests that fetch its publications. They are still logged and counted against our request budget.

### Last 30 days, day by day

Each day runs midnight to midnight on Eastern time (Washington, D.C.), the publication day the digests use; the stored request stamps remain UTC.

| Day | Items ingested | Requests to news.va.gov | Mean response time (ms) |
|---|---|---|---|
| 2026-11-11 | 2 | 27 | 268 |
| 2026-11-12 | 4 | 34 | 283 |
| 2026-11-13 | 3 | 30 | 276 |
| 2026-11-14 | 2 | 27 | 250 |
| 2026-11-15 | 1 | 26 | 233 |
| 2026-11-16 | 3 | 28 | 228 |
| 2026-11-17 | 3 | 29 | 279 |
| 2026-11-18 | 2 | 27 | 313 |
| 2026-11-19 | 3 | 29 | 295 |
| 2026-11-20 | 4 | 29 | 263 |
| 2026-11-21 | 2 | 28 | 268 |
| 2026-11-22 | 2 | 27 | 273 |
| 2026-11-23 | 4 | 29 | 226 |
| 2026-11-24 | 4 | 30 | 226 |
| 2026-11-25 | 5 | 31 | 315 |
| 2026-11-26 | 5 | 30 | 252 |
| 2026-11-27 | 4 | 29 | 266 |
| 2026-11-28 | 2 | 27 | 244 |
| 2026-11-29 | 2 | 26 | 204 |
| 2026-11-30 | 4 | 29 | 239 |
| 2026-12-01 | 1 | 27 | 294 |
| 2026-12-02 | 3 | 28 | 270 |
| 2026-12-03 | 3 | 28 | 276 |
| 2026-12-04 | 3 | 28 | 246 |
| 2026-12-05 | 2 | 26 | 277 |
| 2026-12-06 | 2 | 27 | 236 |
| 2026-12-07 | 4 | 29 | 234 |
| 2026-12-08 | 4 | 29 | 268 |
| 2026-12-09 | 3 | 28 | 316 |
| 2026-12-10 | 0 | 1 | 233 |

## Our ingestion assessment

**Model-written ingestion assessment**

This source is measured in full-text delivery mode, with article text fetched from each item's own page. Over the 14-day window we recorded 42 items, about 3.0 per day, with a mean of 7,238 characters (median 6,804, range 5,260 to 11,479). The registry notes state that the feed mixes feature stories with press releases and that its feed descriptions are teaser length. Daily activity shows 4 items on 2026-11-30, 1 on 2026-12-01, 3 on 2026-12-02, 3 on 2026-12-03, 3 on 2026-12-04, and 2 on 2026-12-05. The most recent item is dated 2026-12-05. The news.va.gov host returned no content for 0.0 percent of attempts, with all 369 requests answered. Compared with the 2026-11-05 assessment (40 items, about 2.9 per day, mean 7,710 characters, median 7,266, host failure rate 0.3 percent, last item 2026-11-04), the item count and daily rate are slightly higher, the mean and median sizes are lower, the host failure rate is lower, and the last item date has advanced. The registry notes also record the 2026-07-29 registration of the va-email sibling, with the web status here unchanged.

_Model-written assessment of our own ingestion, generated 2026-12-06 by haiku, prompt version 1, trigger: age-30d. It restates our measured figures and is not official-record content._
