<!-- Markdown twin of https://fapd.info/sources/dhs-newsroom.html · Free Agentic Publication Digester -->
> This is the Markdown form of https://fapd.info/sources/dhs-newsroom.html. Content is licensed CC BY 4.0
> (credit "FAPD — Free Agentic Publication Digester"); quoted official government
> text is public domain. For factual claims, cite the official source each item
> links to. Canonical source: `sources/registry.yaml (id: dhs-newsroom)` in https://github.com/davidkarnowski/free-agentic-publication-digester.

# DHS News Releases

active · ingestion health: delivering · Executive · Tier 1 · HTML index · Department of Homeland Security

Official site: https://www.dhs.gov/news-releases · All sources: [sources.md](../sources.md)

## What this source is

The Department of Homeland Security oversees border security, immigration enforcement, cybersecurity, and disaster response. Its news-release index carries departmental press releases and secretarial statements, typically several items per week; component agencies publish separately.

**Model-written orientation**

The Department of Homeland Security publishes press releases and official statements on border security, immigration enforcement, cybersecurity, and disaster response operations.

The Department of Homeland Security (DHS) is the federal executive agency responsible for border security, immigration enforcement, customs operations, cybersecurity and infrastructure protection, and disaster response and management. DHS houses multiple operational components including U.S. Customs and Border Protection (CBP), U.S. Immigration and Customs Enforcement (ICE), the Cybersecurity and Infrastructure Security Agency (CISA), and the Federal Emergency Management Agency (FEMA). Together, these agencies implement federal law and policy affecting border operations, immigration, cybersecurity, and disaster management.

Through its news office, DHS publishes official press releases and announcements on departmental policies, operational updates, major initiatives, and enforcement priorities. Readers will find releases covering topics such as border security operations and enforcement statistics, immigration enforcement announcements, cybersecurity alerts and responses to threats, disaster response operations and recovery efforts, policy changes affecting border security or immigration operations, technology deployments and operational updates, leadership statements and appointments, and major departmental initiatives.

DHS releases serve as official notification to Congress, state and local government partners, industry, immigrant advocacy organizations, security professionals, and the public of federal actions and policies affecting border security, immigration, cybersecurity, and disaster management. The releases typically include operational data, geographic scope, policy details, and statements from departmental leadership. Individual component agencies within DHS—including CBP, ICE, CISA, and FEMA—maintain their own dedicated communication channels and publish frequent operational updates specific to their missions, but the departmental newsroom publishes releases addressing policies and actions at the secretary level affecting multiple components or the homeland security mission broadly. The feed includes releases published on the current page of the departmental news index; the full archive of releases extends back further and is available through the department's website.

_Model-written orientation, generated 2026-08-04 by haiku, prompt version 1. It may draw on general knowledge of public institutions and is not official-record content._

## Identity and registry record

| Field | Value |
|---|---|
| Registry id | `dhs-newsroom` |
| Agency / parent organization | Department of Homeland Security |
| Branch | executive |
| Type | HTML index |
| Status | active |
| Tier | 1 |
| URL (home) | https://www.dhs.gov/news-releases |
| URL (index) | https://www.dhs.gov/news-releases |
| Registered | 2026-07-26 |
| Registry notes | Probed 2026-07-26: index reachable (HTTP 200), no RSS/Atom feed found or autodiscovered. Re-probed 2026-07-31: HTTP 200, robots allows, still no machine-readable feed. ACTIVATED 2026-07-31 with the html-index adapter. Gate 3: the index paginates at 10 entries per page and we read page 1 only; every entry carries a <time datetime> attribute, so all 10 are dated from DHS's own markup and none by observation, and the listing's own teaser (200-270 chars) is stored as the item's text — mode feed-only, one request per poll, no article fetches. The ~48 further links on the page are site navigation and are skipped for stating no date (an undated listing entry is dropped, never observation-dated). Under-coverage: component agencies (CBP, ICE, USCIS, TSA, FEMA) publish on their own indexes and are not in this one, and anything past page 1 — more than 10 releases between two polls — is not seen. |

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

**delivering** — 32 item(s) in the last 14 days; most recent 2026-12-21; 0 of 331 request(s) to www.dhs.gov returned no content.

This label has held since 2026-08-03T18:46:01Z (UTC) and was last re-checked 2026-12-22T04:56:37Z (UTC).

Counts are of our own requests, retries included. A 4xx or 5xx is the server declining to return content — that may be load, maintenance, on-demand generation, or a limit the publisher sets, and we cannot tell which from outside. Nothing here is a measurement of the publisher.

## Ingestion statistics

