<!-- Markdown twin of https://fapd.info/sources/labor-newsroom.html · Free Agentic Publication Digester -->
> This is the Markdown form of https://fapd.info/sources/labor-newsroom.html. Content is licensed CC BY 4.0
> (credit "FAPD — Free Agentic Publication Digester"); quoted official government
> text is public domain. For factual claims, cite the official source each item
> links to. Canonical source: `sources/registry.yaml (id: labor-newsroom)` in https://github.com/davidkarnowski/free-agentic-publication-digester.

# Labor News Releases

active · ingestion health: delivering · Executive · Tier 1 · RSS feed · Department of Labor

Official site: https://www.dol.gov/newsroom/releases · All sources: [sources.md](../sources.md)

## What this source is

The Department of Labor administers wage, workplace-safety, and benefits law and publishes major employment statistics. This RSS feed carries its national news releases — enforcement actions, rulemakings, and program announcements — with near-full-text descriptions (10 most recent items, ~1,800 characters each; article pages extract at ~6,000 characters).

**Model-written orientation**

The Department of Labor publishes national news releases on employment enforcement, workplace safety initiatives, and federal labor programs.

The Department of Labor is the federal executive agency responsible for administering and enforcing federal wage and hour law, workplace safety regulations, employment benefits programs, and labor statistics. It houses the Occupational Safety and Health Administration (OSHA), the Wage and Hour Division, the Employee Benefits Security Administration, and the Bureau of Labor Statistics, among other components. Through its newsroom RSS feed, the department publishes press releases and announcements on major departmental actions, policy changes, and enforcement initiatives affecting workers and employers across the United States.

Readers will find press releases covering a broad range of labor-related topics. These include announcements of workplace safety enforcement actions, such as citations and penalties for violations of occupational safety standards; final rules and regulations affecting wage and hour protections, benefits, or working conditions; announcements of grant programs or funding for workforce development and training; major litigation outcomes or settlements; statistics on employment and labor market conditions; and departmental initiatives addressing worker rights, workplace safety, or employment programs. Releases often include enforcement data, statements from departmental officials, details about how rules will be implemented, and information about affected populations or industries.

The press releases reflect the department's role in day-to-day enforcement of federal labor law and administration of employment programs. They serve as official notification to employers, workers, advocacy organizations, and the public of federal labor policy decisions and enforcement priorities. The newsroom publishes both immediate announcements of specific enforcement or policy actions and longer-term program announcements. Content dates are supplied by the publisher and reflect the official release date of each announcement.

_Model-written orientation, generated 2026-08-04 by haiku, prompt version 1. It may draw on general knowledge of public institutions and is not official-record content._

## Identity and registry record

| Field | Value |
|---|---|
| Registry id | `labor-newsroom` |
| Agency / parent organization | Department of Labor |
| Branch | executive |
| Type | RSS feed |
| Status | active |
| Tier | 1 |
| URL (feed) | https://www.dol.gov/rss/releases.xml |
| URL (home) | https://www.dol.gov/newsroom/releases |
| Registered | 2026-07-26 |
| Registry notes | Probed 2026-07-26: RSS verified end-to-end — 10 items, avg description 1765 chars, sample article extracted (6033 chars text). |

## How we ingest it

| Term | Description |
|---|---|
| Channel | RSS feed |
| Method | Would poll the news-release RSS feed daily for new items. |
| Poll cadence | about every 60 minutes while the collector runs |
| Request budget | the agency class: at most 3,000 requests per day shared across every agency web source, counted from the fetch log (failed requests count too) |
| Politeness | robots.txt is honored as observed — including each host's crawl-delay, exactly — and every request identifies itself as fapd/0.1 (Free Agentic Publication Digester; +https://fapd.info/bot.html; contact: hustleyourcity@gmail.com); a refusal is recorded, never evaded |
| Capture and hash | captured raw content is hashed (SHA-256) into the day's committed provenance manifest, hash-chained day to day (PROVENANCE.md) |

## Ingestion health

**delivering** — 16 item(s) in the last 14 days; most recent 2026-12-22; 16 of 347 request(s) to www.dol.gov returned no content.

This label has held since 2026-08-03T18:46:01Z (UTC) and was last re-checked 2026-12-23T04:53:51Z (UTC).

Counts are of our own requests, retries included. A 4xx or 5xx is the server declining to return content — that may be load, maintenance, on-demand generation, or a limit the publisher sets, and we cannot tell which from outside. Nothing here is a measurement of the publisher.

## Ingestion statistics

These figures describe this project's ingestion of this source — items we recorded and requests we made — and nothing else. They are not a measurement of the publisher.

