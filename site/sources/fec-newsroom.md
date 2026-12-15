<!-- Markdown twin of https://fapd.info/sources/fec-newsroom.html · Free Agentic Publication Digester -->
> This is the Markdown form of https://fapd.info/sources/fec-newsroom.html. Content is licensed CC BY 4.0
> (credit "FAPD — Free Agentic Publication Digester"); quoted official government
> text is public domain. For factual claims, cite the official source each item
> links to. Canonical source: `sources/registry.yaml (id: fec-newsroom)` in https://github.com/davidkarnowski/free-agentic-publication-digester.

# FEC Press Releases

active · ingestion health: delivering · Executive · Tier 1 · HTML index · Independent agency

Official site: https://www.fec.gov/updates/ · All sources: [sources.md](../sources.md)

## What this source is

The Federal Election Commission administers and enforces federal campaign-finance law. Its updates index carries press releases, commission meeting agendas, and closed enforcement matters, typically a few items per week.

**Model-written orientation**

Federal Election Commission updates on campaign finance enforcement, regulatory actions, and meeting notices.

The Federal Election Commission is an independent agency created by the Federal Election Campaign Act of 1971 to administer and enforce the federal campaign-finance laws that regulate money in elections. The Commission has six voting members appointed by the President and confirmed by the Senate. Its mandate includes interpreting the campaign-finance statutes, writing regulations and providing guidance, reviewing and disclosing campaign-finance reports, investigating potential violations of the law, and pursuing civil enforcement action against violators of federal election law.

The Commission's updates channel publishes an index of all official materials issued by the agency. Readers will find press releases announcing enforcement actions and closed investigation decisions, agendas and notices for Commission meetings where rules and policy are set, final and proposed regulations and official interpretive guidance for candidates and political committees, advisory opinions on specific campaign-finance questions, significant filings and disclosures, notices of proposed rulemaking, and other official Commission publications. The updates listing is comprehensive, reflecting all of the Commission's official outputs. The FDIC typically publishes a few items per week through this channel.

Materials in this feed serve candidates and political committees seeking to understand their legal obligations, election-law attorneys and compliance professionals, political consultants, media outlets covering elections, political-watchdog organizations, and the public interested in campaign finance regulation, enforcement, and transparency.

_Model-written orientation, generated 2026-09-29 by haiku, prompt version 1. It may draw on general knowledge of public institutions and is not official-record content._

## Identity and registry record