These figures describe this project's ingestion of this source — items we recorded and requests we made — and nothing else. They are not a measurement of the publisher.

### Last 24 hours

Last 24 hours: 25 request(s) (25 answered, 0 returned no content) · 2 item(s) ingested

### Last 14 days

| Measure | Value |
|---|---|
| Items ingested | 32 in 14 days (2.29 per day) · most recent 2026-12-21 |
| Content length | 385 characters average, 394 median (shortest 238, longest 564) |
| Delivery mode | feed-only — the feed's own summary — the source publishes no more than this through this channel |
| Our requests to www.dhs.gov | 331 request(s) · 331 answered · 0 declined (4xx) · 0 server declined (5xx) · 0 no response — 0.0% returned no content |

last answered request 2026-12-22T05:01:28.105+00:00 UTC.

32 item(s) in the last 14 days; most recent 2026-12-21; 0 of 331 request(s) to www.dhs.gov returned no content.

### All time

- **Our requests to www.dhs.gov, all time (since 2026-08-01):** 3,771 request(s) · 3,737 answered · 34 returned no content

Request counts begin 2026-07-30, the day this service went into production; earlier development-machine traffic is excluded. Counts before 2026-08-03 include unmarked source-probe traffic; probes are labeled and excluded thereafter. Robots.txt checks, about one a day per host, are left out of these figures and of every health label: they fetch no publication, so a source's health rests on the requests that fetch its publications. They are still logged and counted against our request budget.

### Last 30 days, day by day

Each day runs midnight to midnight on Eastern time (Washington, D.C.), the publication day the digests use; the stored request stamps remain UTC.

| Day | Items ingested | Requests to www.dhs.gov | Mean response time (ms) |
|---|---|---|---|
| 2026-11-23 | 5 | 25 | 355 |
| 2026-11-24 | 4 | 26 | 277 |
| 2026-11-25 | 4 | 27 | 337 |
| 2026-11-26 | 0 | 24 | 329 |
| 2026-11-27 | 1 | 26 | 460 |
| 2026-11-28 | 0 | 24 | 244 |
| 2026-11-29 | 1 | 25 | 337 |
| 2026-11-30 | 3 | 25 | 398 |
| 2026-12-01 | 3 | 25 | 346 |
| 2026-12-02 | 3 | 25 | 493 |
| 2026-12-03 | 3 | 25 | 358 |
| 2026-12-04 | 3 | 25 | 362 |
| 2026-12-05 | 0 | 25 | 343 |
| 2026-12-06 | 0 | 25 | 333 |
| 2026-12-07 | 4 | 25 | 366 |
| 2026-12-08 | 6 | 25 | 377 |
| 2026-12-09 | 4 | 25 | 447 |
| 2026-12-10 | 3 | 25 | 367 |
| 2026-12-11 | 2 | 27 | 466 |
| 2026-12-12 | 0 | 25 | 393 |
| 2026-12-13 | 0 | 26 | 569 |
| 2026-12-14 | 5 | 25 | 503 |
| 2026-12-15 | 2 | 25 | 436 |
| 2026-12-16 | 5 | 25 | 432 |
| 2026-12-17 | 5 | 25 | 333 |
| 2026-12-18 | 4 | 25 | 1232 |
| 2026-12-19 | 0 | 25 | 323 |
| 2026-12-20 | 0 | 27 | 297 |
| 2026-12-21 | 2 | 25 | 363 |
| 2026-12-22 | 0 | 1 | 361 |

## Our ingestion assessment

**Model-written ingestion assessment**

We read the DHS News Releases index in feed-only mode through the html-index adapter: one listing fetch per poll, page 1 only (10 entries), and no article fetches. No RSS or Atom feed was found for this source. Over the 14-day window we recorded 30 items at 2.14 per day, down from 37 items at 2.64 per day in the prior assessment. Each entry carries a datetime attribute in DHS's markup, so items are dated from that markup. Item text averaged 418 characters (median 414, range 292 to 593), taken from the listing teaser, compared with 413 characters in the prior assessment. The most recent item is dated 2026-12-04, compared with 2026-11-03. Of 328 requests to www.dhs.gov, all returned content, an error rate of 0.0 percent. The prior assessment recorded 328 requests, of which 13 returned no content (4.0 percent), 12 of them on 2026-11-04. Across the seven displayed days, three items were recorded on each day from 2026-11-30 through 2026-12-04, and none on 2026-12-05 or 2026-12-06. Component agency releases are not carried in this index, and more than ten releases between two polls would not be seen.

_Model-written assessment of our own ingestion, generated 2026-12-06 by haiku, prompt version 1, trigger: age-30d. It restates our measured figures and is not official-record content._
