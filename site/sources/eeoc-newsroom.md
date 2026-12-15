<!-- Markdown twin of https://fapd.info/sources/eeoc-newsroom.html · Free Agentic Publication Digester -->
> This is the Markdown form of https://fapd.info/sources/eeoc-newsroom.html. Content is licensed CC BY 4.0
> (credit "FAPD — Free Agentic Publication Digester"); quoted official government
> text is public domain. For factual claims, cite the official source each item
> links to. Canonical source: `sources/registry.yaml (id: eeoc-newsroom)` in https://github.com/davidkarnowski/free-agentic-publication-digester.

# EEOC Newsroom

active · ingestion health: delivering · Executive · Tier 2 · HTML index · Independent agency

Official site: https://www.eeoc.gov/newsroom · All sources: [sources.md](../sources.md)

## What this source is

The Equal Employment Opportunity Commission enforces federal workplace anti-discrimination law. Its newsroom index carries press releases on lawsuits, settlements, and enforcement guidance, typically a few items per week.

**Model-written orientation**

The Equal Employment Opportunity Commission enforces federal workplace anti-discrimination laws and investigates employment discrimination complaints.

The Equal Employment Opportunity Commission (EEOC) is an independent federal agency charged with enforcing federal statutes prohibiting employment discrimination. The agency's mandate covers discrimination based on race, color, religion, sex, national origin, age, disability, genetic information, and other protected characteristics defined by law. The EEOC operates through a network of field offices and investigates complaints filed by individuals alleging employment discrimination. The Commission has authority to pursue its own litigation on behalf of complainants or groups of workers, to issue Right-to-Sue letters enabling private litigation, and to conduct strategic enforcement initiatives targeting patterns or practices of discrimination in particular industries or occupations. The agency also publishes guidance documents, conducts public outreach, and works with employers on compliance with employment law. The EEOC's newsroom publishes announcements documenting the public record of the agency's enforcement work. Readers of EEOC press releases in this digest will encounter announcements of significant lawsuits filed or settled by the Commission, information about enforcement settlements with employers, guidance documents clarifying legal requirements and compliance obligations, and notices of investigative initiatives the agency has undertaken. Press releases typically identify the parties involved, describe the allegations or violations that were addressed, outline any settlement terms or court actions taken, and provide context about the laws and rights involved. The newsroom reflects the agency's enforcement priorities and the breadth of employment law it administers, with releases covering discrimination cases in various industries and involving different protected characteristics. The agency typically publishes a few items per week, showing ongoing investigative and litigation activity. EEOC materials document federal employment discrimination enforcement and provide a window into workplace disputes and legal developments in this area of law.

_Model-written orientation, generated 2026-08-04 by haiku, prompt version 1. It may draw on general knowledge of public institutions and is not official-record content._

## Identity and registry record

