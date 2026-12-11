<!-- Markdown twin of https://fapd.info/sources/cfpb-newsroom.html · Free Agentic Publication Digester -->
> This is the Markdown form of https://fapd.info/sources/cfpb-newsroom.html. Content is licensed CC BY 4.0
> (credit "FAPD — Free Agentic Publication Digester"); quoted official government
> text is public domain. For factual claims, cite the official source each item
> links to. Canonical source: `sources/registry.yaml (id: cfpb-newsroom)` in https://github.com/davidkarnowski/free-agentic-publication-digester.

# CFPB Newsroom

active · ingestion health: delivering · Executive · Tier 2 · RSS feed · Independent agency

Official site: https://www.consumerfinance.gov/about-us/newsroom/ · All sources: [sources.md](../sources.md)

## What this source is

The Consumer Financial Protection Bureau regulates consumer financial products and services. Its newsroom carries press releases and statements on rules, supervision, and enforcement actions; in 2026 it has posted about one item a month.

**Model-written orientation**

The Consumer Financial Protection Bureau regulates consumer financial products and services, publishing press releases and statements on rules, enforcement actions, and supervision.

The Consumer Financial Protection Bureau (CFPB) is an independent federal agency created by the Dodd-Frank Act to regulate consumer financial products and services. The bureau writes rules, supervises financial institutions, and enforces federal consumer financial law to protect consumers from unfair, deceptive, or abusive practices. Its authority covers a broad range of financial services including mortgages, credit cards, bank accounts, payday loans, debt collection, credit reporting, and other consumer credit and payment products. The CFPB has supervisory authority over large banks and nonbanks that offer consumer financial products or services, and it works with federal and state regulators to oversee the financial institutions under its jurisdiction. The bureau's newsroom publishes press releases and statements on the agency's enforcement actions, proposed and final rules, supervision activities, and other significant agency developments, typically at a low frequency of about one item per month. Enforcement actions may include settlements requiring institutions to refund consumers, cease certain practices, pay civil money penalties, or implement compliance improvements. Rules issued by the bureau set requirements for how financial institutions may treat consumers and what disclosures or protections are required. Supervision activities focus on examining institutions for compliance with consumer protection law. In this digest you will see CFPB press releases and statements describing recently announced enforcement actions, proposed or finalized rules, supervisory findings, and other agency actions or initiatives. Each release provides context for the action or rule, the legal basis for the agency's authority, and the specific practices or issues addressed. Readers interested in consumer finance, financial regulation, or consumer protection will find the CFPB's releases a direct source for the agency's actions and policy positions.

_Model-written orientation, generated 2026-10-06 by haiku, prompt version 1. It may draw on general knowledge of public institutions and is not official-record content._

## Identity and registry record

