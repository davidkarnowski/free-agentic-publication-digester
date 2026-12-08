<!-- Markdown twin of https://fapd.info/sources/occ-bulletins.html · Free Agentic Publication Digester -->
> This is the Markdown form of https://fapd.info/sources/occ-bulletins.html. Content is licensed CC BY 4.0
> (credit "FAPD — Free Agentic Publication Digester"); quoted official government
> text is public domain. For factual claims, cite the official source each item
> links to. Canonical source: `sources/registry.yaml (id: occ-bulletins)` in https://github.com/davidkarnowski/free-agentic-publication-digester.

# OCC Bulletins

active · ingestion health: delivering · Executive · Tier 2 · RSS feed · Department of the Treasury

Official site: https://www.occ.gov/rss/index-rss.html · All sources: [sources.md](../sources.md)

## What this source is

The Office of the Comptroller of the Currency's bulletins are its numbered supervisory issuances to national banks and federal savings associations: guidance, handbook revisions, rescissions, and notices of rulemaking. They are a separate series from its news releases, typically several a month.

**Model-written orientation**

The Office of the Comptroller of the Currency issues numbered bulletins as supervisory guidance to national banks and federal savings associations, covering regulatory requirements and policy changes.

The Office of the Comptroller of the Currency's bulletins are its formal supervisory issuances to the national banks and federal savings associations it regulates. Bulletins differ from press releases in that they communicate requirements, guidance, and policy directly to institutions under the OCC's jurisdiction rather than announcing actions already taken. The bulletins are numbered sequentially and cover a wide range of supervisory topics including updates to regulations, interpretations of law, new guidance on emerging risks, handbook revisions that reflect current policy, notices regarding rulemakings, and rescissions of prior guidance that are no longer in effect. The OCC issues bulletins as a primary method of communicating expectations and requirements to the banking institutions it supervises, and they are typically several per month. Bulletins may address topics such as capital requirements, asset quality expectations, management of specific types of risk, cybersecurity standards, anti-money-laundering compliance, consumer compliance, and fair lending. Some bulletins implement new federal regulations; others reflect the agency's own supervisory judgment about prudent banking practices. In this digest you will see OCC bulletins that were issued within the displayed time period. Each bulletin carries its title, number, date, and the full text of the bulletin itself. Readers interested in banking regulation, supervisory expectations for national banks, or changes in OCC policy will find the bulletins a direct source for regulatory guidance as issued by the regulator. The bulletins are sometimes referenced or summarized in the financial press, but the full official text appears in this digest.

_Model-written orientation, generated 2026-10-06 by haiku, prompt version 1. It may draw on general knowledge of public institutions and is not official-record content._

## Identity and registry record

| Field | Value |
|---|---|
| Registry id | `occ-bulletins` |
| Agency / parent organization | Department of the Treasury |
| Branch | executive |
| Type | RSS feed |
| Status | active |
| Tier | 2 |
| URL (feed) | https://www.occ.gov/rss/occ_bulletins.xml |
| URL (home) | https://www.occ.gov/rss/index-rss.html |
| Registered | 2026-10-05 |
| Registry notes | Registered and ACTIVATED 2026-10-05 (operator), from the 2026-10-04 source research: OCC's RSS index page lists a Bulletins feed beside News Releases. Probed 2026-10-04 through FAPD's identified probe client. Re-verified 2026-10-05 from the operator machine as a brief test, outside the server's budget, through FAPD's identified probe client (robots allows, no crawl-delay, no Retry-After, HTTP 200): 10 items, 10/10 dated in RFC 822 form without a weekday, no GUIDs (identity is the bulletin link, which carries the year and bulletin number). Newest item 2026-09-30; its own page states the same date; the sample bulletin extracted at 6,333 characters. Coverage (gate 3): 10 items spanned 2026-08-27 to 09-30 (seven in September), well inside the feed's depth at an hourly poll; descriptions are ~390-character summaries, so full mode. Overlap: an OCC rulemaking also appears in the Federal Register, which govinfo-fr already collects; the two are separate documents (the bulletin is OCC's notice to banks), not merged. |

## How we ingest it

| Term | Description |
|---|---|
| Channel | RSS feed |
| Method | Polls OCC's Bulletins RSS feed via AgencyClient, then fetches each new bulletin for full text (mode full). The feed carries no GUIDs, so identity is the bulletin link. |
| Poll cadence | about every 60 minutes while the collector runs |
| Request budget | the agency class: at most 3,000 requests per day shared across every agency web source, counted from the fetch log (failed requests count too) |
| Politeness | robots.txt is honored as observed — including each host's crawl-delay, exactly — and every request identifies itself as fapd/0.1 (Free Agentic Publication Digester; +https://fapd.info/bot.html; contact: hustleyourcity@gmail.com); a refusal is recorded, never evaded |
| Capture and hash | captured raw content is hashed (SHA-256) into the day's committed provenance manifest, hash-chained day to day (PROVENANCE.md) |

## Ingestion health

**delivering** — 4 item(s) in the last 14 days; most recent 2026-12-02; 0 of 669 request(s) to www.occ.gov returned no content.