| Field | Value |
|---|---|
| Registry id | `eeoc-newsroom` |
| Agency / parent organization | Independent agency |
| Branch | executive |
| Type | HTML index |
| Status | active |
| Tier | 2 |
| URL (home) | https://www.eeoc.gov/newsroom |
| URL (index) | https://www.eeoc.gov/newsroom |
| Registered | 2026-07-26 |
| Registry notes | Probed 2026-07-26: index reachable (HTTP 200), no RSS/Atom feed found or autodiscovered. Re-probed 2026-07-31: HTTP 200, robots allows, still no feed. ACTIVATED 2026-07-31 with the html-index adapter, and chosen deliberately as the prose-dated case: the newsroom states no <time> element anywhere, only 'July 30, 2026' as text, which the adapter converts to ISO before storing — an unconverted prose date is unreadable to report._claimed_day and would silently be replaced by the observation day. Gate 3: 21 dated entries are visible on the page (about three weeks of output at EEOC's few-per-week rate); the ~81 further links are navigation and are skipped for stating no date. The listing carries a long lede (the stored text runs 560-660 chars per item), so mode feed-only loses less here than the mode name suggests. Under-coverage: the page shows only its first screen of releases, and litigation filings and guidance documents live elsewhere on eeoc.gov. |

## How we ingest it

| Term | Description |
|---|---|
| Channel | HTML index |
| Method | html-index adapter via AgencyClient — one listing fetch per poll, no article fetches (mode feed-only). |
| Adapter | html-index |
| Poll cadence | about every 60 minutes while the collector runs |
| Request budget | the agency class: at most 3,000 requests per day shared across every agency web source, counted from the fetch log (failed requests count too) |
| Politeness | robots.txt is honored as observed — including each host's crawl-delay, exactly — and every request identifies itself as fapd/0.1 (Free Agentic Publication Digester; +https://fapd.info/bot.html; contact: hustleyourcity@gmail.com); a refusal is recorded, never evaded |
| Capture and hash | captured raw content is hashed (SHA-256) into the day's committed provenance manifest, hash-chained day to day (PROVENANCE.md) |

## Ingestion health

**delivering** — 11 item(s) in the last 14 days; most recent 2026-12-14; 5 of 333 request(s) to www.eeoc.gov returned no content.

This label has held since 2026-08-03T18:46:01Z (UTC) and was last re-checked 2026-12-15T04:55:48Z (UTC).

Counts are of our own requests, retries included. A 4xx or 5xx is the server declining to return content — that may be load, maintenance, on-demand generation, or a limit the publisher sets, and we cannot tell which from outside. Nothing here is a measurement of the publisher.

## Ingestion statistics

These figures describe this project's ingestion of this source — items we recorded and requests we made — and nothing else. They are not a measurement of the publisher.

### Last 24 hours

Last 24 hours: 25 request(s) (25 answered, 0 returned no content) · 1 item(s) ingested

### Last 14 days

| Measure | Value |
|---|---|
| Items ingested | 11 in 14 days (0.79 per day) · most recent 2026-12-14 |
| Content length | 631 characters average, 633 median (shortest 584, longest 664) |
| Delivery mode | feed-only — the feed's own summary — the source publishes no more than this through this channel |
| Our requests to www.eeoc.gov | 333 request(s) · 328 answered · 0 declined (4xx) · 4 server declined (5xx) · 1 no response — 1.5% returned no content |

last answered request 2026-12-15T05:00:14.967+00:00 UTC.

11 item(s) in the last 14 days; most recent 2026-12-14; 5 of 333 request(s) to www.eeoc.gov returned no content.

### All time

- **Our requests to www.eeoc.gov, all time (since 2026-08-01):** 3,600 request(s) · 3,585 answered · 15 returned no content

Request counts begin 2026-07-30, the day this service went into production; earlier development-machine traffic is excluded. Counts before 2026-08-03 include unmarked source-probe traffic; probes are labeled and excluded thereafter. Robots.txt checks, about one a day per host, are left out of these figures and of every health label: they fetch no publication, so a source's health rests on the requests that fetch its publications. They are still logged and counted against our request budget.

### Last 30 days, day by day

Each day runs midnight to midnight on Eastern time (Washington, D.C.), the publication day the digests use; the stored request stamps remain UTC.

| Day | Items ingested | Requests to www.eeoc.gov | Mean response time (ms) |
|---|---|---|---|
| 2026-11-16 | 3 | 26 | 295 |
| 2026-11-17 | 2 | 25 | 300 |
| 2026-11-18 | 0 | 24 | 346 |
| 2026-11-19 | 1 | 25 | 287 |
| 2026-11-20 | 0 | 25 | 314 |
| 2026-11-21 | 0 | 26 | 298 |
| 2026-11-22 | 0 | 25 | 278 |
| 2026-11-23 | 0 | 25 | 290 |
| 2026-11-24 | 1 | 26 | 289 |
| 2026-11-25 | 1 | 26 | 403 |
| 2026-11-26 | 0 | 25 | 285 |
| 2026-11-27 | 0 | 25 | 293 |
| 2026-11-28 | 0 | 26 | 269 |
| 2026-11-29 | 0 | 25 | 258 |
| 2026-11-30 | 0 | 25 | 330 |
| 2026-12-01 | 0 | 26 | 299 |
| 2026-12-02 | 1 | 25 | 292 |
| 2026-12-03 | 1 | 25 | 331 |
| 2026-12-04 | 1 | 25 | 388 |
| 2026-12-05 | 0 | 25 | 343 |
| 2026-12-06 | 0 | 25 | 359 |
| 2026-12-07 | 1 | 25 | 404 |
| 2026-12-08 | 5 | 25 | 361 |
| 2026-12-09 | 0 | 24 | 339 |
| 2026-12-10 | 1 | 27 | 343 |
| 2026-12-11 | 0 | 31 | 1352 |
| 2026-12-12 | 0 | 25 | 334 |
| 2026-12-13 | 0 | 25 | 412 |
| 2026-12-14 | 1 | 25 | 334 |
| 2026-12-15 | 0 | 1 | 361 |

## Our ingestion assessment

**Model-written ingestion assessment**

We read the EEOC Newsroom in feed-only mode through the html-index adapter, with one listing fetch per poll and no article fetches; no feed was found for this source. The newsroom states dates as text, such as 'July 30, 2026', which the adapter converts to ISO form before storing, so each item is dated from that page text and none by observation. Over the 14-day window we recorded 5 items at 0.36 per day, down from 7 items at 0.5 per day in the prior assessment. Item text averaged 628 characters (median 633, range 604 to 657), taken from the listing's own lede, compared with 630 characters in the prior assessment. The most recent item is dated 2026-12-04, compared with 2026-11-04. Of 330 requests to www.eeoc.gov, all returned content, an error rate of 0.0 percent. The prior assessment recorded 329 requests, all succeeding. Within the displayed days, one item each was recorded on 2026-12-02, 2026-12-03 and 2026-12-04. The page shows about 21 dated releases on its first screen, and we read only that screen. Litigation filings and guidance documents are not carried in this index.

_Model-written assessment of our own ingestion, generated 2026-12-06 by haiku, prompt version 1, trigger: age-30d. It restates our measured figures and is not official-record content._