| Field | Value |
|---|---|
| Registry id | `fec-newsroom` |
| Agency / parent organization | Independent agency |
| Branch | executive |
| Type | HTML index |
| Status | active |
| Tier | 1 |
| URL (home) | https://www.fec.gov/updates/ |
| URL (index) | https://www.fec.gov/updates/ |
| Registered | 2026-07-26 |
| Registry notes | Probed 2026-07-26: index reachable (HTTP 200), no RSS/Atom feed found or autodiscovered — HTML index diffing required. Research 2026-07-28: the OpenFEC API (api.open.fec.gov, api.data.gov key we hold, 1,000 calls/hr documented) covers filings/candidates/committees and legal-enforcement data — a rung-1 complement to the press index, not a replacement for it. Probed 2026-07-31 (from the operator machine, outside the server's daily budget): reachable, HTTP 200, robots allows, but no machine-readable feed is advertised — ingestion waits on an html-index adapter, not on the publisher. Phase 5, 2026-07-31: the html-index adapter now exists and was run against this source's captured index bytes. Against the 2026-07-31 capture it reads listing has 54 article link(s); 2 dated inside the 7-day lookback, 21 dated outside it, 31 skipped for no readable date, and the entries it lists carry the publisher's own dates. Activation awaits the operator's polling-cadence decision (the agency class holds 500 requests a day). Probed live 2026-09-28 from the operator machine as a brief test, outside the server's budget (identified client, robots allows). ACTIVATED 2026-09-28 with the html-index adapter. Gate 3: 4 entries dated inside the 7-day lookback (2026-09-21..28). The updates listing is broader than press releases: that day it carried compliance tips, a weekly digest and filing reminders, all the Commission's own publications, and all are read. A press-release-only view was the earlier plan and was not probed. Under-coverage: the listing's first page only, so more new entries between two hourly polls than the page holds would not be seen; entries the parser cannot date are dropped, never observation-dated. |

## How we ingest it

| Term | Description |
|---|---|
| Channel | HTML index |
| Method | html-index adapter via AgencyClient — one listing fetch per poll, no article fetches (mode feed-only). Reads the whole updates listing, not press releases alone. |
| Adapter | html-index |
| Poll cadence | about every 60 minutes while the collector runs |
| Request budget | the agency class: at most 3,000 requests per day shared across every agency web source, counted from the fetch log (failed requests count too) |
| Politeness | robots.txt is honored as observed — including each host's crawl-delay, exactly — and every request identifies itself as fapd/0.1 (Free Agentic Publication Digester; +https://fapd.info/bot.html; contact: hustleyourcity@gmail.com); a refusal is recorded, never evaded |
| Capture and hash | captured raw content is hashed (SHA-256) into the day's committed provenance manifest, hash-chained day to day (PROVENANCE.md) |

## Ingestion health

**delivering** — 6 item(s) in the last 14 days; most recent 2026-12-14; 0 of 330 request(s) to www.fec.gov returned no content.

This label has held since 2026-09-28T18:49:43Z (UTC) and was last re-checked 2026-12-15T04:55:48Z (UTC).

Counts are of our own requests, retries included. A 4xx or 5xx is the server declining to return content — that may be load, maintenance, on-demand generation, or a limit the publisher sets, and we cannot tell which from outside. Nothing here is a measurement of the publisher.

## Ingestion statistics

These figures describe this project's ingestion of this source — items we recorded and requests we made — and nothing else. They are not a measurement of the publisher.

### Last 24 hours

Last 24 hours: 25 request(s) (25 answered, 0 returned no content) · 1 item(s) ingested

### Last 14 days

| Measure | Value |
|---|---|
| Items ingested | 6 in 14 days (0.43 per day) · most recent 2026-12-14 |
| Content length | 228 characters average, 274 median (shortest 38, longest 360) |
| Delivery mode | feed-only — the feed's own summary — the source publishes no more than this through this channel |
| Our requests to www.fec.gov | 330 request(s) · 330 answered · 0 declined (4xx) · 0 server declined (5xx) · 0 no response — 0.0% returned no content |

last answered request 2026-12-15T05:00:14.015+00:00 UTC.

6 item(s) in the last 14 days; most recent 2026-12-14; 0 of 330 request(s) to www.fec.gov returned no content.

### All time

- **Our requests to www.fec.gov, all time (since 2026-09-28):** 1,967 request(s) · 1,967 answered · 0 returned no content

Request counts begin 2026-07-30, the day this service went into production; earlier development-machine traffic is excluded. Counts before 2026-08-03 include unmarked source-probe traffic; probes are labeled and excluded thereafter. Robots.txt checks, about one a day per host, are left out of these figures and of every health label: they fetch no publication, so a source's health rests on the requests that fetch its publications. They are still logged and counted against our request budget.

### Last 30 days, day by day

Each day runs midnight to midnight on Eastern time (Washington, D.C.), the publication day the digests use; the stored request stamps remain UTC.

| Day | Items ingested | Requests to www.fec.gov | Mean response time (ms) |
|---|---|---|---|
| 2026-11-16 | 1 | 26 | 89 |
| 2026-11-17 | 0 | 24 | 108 |
| 2026-11-18 | 0 | 25 | 355 |
| 2026-11-19 | 0 | 26 | 169 |
| 2026-11-20 | 1 | 24 | 87 |
| 2026-11-21 | 0 | 26 | 165 |
| 2026-11-22 | 0 | 25 | 162 |
| 2026-11-23 | 2 | 25 | 343 |
| 2026-11-24 | 0 | 26 | 170 |
| 2026-11-25 | 0 | 26 | 422 |
| 2026-11-26 | 0 | 25 | 432 |
| 2026-11-27 | 1 | 26 | 1242 |
| 2026-11-28 | 0 | 25 | 1626 |
| 2026-11-29 | 0 | 24 | 255 |
| 2026-11-30 | 1 | 25 | 959 |
| 2026-12-01 | 0 | 25 | 653 |
| 2026-12-02 | 1 | 25 | 909 |
| 2026-12-03 | 1 | 25 | 724 |
| 2026-12-04 | 1 | 25 | 1086 |
| 2026-12-05 | 0 | 25 | 1098 |
| 2026-12-06 | 0 | 25 | 1562 |
| 2026-12-07 | 1 | 25 | 966 |
| 2026-12-08 | 0 | 26 | 520 |
| 2026-12-09 | 0 | 25 | 549 |
| 2026-12-10 | 0 | 26 | 181 |
| 2026-12-11 | 1 | 27 | 396 |
| 2026-12-12 | 0 | 25 | 177 |
| 2026-12-13 | 0 | 25 | 162 |
| 2026-12-14 | 1 | 25 | 166 |
| 2026-12-15 | 0 | 1 | 181 |

## Our ingestion assessment

**Model-written ingestion assessment**

We ingest the Federal Election Commission updates listing through an HTML index adapter, with one listing fetch per poll and no article pages fetched (feed-only mode). No machine-readable feed is advertised, so the listing is diffed. The registry notes record that the listing carries Commission press releases, meeting agendas, closed enforcement matters, compliance tips, a weekly digest and filing reminders, and that we read all of these with the publisher's own dates. Over the 14-day window we recorded 5 items, most recently dated 2026-11-27, at 0.36 per day, with a median of 290 characters and an average of 213. Entries the parser cannot date are dropped rather than dated by observation, and the listing shows its first page only. All 330 requests to www.fec.gov were answered, with none failing, and the registry notes record no delivery incidents. Since the previous assessment on 2026-10-30, which recorded 5 items with the most recent dated 2026-10-23, the item count is unchanged, the most recent date has moved to 2026-11-27, average length has fallen from 261 to 213 characters, and requests have risen from 327 to 330, all answered.

_Model-written assessment of our own ingestion, generated 2026-11-29 by haiku, prompt version 1, trigger: age-30d. It restates our measured figures and is not official-record content._
