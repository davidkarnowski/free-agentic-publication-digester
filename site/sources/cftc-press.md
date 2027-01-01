<!-- Markdown twin of https://fapd.info/sources/cftc-press.html · Free Agentic Publication Digester -->
> This is the Markdown form of https://fapd.info/sources/cftc-press.html. Content is licensed CC BY 4.0
> (credit "FAPD — Free Agentic Publication Digester"); quoted official government
> text is public domain. For factual claims, cite the official source each item
> links to. Canonical source: `sources/registry.yaml (id: cftc-press)` in https://github.com/davidkarnowski/free-agentic-publication-digester.

# CFTC Press Releases

active · ingestion health: quiet · Executive · Tier 2 · HTML index · Independent agency

Official site: https://www.cftc.gov/PressRoom/PressReleases · All sources: [sources.md](../sources.md)

## What this source is

The Commodity Futures Trading Commission regulates U.S. derivatives markets. Its press-release index carries enforcement actions, rulemaking announcements, and commissioner statements, typically a few items per week.

**Model-written orientation**

The Commodity Futures Trading Commission regulates U.S. derivatives markets; its press-release index announces enforcement actions, rulemaking, and commissioner statements.

The Commodity Futures Trading Commission (CFTC) is an independent agency with authority to regulate U.S. futures, options, and derivatives markets. The CFTC oversees exchanges and clearinghouses, enforces trading rules, prevents fraud and manipulation, and sets capital and conduct requirements for firms handling customer funds. The agency plays a central role in ensuring the integrity and efficiency of derivatives markets, which serve both financial institutions and businesses managing price risks.

The CFTC's press-release index is the official publication channel for announcing enforcement actions, proposed and final rules, commissioner statements, market-surveillance findings, and policy initiatives. The index is formatted as an HTML table containing releases with dates stated by the CFTC. Releases typically appear a few times per week. The index maintains approximately five months of output at any given time, reflecting the agency's typical publication pace.

Items in the index cover enforcement actions against firms or individuals for market violations, proposed and final rulemakings affecting trading participants, statements from CFTC commissioners on policy matters or market conditions, announcements of trading halts or market actions, updates on agency initiatives or priorities, and findings from CFTC market surveillance or research. Readers will encounter official CFTC announcements of enforcement decisions, regulatory guidance and rule changes, commissioner statements on derivatives-market policy and conditions, and statements on market-related matters.

All releases represent official CFTC communications and carry institutional authority. The press-release index serves as the authoritative source for CFTC enforcement decisions, regulatory rulemakings, policy announcements, and market-related statements affecting U.S. derivatives markets.

_Model-written orientation, generated 2026-08-04 by haiku, prompt version 1. It may draw on general knowledge of public institutions and is not official-record content._

## Identity and registry record

| Field | Value |
|---|---|
| Registry id | `cftc-press` |
| Agency / parent organization | Independent agency |
| Branch | executive |
| Type | HTML index |
| Status | active |
| Tier | 2 |
| URL (home) | https://www.cftc.gov/PressRoom/PressReleases |
| URL (index) | https://www.cftc.gov/PressRoom/PressReleases |
| Registered | 2026-07-26 |
| Registry notes | Probed 2026-07-26: index reachable (HTTP 200), no RSS/Atom feed found or autodiscovered. Re-probed 2026-07-31: HTTP 200, robots allows, still no feed. ACTIVATED 2026-07-31 with the html-index adapter. Gate 3: the press-release index is an HTML table of 37 releases — roughly five months of output at CFTC's few-per-week rate — and every row states its date twice, as a <time datetime> and as visible 07/31/2026 text, so the whole table is agency-dated and nothing is dated by observation. The stored text is the row itself (headline plus release number, ~20 chars); the release body is on the linked page and is deliberately not fetched (mode feed-only, one request per poll), because section 6 renders the attributed title and citation and nothing more. Depth is generous enough that pagination is not a risk here. |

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

**quiet** — Most recent item 2026-12-22, 10 days ago (quiet past 7 days).

This label has held since 2026-12-30T05:08:00Z (UTC) and was last re-checked 2027-01-01T04:46:49Z (UTC).

Counts are of our own requests, retries included. A 4xx or 5xx is the server declining to return content — that may be load, maintenance, on-demand generation, or a limit the publisher sets, and we cannot tell which from outside. Nothing here is a measurement of the publisher.

## Ingestion statistics

These figures describe this project's ingestion of this source — items we recorded and requests we made — and nothing else. They are not a measurement of the publisher.

