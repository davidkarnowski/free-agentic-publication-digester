<!-- Markdown twin of https://fapd.info/sources/energy-newsroom.html · Free Agentic Publication Digester -->
> This is the Markdown form of https://fapd.info/sources/energy-newsroom.html. Content is licensed CC BY 4.0
> (credit "FAPD — Free Agentic Publication Digester"); quoted official government
> text is public domain. For factual claims, cite the official source each item
> links to. Canonical source: `sources/registry.yaml (id: energy-newsroom)` in https://github.com/davidkarnowski/free-agentic-publication-digester.

# Energy Press Releases

active · ingestion health: delivering · Executive · Tier 1 · HTML index · Department of Energy

Official site: https://www.energy.gov/newsroom · All sources: [sources.md](../sources.md)

## What this source is

The Department of Energy manages energy research, the national laboratories, and the nuclear weapons stockpile. Its newsroom index carries departmental press releases on funding awards, energy programs, and nuclear security, typically several items per week.

**Model-written orientation**

Department of Energy newsroom with releases on energy research, funding awards, and nuclear security.

The Department of Energy, established in 1977, manages the nation's energy policy, funds scientific research, and stewards the nuclear weapons stockpile and related security programs. The Department operates a network of national laboratories across the United States that conduct research in physics, materials science, energy efficiency, renewable energy, computational science, and related fields. It also manages the strategic petroleum reserves and coordinates the nation's response to energy emergencies.

The Department's newsroom serves as the primary public information channel for the agency's significant decisions and initiatives. Readers will find press releases announcing new funding opportunities and awards for energy research and development, announcements of research findings from Department-supported projects, updates on national laboratory achievements and initiatives, notices on nuclear security and weapons-stockpile stewardship activities, information on energy policy decisions and regulatory actions, and announcements of departmental operations, programs, and personnel changes. The newsroom typically publishes several items per week, covering the breadth of the Department's scientific and policy missions.

The Department's work spans multiple domains: scientific research fundamental to the nation's technological advancement, energy security and supplies, nuclear weapons stewardship, environmental remediation of legacy nuclear-weapons production sites, and energy efficiency and renewable-energy development. The newsroom serves researchers and institutions seeking federal funding opportunities, the energy sector and utilities, policymakers and government officials, the scientific community, media covering science and energy policy, and the public interested in federal energy and research initiatives.

_Model-written orientation, generated 2026-09-29 by haiku, prompt version 1. It may draw on general knowledge of public institutions and is not official-record content._

## Identity and registry record