| Field | Value |
|---|---|
| Registry id | `cfpb-newsroom` |
| Agency / parent organization | Independent agency |
| Branch | executive |
| Type | RSS feed |
| Status | active |
| Tier | 2 |
| URL (feed) | https://www.consumerfinance.gov/about-us/newsroom/feed/ |
| URL (home) | https://www.consumerfinance.gov/about-us/newsroom/ |
| Registered | 2026-07-26 |
| Registry notes | Probed 2026-07-26: index reachable (HTTP 200), no RSS/Atom feed found or autodiscovered — HTML index diffing required. Probed 2026-07-31 (from the operator machine, outside the server's daily budget): reachable, HTTP 200, robots allows, but no machine-readable feed is advertised — ingestion waits on an html-index adapter, not on the publisher. Phase 5, 2026-07-31: the html-index adapter now exists and was run against this source's captured index bytes. Against the 2026-07-31 capture it reads listing has 81 article link(s); 1 dated inside the 7-day lookback, 19 dated outside it, 61 skipped for no readable date, and the entries it lists carry the publisher's own dates. Activation awaits the operator's polling-cadence decision (the agency class holds 500 requests a day). ACTIVATED 2026-10-05 (operator) on https://www.consumerfinance.gov/about-us/newsroom/feed/. CFPB's published site source (the cfgov feeds module) serves a feed at <page>/feed/ for every filterable list page, with a GUID built from the page's internal id, so identity survives a URL change. Probed 2026-10-04 through FAPD's identified probe client. Re-verified 2026-10-05 from the operator machine as a brief test, outside the server's budget, through FAPD's identified probe client (robots allows, no crawl-delay, no Retry-After, HTTP 200): 22 items, 22/22 with GUID and date; newest 2026-10-02, the same five newest dates the listing page shows, so the feed is current. Sample release extracted at 5,804 characters; descriptions are ~180-character teasers, so full mode. Coverage (gate 3): the feed reaches back to 2025-02 and holds about one release a month in 2026, so expect most days to list nothing. The first poll fetches the 21 older releases once, and they sort to backfill. Not activated with it: the enforcement-actions feed (/enforcement/actions/feed/), which held nothing newer than 2025-09-22 on 2026-10-05, is not in date order, and states dates whose meaning (filing or last update) is unconfirmed. |

## How we ingest it

| Term | Description |
|---|---|
| Channel | RSS feed |
| Method | Polls the newsroom RSS feed via AgencyClient, then fetches each new release for full text (mode full). |
| Poll cadence | about every 60 minutes while the collector runs |
| Request budget | the agency class: at most 3,000 requests per day shared across every agency web source, counted from the fetch log (failed requests count too) |
| Politeness | robots.txt is honored as observed — including each host's crawl-delay, exactly — and every request identifies itself as fapd/0.1 (Free Agentic Publication Digester; +https://fapd.info/bot.html; contact: hustleyourcity@gmail.com); a refusal is recorded, never evaded |
| Capture and hash | captured raw content is hashed (SHA-256) into the day's committed provenance manifest, hash-chained day to day (PROVENANCE.md) |

## Ingestion health

**delivering** — 2 item(s) in the last 14 days; most recent 2026-12-10; 0 of 329 request(s) to www.consumerfinance.gov returned no content.

This label has held since 2026-12-11T02:16:24Z (UTC) and was last re-checked 2026-12-11T04:48:15Z (UTC).

Counts are of our own requests, retries included. A 4xx or 5xx is the server declining to return content — that may be load, maintenance, on-demand generation, or a limit the publisher sets, and we cannot tell which from outside. Nothing here is a measurement of the publisher.

## Ingestion statistics

These figures describe this project's ingestion of this source — items we recorded and requests we made — and nothing else. They are not a measurement of the publisher.

### Last 24 hours

Last 24 hours: 27 request(s) (27 answered, 0 returned no content) · 1 item(s) ingested

### Last 14 days

| Measure | Value |
|---|---|
| Items ingested | 2 in 14 days (0.14 per day) · most recent 2026-12-10 |
| Content length | 5,557 characters average, 5,557 median (shortest 5,176, longest 5,938) |
| Delivery mode | full — full article text, fetched from the item's own page |
| Our requests to www.consumerfinance.gov | 329 request(s) · 329 answered · 0 declined (4xx) · 0 server declined (5xx) · 0 no response — 0.0% returned no content |

last answered request 2026-12-11T05:00:14.700+00:00 UTC.

2 item(s) in the last 14 days; most recent 2026-12-10; 0 of 329 request(s) to www.consumerfinance.gov returned no content.

### All time

- **Our requests to www.consumerfinance.gov, all time (since 2026-10-05):** 1,703 request(s) · 1,703 answered · 0 returned no content

Request counts begin 2026-07-30, the day this service went into production; earlier development-machine traffic is excluded. Counts before 2026-08-03 include unmarked source-probe traffic; probes are labeled and excluded thereafter. Robots.txt checks, about one a day per host, are left out of these figures and of every health label: they fetch no publication, so a source's health rests on the requests that fetch its publications. They are still logged and counted against our request budget.

### Last 30 days, day by day

Each day runs midnight to midnight on Eastern time (Washington, D.C.), the publication day the digests use; the stored request stamps remain UTC.

| Day | Items ingested | Requests to www.consumerfinance.gov | Mean response time (ms) |
|---|---|---|---|
| 2026-11-12 | 0 | 30 | 171 |
| 2026-11-13 | 0 | 26 | 155 |
| 2026-11-14 | 0 | 25 | 125 |
| 2026-11-15 | 0 | 25 | 224 |
| 2026-11-16 | 0 | 26 | 196 |
| 2026-11-17 | 0 | 25 | 111 |
| 2026-11-18 | 0 | 24 | 189 |
| 2026-11-19 | 0 | 24 | 180 |
| 2026-11-20 | 0 | 25 | 190 |
| 2026-11-21 | 0 | 26 | 165 |
| 2026-11-22 | 0 | 24 | 146 |
| 2026-11-23 | 0 | 25 | 208 |
| 2026-11-24 | 1 | 27 | 107 |
| 2026-11-25 | 2 | 29 | 113 |
| 2026-11-26 | 0 | 25 | 119 |
| 2026-11-27 | 0 | 25 | 209 |
| 2026-11-28 | 0 | 25 | 81 |
| 2026-11-29 | 0 | 24 | 77 |
| 2026-11-30 | 0 | 25 | 92 |
| 2026-12-01 | 0 | 25 | 147 |
| 2026-12-02 | 1 | 27 | 132 |
| 2026-12-03 | 0 | 24 | 227 |
| 2026-12-04 | 0 | 26 | 142 |
| 2026-12-05 | 0 | 25 | 135 |
| 2026-12-06 | 0 | 25 | 130 |
| 2026-12-07 | 0 | 25 | 234 |
| 2026-12-08 | 0 | 25 | 130 |
| 2026-12-09 | 0 | 25 | 146 |
| 2026-12-10 | 1 | 27 | 182 |
| 2026-12-11 | 0 | 1 | 286 |

## Our ingestion assessment

**Model-written ingestion assessment**

We ingest CFPB Newsroom from its RSS feed, fetching each new release's full text from its own page. The registry notes record that probes of the newsroom index in July 2026 found no machine-readable feed, and the source was activated on the feed on 2026-10-05. In the 14-day window we measured two items at 0.14 per day, the most recent dated 2026-12-10, with lengths from 5,176 to 5,938 characters and an average of 5,557. The feed is requested about once an hour. Of 329 requests to www.consumerfinance.gov, none returned no content, and health reads delivering. The registry notes that the enforcement-actions feed is not ingested, because it is not in date order and the meaning of its dates is unconfirmed. Compared with the 2026-11-25 assessment, which recorded one item dated 2026-11-24 at an average of 8,403 characters, the item count has risen to two, the most recent date has moved to 2026-12-10, and the average length has fallen to 5,557 characters. Health reads delivering in both assessments.

_Model-written assessment of our own ingestion, generated 2026-12-11 by haiku, prompt version 1, trigger: health-change. It restates our measured figures and is not official-record content._