### Last 24 hours

Last 24 hours: 28 request(s) (26 answered, 2 returned no content) · 2 item(s) ingested

### Last 14 days

| Measure | Value |
|---|---|
| Items ingested | 16 in 14 days (1.14 per day) · most recent 2026-12-22 |
| Content length | 2,994 characters average, 2,061 median (shortest 336, longest 13,927) |
| Delivery mode | feed-fallback — the feed's summary, used because the article page could not be read |
| Our requests to www.dol.gov | 347 request(s) · 331 answered · 16 declined (4xx) · 0 server declined (5xx) · 0 no response — 4.6% returned no content |

last answered request 2026-12-23T05:00:15.492+00:00 UTC.

16 item(s) in the last 14 days; most recent 2026-12-22; 16 of 347 request(s) to www.dol.gov returned no content.

### All time

- **Our requests to www.dol.gov, all time (since 2026-07-30):** 3,931 request(s) · 3,831 answered · 100 returned no content

Request counts begin 2026-07-30, the day this service went into production; earlier development-machine traffic is excluded. Counts before 2026-08-03 include unmarked source-probe traffic; probes are labeled and excluded thereafter. Robots.txt checks, about one a day per host, are left out of these figures and of every health label: they fetch no publication, so a source's health rests on the requests that fetch its publications. They are still logged and counted against our request budget.

### Last 30 days, day by day

Each day runs midnight to midnight on Eastern time (Washington, D.C.), the publication day the digests use; the stored request stamps remain UTC.

| Day | Items ingested | Requests to www.dol.gov | Mean response time (ms) |
|---|---|---|---|
| 2026-11-24 | 0 | 24 | 136 |
| 2026-11-25 | 1 | 28 | 161 |
| 2026-11-26 | 0 | 25 | 170 |
| 2026-11-27 | 0 | 25 | 168 |
| 2026-11-28 | 0 | 25 | 104 |
| 2026-11-29 | 0 | 24 | 104 |
| 2026-11-30 | 1 | 26 | 130 |
| 2026-12-01 | 1 | 27 | 206 |
| 2026-12-02 | 2 | 27 | 178 |
| 2026-12-03 | 2 | 27 | 158 |
| 2026-12-04 | 1 | 26 | 198 |
| 2026-12-05 | 0 | 25 | 174 |
| 2026-12-06 | 0 | 25 | 218 |
| 2026-12-07 | 2 | 27 | 164 |
| 2026-12-08 | 1 | 26 | 164 |
| 2026-12-09 | 0 | 25 | 238 |
| 2026-12-10 | 4 | 30 | 163 |
| 2026-12-11 | 2 | 27 | 168 |
| 2026-12-12 | 0 | 26 | 243 |
| 2026-12-13 | 0 | 25 | 178 |
| 2026-12-14 | 1 | 26 | 192 |
| 2026-12-15 | 1 | 26 | 181 |
| 2026-12-16 | 1 | 26 | 235 |
| 2026-12-17 | 3 | 29 | 249 |
| 2026-12-18 | 1 | 25 | 115 |
| 2026-12-19 | 0 | 25 | 150 |
| 2026-12-20 | 0 | 28 | 164 |
| 2026-12-21 | 1 | 25 | 158 |
| 2026-12-22 | 2 | 28 | 168 |
| 2026-12-23 | 0 | 1 | 453 |

## Our ingestion assessment

**Model-written ingestion assessment**

This source is measured in feed-fallback delivery mode, in which the feed summary is used because the article page could not be read. Over the 14-day window we recorded 9 items, about 0.6 per day, with a mean of 1,627 characters (median 1,660, range 460 to 4,068). Daily activity shows 1 item on 2026-11-30, 1 on 2026-12-01, 2 on 2026-12-02, 2 on 2026-12-03, 1 on 2026-12-04, and none on 2026-12-05. The most recent item is dated 2026-12-04. The www.dol.gov host returned no content for 2.7 percent of attempts (9 of 336). The registry notes record a probe on 2026-07-26 that verified the feed and one sample article, and no other incidents. Compared with the 2026-11-05 assessment (8 items, about 0.6 per day, mean 2,794 characters, median 2,250, host failure rate 2.4 percent, last item 2026-11-02), the item count and daily rate are slightly higher, the mean and median sizes are lower, the host failure rate is slightly higher, and the last item date has advanced.

_Model-written assessment of our own ingestion, generated 2026-12-06 by haiku, prompt version 1, trigger: age-30d. It restates our measured figures and is not official-record content._
