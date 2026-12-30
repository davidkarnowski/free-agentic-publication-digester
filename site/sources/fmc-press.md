<!-- Markdown twin of https://fapd.info/sources/fmc-press.html · Free Agentic Publication Digester -->
> This is the Markdown form of https://fapd.info/sources/fmc-press.html. Content is licensed CC BY 4.0
> (credit "FAPD — Free Agentic Publication Digester"); quoted official government
> text is public domain. For factual claims, cite the official source each item
> links to. Canonical source: `sources/registry.yaml (id: fmc-press)` in https://github.com/davidkarnowski/free-agentic-publication-digester.

# FMC Press Releases

active · ingestion health: quiet · Executive · Tier 3 · RSS feed · Independent agency

Official site: https://www.fmc.gov/category/news-articles/press-releases/ · All sources: [sources.md](../sources.md)

## What this source is

The Federal Maritime Commission regulates ocean shipping in U.S. foreign trade: carriers, marine terminals, and ocean transportation intermediaries. Its press releases announce enforcement actions, rulemakings, and commission decisions; volume is low, ten releases from January to July 2026.

**Model-written orientation**

The Federal Maritime Commission regulates ocean shipping in U.S. foreign trade, publishing press releases on enforcement actions, rulemakings, and commission decisions.

The Federal Maritime Commission (FMC) is an independent federal agency that regulates ocean shipping in U.S. foreign trade. The commission has authority over ocean shipping rates, service contracts, and practices; marine terminals; and ocean transportation intermediaries (freight forwarders and non-vessel-operating common carriers). The FMC's jurisdiction covers foreign and domestic ocean shipping affecting U.S. trade, including shipping to and from U.S. ports. The commission enforces the Shipping Act and related maritime law, oversees the licensing of ocean transportation intermediaries, and addresses disputes between shipping companies and shippers. The FMC has five commissioners and maintains area offices in major ports. The commission's press releases announce enforcement actions taken against ocean transportation companies for violations of law or regulation, notices of rulemakings and adopted rules, significant commission decisions in formal proceedings, and other agency activities. The volume of press releases is lower than at many federal agencies, with ten releases issued from January through July 2026. Enforcement actions may address practices such as service failures, rate violations, or discriminatory treatment of shippers. Rulemakings may cover topics such as tariff requirements, service contract terms, or marine terminal practices. In this digest you will see FMC press releases describing recently announced enforcement actions, adopted rules or rulemakings, significant commission decisions, and other significant agency actions. Each release provides context for the action or decision and the shipping or maritime practices at issue. Readers interested in maritime commerce, ocean shipping regulation, or international trade will find the FMC's releases a source for agency actions and policy decisions affecting the ocean shipping industry.

_Model-written orientation, generated 2026-10-06 by haiku, prompt version 1. It may draw on general knowledge of public institutions and is not official-record content._

## Identity and registry record

| Field | Value |
|---|---|
| Registry id | `fmc-press` |
| Agency / parent organization | Independent agency |
| Branch | executive |
| Type | RSS feed |
| Status | active |
| Tier | 3 |
| URL (feed) | https://www.fmc.gov/category/news-articles/press-releases/feed/ |
| URL (home) | https://www.fmc.gov/category/news-articles/press-releases/ |
| Registered | 2026-10-05 |
| Registry notes | Registered and ACTIVATED 2026-10-05 (operator), from the 2026-10-04 source research. Probed 2026-10-04 through FAPD's identified probe client. Re-verified 2026-10-05 from the operator machine as a brief test, outside the server's budget, through FAPD's identified probe client (robots allows, no crawl-delay, no Retry-After, HTTP 200): 10 items, 10/10 with GUID (the site's post id) and date; newest 2026-07-08, the same newest dates the press-release listing shows, so the feed is current and the Commission is quiet. Sample release extracted at 4,429 characters and its page states the feed's date; descriptions are ~680-character excerpts, so full mode. Coverage (gate 3): 10 items spanned 2026-01-26 to 07-08; expect most weeks to list nothing. The first poll fetches the ten releases once and they sort to backfill. |

## How we ingest it

| Term | Description |
|---|---|
| Channel | RSS feed |
| Method | Polls the press-release category RSS feed via AgencyClient, then fetches each new release for full text (mode full). |
| Poll cadence | about every 60 minutes while the collector runs |
| Request budget | the agency class: at most 3,000 requests per day shared across every agency web source, counted from the fetch log (failed requests count too) |
| Politeness | robots.txt is honored as observed — including each host's crawl-delay, exactly — and every request identifies itself as fapd/0.1 (Free Agentic Publication Digester; +https://fapd.info/bot.html; contact: hustleyourcity@gmail.com); a refusal is recorded, never evaded |
| Capture and hash | captured raw content is hashed (SHA-256) into the day's committed provenance manifest, hash-chained day to day (PROVENANCE.md) |

## Ingestion health

**quiet** — Most recent item 2026-12-18, 12 days ago (quiet past 7 days).