### Last 24 hours

Last 24 hours: 24 request(s) (24 answered, 0 returned no content) · no items ingested

### Last 14 days

| Measure | Value |
|---|---|
| Items ingested | 3 in 14 days (0.21 per day) · most recent 2026-12-22 |
| Content length | 105 characters average, 118 median (shortest 59, longest 137) |
| Delivery mode | feed-only — the feed's own summary — the source publishes no more than this through this channel |
| Our requests to www.cftc.gov | 330 request(s) · 330 answered · 0 declined (4xx) · 0 server declined (5xx) · 0 no response — 0.0% returned no content |

last answered request 2027-01-01T05:00:18.735+00:00 UTC.

Most recent item 2026-12-22, 10 days ago (quiet past 7 days).

### All time

- **Our requests to www.cftc.gov, all time (since 2026-08-01):** 4,020 request(s) · 4,020 answered · 0 returned no content

Request counts begin 2026-07-30, the day this service went into production; earlier development-machine traffic is excluded. Counts before 2026-08-03 include unmarked source-probe traffic; probes are labeled and excluded thereafter. Robots.txt checks, about one a day per host, are left out of these figures and of every health label: they fetch no publication, so a source's health rests on the requests that fetch its publications. They are still logged and counted against our request budget.

### Last 30 days, day by day

Each day runs midnight to midnight on Eastern time (Washington, D.C.), the publication day the digests use; the stored request stamps remain UTC.

| Day | Items ingested | Requests to www.cftc.gov | Mean response time (ms) |
|---|---|---|---|
| 2026-12-03 | 1 | 24 | 70 |
| 2026-12-04 | 1 | 25 | 62 |
| 2026-12-05 | 0 | 25 | 57 |
| 2026-12-06 | 0 | 25 | 57 |
| 2026-12-07 | 1 | 25 | 59 |
| 2026-12-08 | 0 | 24 | 70 |
| 2026-12-09 | 0 | 25 | 64 |
| 2026-12-10 | 0 | 26 | 72 |
| 2026-12-11 | 0 | 27 | 75 |
| 2026-12-12 | 0 | 25 | 52 |
| 2026-12-13 | 0 | 25 | 55 |
| 2026-12-14 | 1 | 25 | 92 |
| 2026-12-15 | 1 | 25 | 74 |
| 2026-12-16 | 0 | 25 | 60 |
| 2026-12-17 | 1 | 25 | 78 |
| 2026-12-18 | 0 | 25 | 74 |
| 2026-12-19 | 0 | 26 | 56 |
| 2026-12-20 | 0 | 27 | 65 |
| 2026-12-21 | 0 | 25 | 66 |
| 2026-12-22 | 3 | 25 | 61 |
| 2026-12-23 | 0 | 25 | 56 |
| 2026-12-24 | 0 | 25 | 50 |
| 2026-12-25 | 0 | 26 | 53 |
| 2026-12-26 | 0 | 25 | 51 |
| 2026-12-27 | 0 | 25 | 51 |
| 2026-12-28 | 0 | 25 | 52 |
| 2026-12-29 | 0 | 26 | 71 |
| 2026-12-30 | 0 | 25 | 73 |
| 2026-12-31 | 0 | 24 | 58 |
| 2027-01-01 | 0 | 1 | 134 |

## Our ingestion assessment

**Model-written ingestion assessment**

We ingest the CFTC Press Releases index through the html-index adapter in feed-only mode, reading one HTML listing fetch per poll and no release pages. The source was activated on 2026-07-31. Each table row states its date both as a machine-readable datetime and as visible text, so every entry is dated by the publisher. The stored text is the row itself, a headline with its release number, and the linked release body is not fetched. Over the 14-day window we measured 3 items at 0.21 per day, the most recent dated 2026-12-22, and health reads quiet with 9 days since the last item. Stored text averages 105 characters, with a median of 118 and a range of 59 to 137. Of 331 requests to www.cftc.gov, all were answered and none returned no content. The registry notes record a table of about 37 releases. Compared with the 2026-12-02 assessment, which recorded 5 items at 0.36 per day with the most recent dated 2026-12-01, the window count fell from 5 to 3, the rate fell to 0.21 per day, the most recent date advanced to 2026-12-22, the average text length rose from 98 to 105 characters, and the request count rose from 330 to 331, all answered. Health moved from delivering to quiet.

_Model-written assessment of our own ingestion, generated 2026-12-31 by haiku, prompt version 1, trigger: health-change. It restates our measured figures and is not official-record content._