This label has held since 2026-11-06T16:29:25Z (UTC) and was last re-checked 2026-12-08T04:54:28Z (UTC).

Counts are of our own requests, retries included. A 4xx or 5xx is the server declining to return content — that may be load, maintenance, on-demand generation, or a limit the publisher sets, and we cannot tell which from outside. Nothing here is a measurement of the publisher.

## Ingestion statistics

These figures describe this project's ingestion of this source — items we recorded and requests we made — and nothing else. They are not a measurement of the publisher.

### Last 24 hours

Last 24 hours: 50 request(s) (50 answered, 0 returned no content) · no items ingested

### Last 14 days

| Measure | Value |
|---|---|
| Items ingested | 4 in 14 days (0.29 per day) · most recent 2026-12-02 |
| Content length | 8,743 characters average, 6,230 median (shortest 5,499, longest 17,015) |
| Delivery mode | full — full article text, fetched from the item's own page |
| Our requests to www.occ.gov | 669 request(s) · 669 answered · 0 declined (4xx) · 0 server declined (5xx) · 0 no response — 0.0% returned no content |

last answered request 2026-12-08T05:00:15.026+00:00 UTC; this host serves 2 registered sources, so these figures are host-wide.

4 item(s) in the last 14 days; most recent 2026-12-02; 0 of 669 request(s) to www.occ.gov returned no content.

### All time

- **Our requests to www.occ.gov, all time (since 2026-10-05):** 3,264 request(s) · 3,263 answered · 1 returned no content

This host serves 2 registered sources, so these figures are host-wide.

Request counts begin 2026-07-30, the day this service went into production; earlier development-machine traffic is excluded. Counts before 2026-08-03 include unmarked source-probe traffic; probes are labeled and excluded thereafter. Robots.txt checks, about one a day per host, are left out of these figures and of every health label: they fetch no publication, so a source's health rests on the requests that fetch its publications. They are still logged and counted against our request budget.

### Last 30 days, day by day

Each day runs midnight to midnight on Eastern time (Washington, D.C.), the publication day the digests use; the stored request stamps remain UTC.

| Day | Items ingested | Requests to www.occ.gov (host-wide) | Mean response time (ms) |
|---|---|---|---|
| 2026-11-09 | 0 | 52 | 217 |
| 2026-11-10 | 1 | 51 | 220 |
| 2026-11-11 | 0 | 50 | 227 |
| 2026-11-12 | 0 | 61 | 211 |
| 2026-11-13 | 1 | 54 | 206 |
| 2026-11-14 | 0 | 50 | 206 |
| 2026-11-15 | 0 | 50 | 206 |
| 2026-11-16 | 0 | 50 | 265 |
| 2026-11-17 | 0 | 51 | 238 |
| 2026-11-18 | 0 | 53 | 216 |
| 2026-11-19 | 1 | 51 | 209 |
| 2026-11-20 | 0 | 52 | 202 |
| 2026-11-21 | 0 | 50 | 206 |
| 2026-11-22 | 0 | 50 | 202 |
| 2026-11-23 | 0 | 50 | 208 |
| 2026-11-24 | 0 | 52 | 217 |
| 2026-11-25 | 1 | 56 | 204 |
| 2026-11-26 | 0 | 50 | 209 |
| 2026-11-27 | 0 | 50 | 203 |
| 2026-11-28 | 0 | 50 | 206 |
| 2026-11-29 | 0 | 51 | 205 |
| 2026-11-30 | 0 | 52 | 207 |
| 2026-12-01 | 1 | 56 | 209 |
| 2026-12-02 | 2 | 51 | 205 |
| 2026-12-03 | 0 | 50 | 212 |
| 2026-12-04 | 0 | 51 | 207 |
| 2026-12-05 | 0 | 50 | 213 |
| 2026-12-06 | 0 | 50 | 206 |
| 2026-12-07 | 0 | 50 | 216 |
| 2026-12-08 | 0 | 2 | 250 |

## Our ingestion assessment

**Model-written ingestion assessment**

We ingest OCC Bulletins in full mode: we poll the RSS feed hourly and fetch each bulletin's text from its own page. The feed has no GUIDs, so items are identified by bulletin link, and its dates use RFC 822 form without a weekday. In the 14-day window we measured four items at 0.29 per day, the most recent dated 2026-12-02, with two items on that date in the daily breakdown. Lengths ranged from 5,499 to 17,015 characters, with a median of 6,230 and an average of 8,743. Of 669 requests to www.occ.gov, none returned no content, and health reads delivering. The registry notes that an OCC rulemaking can also appear in the Federal Register, which we collect separately; the bulletin and the Federal Register document are kept as separate items and not merged. Compared with the 2026-11-07 assessment, which counted two items at 0.14 per day with the most recent dated 2026-11-06 and an average of 6,068 characters, the window holds more items, the most recent date has moved forward to 2026-12-02, and the average length has risen to 8,743 characters. The 2026-11-01 assessment recorded one request out of 665 that received no response; the cause is not visible from our side.

_Model-written assessment of our own ingestion, generated 2026-12-08 by haiku, prompt version 1, trigger: age-30d. It restates our measured figures and is not official-record content._