| Field | Value |
|---|---|
| Registry id | `energy-newsroom` |
| Agency / parent organization | Department of Energy |
| Branch | executive |
| Type | HTML index |
| Status | active |
| Tier | 1 |
| URL (home) | https://www.energy.gov/newsroom |
| URL (index) | https://www.energy.gov/newsroom |
| Registered | 2026-07-26 |
| Registry notes | Probed 2026-07-26: index reachable (HTTP 200), no RSS/Atom feed found or autodiscovered — HTML index diffing required. Probed 2026-07-31 (from the operator machine, outside the server's daily budget): reachable, HTTP 200, robots allows, but no machine-readable feed is advertised — ingestion waits on an html-index adapter, not on the publisher. Phase 5, 2026-07-31: the html-index adapter now exists and was run against this source's captured index bytes. The listing parses, but energy.gov's mega-menu puts topic, search and event links in the same date-bearing blocks as the releases, and three of them picked up a neighbouring release's date. An index_item_path of '/articles/' cuts it to 7 clean releases; that hint is registered nowhere yet because the source is not being activated. Activation awaits the operator's polling-cadence decision (the agency class holds 500 requests a day). Probed 2026-08-06: the Drupal Views convention <index-path>/feed.xml — confirmed working on nih-news and tsa-press — returns 404 here. Recorded as a negative so the next reader does not repeat the guess: on this registry, mining a source's own captured page for feed links finds feeds, and guessing platform conventions does not (14 of 14 candidates 404'd). Probed live 2026-09-28 from the operator machine as a brief test, outside the server's budget (identified client, robots allows). ACTIVATED 2026-09-28 with the html-index adapter. Gate 3: Without a hint the listing yields 14 dated entries, several of them mega-menu topic links carrying a neighbouring release's date. index_item_path /articles/ (recorded 2026-07-31) keeps 5 real releases (2026-09-21..25). Under-coverage: the listing's first page only, so more new entries between two hourly polls than the page holds would not be seen; entries the parser cannot date are dropped, never observation-dated. |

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

**delivering** — 12 item(s) in the last 14 days; most recent 2026-12-19; 2 of 331 request(s) to www.energy.gov returned no content.

This label has held since 2026-11-07T17:46:27Z (UTC) and was last re-checked 2026-12-20T04:50:31Z (UTC).

Counts are of our own requests, retries included. A 4xx or 5xx is the server declining to return content — that may be load, maintenance, on-demand generation, or a limit the publisher sets, and we cannot tell which from outside. Nothing here is a measurement of the publisher.

## Ingestion statistics

These figures describe this project's ingestion of this source — items we recorded and requests we made — and nothing else. They are not a measurement of the publisher.

### Last 24 hours

Last 24 hours: 26 request(s) (26 answered, 0 returned no content) · 3 item(s) ingested

### Last 14 days

| Measure | Value |
|---|---|
| Items ingested | 12 in 14 days (0.86 per day) · most recent 2026-12-19 |
| Content length | 170 characters average, 166 median (shortest 84, longest 243) |
| Delivery mode | feed-only — the feed's own summary — the source publishes no more than this through this channel |
| Our requests to www.energy.gov | 331 request(s) · 329 answered · 0 declined (4xx) · 0 server declined (5xx) · 2 no response — 0.6% returned no content |

last answered request 2026-12-20T05:00:20.394+00:00 UTC.

12 item(s) in the last 14 days; most recent 2026-12-19; 2 of 331 request(s) to www.energy.gov returned no content.

### All time

- **Our requests to www.energy.gov, all time (since 2026-09-28):** 2,097 request(s) · 2,095 answered · 2 returned no content

Request counts begin 2026-07-30, the day this service went into production; earlier development-machine traffic is excluded. Counts before 2026-08-03 include unmarked source-probe traffic; probes are labeled and excluded thereafter. Robots.txt checks, about one a day per host, are left out of these figures and of every health label: they fetch no publication, so a source's health rests on the requests that fetch its publications. They are still logged and counted against our request budget.

### Last 30 days, day by day

Each day runs midnight to midnight on Eastern time (Washington, D.C.), the publication day the digests use; the stored request stamps remain UTC.

| Day | Items ingested | Requests to www.energy.gov | Mean response time (ms) |
|---|---|---|---|
| 2026-11-21 | 1 | 26 | 101 |
| 2026-11-22 | 0 | 25 | 77 |
| 2026-11-23 | 1 | 25 | 101 |
| 2026-11-24 | 3 | 26 | 70 |
| 2026-11-25 | 0 | 26 | 101 |
| 2026-11-26 | 0 | 25 | 88 |
| 2026-11-27 | 0 | 25 | 78 |
| 2026-11-28 | 0 | 25 | 58 |
| 2026-11-29 | 0 | 26 | 57 |
| 2026-11-30 | 0 | 25 | 61 |
| 2026-12-01 | 2 | 25 | 71 |
| 2026-12-02 | 0 | 24 | 90 |
| 2026-12-03 | 0 | 25 | 80 |
| 2026-12-04 | 0 | 25 | 86 |
| 2026-12-05 | 0 | 24 | 84 |
| 2026-12-06 | 0 | 25 | 82 |
| 2026-12-07 | 1 | 25 | 113 |
| 2026-12-08 | 0 | 25 | 92 |
| 2026-12-09 | 1 | 25 | 94 |
| 2026-12-10 | 0 | 25 | 83 |
| 2026-12-11 | 2 | 27 | 91 |
| 2026-12-12 | 1 | 24 | 82 |
| 2026-12-13 | 0 | 25 | 142 |
| 2026-12-14 | 0 | 26 | 89 |
| 2026-12-15 | 1 | 25 | 388 |
| 2026-12-16 | 1 | 27 | 179 |
| 2026-12-17 | 1 | 26 | 84 |
| 2026-12-18 | 1 | 24 | 63 |
| 2026-12-19 | 3 | 26 | 94 |
| 2026-12-20 | 0 | 1 | 310 |

## Our ingestion assessment

**Model-written ingestion assessment**

We ingest Energy Press Releases through an HTML index adapter, with one listing fetch per poll using the index_item_path hint /articles/. Article pages are not fetched, and no machine-readable feed is advertised. The 14-day window holds 3 items, the most recent dated 2026-12-07, a rate of 0.21 per day. The seven-day breakdown holds one item, on 2026-12-07. Item lengths have a median of 190 characters, an average of 175, and a range of 92 to 243. Of 325 requests to www.energy.gov, all were answered and none failed, and health reads delivering. The registry notes record that navigation links on the page share the release date markup, so an earlier probe without the path hint dated several of them, and that the listing shows only its first page, with undatable entries dropped rather than dated by observation. Since the 2026-11-08 assessment, which recorded 7 items with the most recent dated 2026-11-07, the window count fell to 3 and the most recent date moved to 2026-12-07. The median moved from 194 to 190 characters, the average from 389 to 175, and the request total from 329 to 325, with no failures in either assessment.

_Model-written assessment of our own ingestion, generated 2026-12-09 by haiku, prompt version 1, trigger: age-30d. It restates our measured figures and is not official-record content._