This label has held since 2026-12-26T05:05:14Z (UTC) and was last re-checked 2026-12-30T04:49:43Z (UTC).

Counts are of our own requests, retries included. A 4xx or 5xx is the server declining to return content — that may be load, maintenance, on-demand generation, or a limit the publisher sets, and we cannot tell which from outside. Nothing here is a measurement of the publisher.

## Ingestion statistics

These figures describe this project's ingestion of this source — items we recorded and requests we made — and nothing else. They are not a measurement of the publisher.

### Last 24 hours

Last 24 hours: 25 request(s) (25 answered, 0 returned no content) · no items ingested

### Last 14 days

| Measure | Value |
|---|---|
| Items ingested | 1 in 14 days (0.07 per day) · most recent 2026-12-18 |
| Content length | 1,636 characters average, 1,636 median (shortest 1,636, longest 1,636) |
| Delivery mode | full — full article text, fetched from the item's own page |
| Our requests to www.fmc.gov | 332 request(s) · 332 answered · 0 declined (4xx) · 0 server declined (5xx) · 0 no response — 0.0% returned no content |

last answered request 2026-12-30T05:00:13.517+00:00 UTC.

Most recent item 2026-12-18, 12 days ago (quiet past 7 days).

### All time

- **Our requests to www.fmc.gov, all time (since 2026-10-05):** 2,176 request(s) · 2,176 answered · 0 returned no content

Request counts begin 2026-07-30, the day this service went into production; earlier development-machine traffic is excluded. Counts before 2026-08-03 include unmarked source-probe traffic; probes are labeled and excluded thereafter. Robots.txt checks, about one a day per host, are left out of these figures and of every health label: they fetch no publication, so a source's health rests on the requests that fetch its publications. They are still logged and counted against our request budget.

### Last 30 days, day by day

Each day runs midnight to midnight on Eastern time (Washington, D.C.), the publication day the digests use; the stored request stamps remain UTC.

| Day | Items ingested | Requests to www.fmc.gov | Mean response time (ms) |
|---|---|---|---|
| 2026-12-01 | 0 | 26 | 200 |
| 2026-12-02 | 0 | 24 | 86 |
| 2026-12-03 | 0 | 26 | 88 |
| 2026-12-04 | 0 | 24 | 82 |
| 2026-12-05 | 0 | 25 | 81 |
| 2026-12-06 | 0 | 25 | 78 |
| 2026-12-07 | 0 | 25 | 85 |
| 2026-12-08 | 0 | 25 | 89 |
| 2026-12-09 | 0 | 25 | 77 |
| 2026-12-10 | 1 | 27 | 103 |
| 2026-12-11 | 0 | 27 | 155 |
| 2026-12-12 | 0 | 24 | 81 |
| 2026-12-13 | 0 | 26 | 80 |
| 2026-12-14 | 0 | 25 | 74 |
| 2026-12-15 | 0 | 26 | 83 |
| 2026-12-16 | 0 | 25 | 93 |
| 2026-12-17 | 0 | 25 | 146 |
| 2026-12-18 | 1 | 27 | 87 |
| 2026-12-19 | 0 | 26 | 80 |
| 2026-12-20 | 0 | 27 | 93 |
| 2026-12-21 | 0 | 25 | 104 |
| 2026-12-22 | 0 | 25 | 78 |
| 2026-12-23 | 0 | 24 | 84 |
| 2026-12-24 | 0 | 25 | 100 |
| 2026-12-25 | 0 | 27 | 85 |
| 2026-12-26 | 0 | 25 | 78 |
| 2026-12-27 | 0 | 25 | 87 |
| 2026-12-28 | 0 | 25 | 81 |
| 2026-12-29 | 0 | 25 | 100 |
| 2026-12-30 | 0 | 1 | 113 |

## Our ingestion assessment

**Model-written ingestion assessment**

We ingest FMC Press Releases from the press-release category RSS feed in full mode, fetching each new release's page for its full text, because feed descriptions are excerpts of about 680 characters. The source was activated on 2026-10-05, when the first poll fetched the ten listed releases from January to July 2026 once and sorted them to backfill. Over the 14-day window we recorded 1 item at 0.07 per day, measuring 1,636 characters and dated 2026-12-18. Of 333 requests to www.fmc.gov, all were answered and none returned no content. Daily activity for 2026-12-21 through 2026-12-27 recorded no items. Compared with the previous assessment of 2026-12-19, which recorded 2 items at 0.14 per day with an average of 1,736 characters, the window count fell from 2 to 1 and the rate from 0.14 to 0.07 per day, the most recent date is unchanged at 2026-12-18, and the request count is unchanged at 333. Health moved from delivering to quiet, with the most recent item 9 days old. The registry notes record no delivery incident.

_Model-written assessment of our own ingestion, generated 2026-12-27 by haiku, prompt version 1, trigger: health-change. It restates our measured figures and is not official-record content._
