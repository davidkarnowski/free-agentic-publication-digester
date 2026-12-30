<!-- Markdown twin of https://fapd.info/sources/gao-reports.html · Free Agentic Publication Digester -->
> This is the Markdown form of https://fapd.info/sources/gao-reports.html. Content is licensed CC BY 4.0
> (credit "FAPD — Free Agentic Publication Digester"); quoted official government
> text is public domain. For factual claims, cite the official source each item
> links to. Canonical source: `sources/registry.yaml (id: gao-reports)` in https://github.com/davidkarnowski/free-agentic-publication-digester.

# GAO Reports & Testimonies

active · ingestion health: delivering · Legislative · Tier 1 · RSS feed · Government Accountability Office

Official site: https://www.gao.gov/reports-testimonies · All sources: [sources.md](../sources.md)

## What this source is

The Government Accountability Office is Congress's audit and oversight arm. This RSS feed carries its reports and testimonies — program audits, evaluations, and legal decisions — with long report-summary descriptions (25 recent items, ~4,000 characters each; report pages extract at ~9,000 characters).

**Model-written orientation**

The Government Accountability Office serves as Congress's independent audit and investigative arm, publishing reports and testimonies on federal programs and operations. The digest draws from the GAO's RSS feed of reports and testimonies.

The Government Accountability Office (GAO) is an independent, nonpartisan agency of the federal government that serves Congress. GAO is often referred to as the investigative arm of Congress and the supreme audit institution of the federal government. The agency conducts comprehensive evaluations and audits of federal programs, policies, and operations; examines federal agency performance and effectiveness; provides legal opinions and decisions on government operations and authority; and conducts investigations into federal spending and program implementation.

GAO reports and testimonies cover a wide range of federal operations and concerns. Program audits examine the efficiency, effectiveness, and proper use of federal resources in specific government programs and initiatives. Performance evaluations assess how well federal agencies are implementing their mandates and serving their missions. Legal decisions and opinions address questions of federal authority, government operations, and compliance with federal law. GAO reports typically include detailed analyses, findings based on GAO's investigations and reviews, supporting evidence, and recommendations for agency action. Reports are written at varying levels of technical complexity and depth depending on their subject matter.

The digest draws from the GAO's official RSS feed, which publishes notices of new and updated reports and testimonies as they are released. Each RSS feed entry includes a summary of the report's content written by GAO, along with metadata identifying the subject matter, affected agencies, and the date of publication or most recent update. These summaries provide the essential content and context readers need to understand each report's significance and scope. GAO publishes reports as its work is completed and released, typically resulting in new items most business days throughout the year. Readers can expect to encounter rigorous, evidence-based analysis of federal agency performance and government operations.

_Model-written orientation, generated 2026-08-04 by haiku, prompt version 1. It may draw on general knowledge of public institutions and is not official-record content._

## Identity and registry record

| Field | Value |
|---|---|
| Registry id | `gao-reports` |
| Agency / parent organization | Government Accountability Office |
| Branch | legislative |
| Type | RSS feed |
| Status | active |
| Tier | 1 |
| URL (feed) | https://www.gao.gov/rss/reports.xml |
| URL (home) | https://www.gao.gov/reports-testimonies |
| Registered | 2026-07-26 |
| Registry notes | Probed 2026-07-26: RSS verified end-to-end — 25 items, avg description 4083 chars, sample article extracted (8987 chars text). robots.txt sets Crawl-delay: 420 in its User-agent: * block — the server's stated limit for all crawlers, honored without exception; that prices each article fetch at 7 minutes of wall clock. Posture decision 2026-07-28: feed-only (adapter rss-feed-only) — the ~4,000-char descriptions are GAO's own report summaries and carry the digest-relevant substance; the article page (~9,000 chars) adds mostly site furniture. Fewer requests, not faster ones. 16 bootstrap items ingested as full before the switch; later items are feed-only — both modes disclosed per item. Revisit if a report's summary proves insufficient (targeted single fetches remain possible within the delay). |

## How we ingest it

| Term | Description |
|---|---|
| Channel | RSS feed |
| Method | RSS poll via AgencyClient, feed metadata only (crawl-delay economics; see notes). |
| Adapter | rss-feed-only |
| Poll cadence | about every 60 minutes while the collector runs |
| Request budget | the agency class: at most 3,000 requests per day shared across every agency web source, counted from the fetch log (failed requests count too) |
| Politeness | robots.txt is honored as observed — including each host's crawl-delay, exactly — and every request identifies itself as fapd/0.1 (Free Agentic Publication Digester; +https://fapd.info/bot.html; contact: hustleyourcity@gmail.com); a refusal is recorded, never evaded |
| Capture and hash | captured raw content is hashed (SHA-256) into the day's committed provenance manifest, hash-chained day to day (PROVENANCE.md) |

## Ingestion health

**delivering** — 23 item(s) in the last 14 days; most recent 2026-12-29; 0 of 329 request(s) to www.gao.gov returned no content.

This label has held since 2026-10-27T04:09:39Z (UTC) and was last re-checked 2026-12-30T04:49:43Z (UTC).

Counts are of our own requests, retries included. A 4xx or 5xx is the server declining to return content — that may be load, maintenance, on-demand generation, or a limit the publisher sets, and we cannot tell which from outside. Nothing here is a measurement of the publisher.

## Ingestion statistics

These figures describe this project's ingestion of this source — items we recorded and requests we made — and nothing else. They are not a measurement of the publisher.

### Last 24 hours

Last 24 hours: 25 request(s) (25 answered, 0 returned no content) · 2 item(s) ingested

### Last 14 days

| Measure | Value |
|---|---|
| Items ingested | 23 in 14 days (1.64 per day) · most recent 2026-12-29 |
| Content length | 4,053 characters average, 4,035 median (shortest 2,901, longest 7,287) |
| Delivery mode | feed-only — the feed's own summary — the source publishes no more than this through this channel |
| Our requests to www.gao.gov | 329 request(s) · 329 answered · 0 declined (4xx) · 0 server declined (5xx) · 0 no response — 0.0% returned no content |

last answered request 2026-12-30T05:00:12.990+00:00 UTC.

23 item(s) in the last 14 days; most recent 2026-12-29; 0 of 329 request(s) to www.gao.gov returned no content.

### All time

- **Our requests to www.gao.gov, all time (since 2026-07-30):** 3,975 request(s) · 3,975 answered · 0 returned no content

Request counts begin 2026-07-30, the day this service went into production; earlier development-machine traffic is excluded. Counts before 2026-08-03 include unmarked source-probe traffic; probes are labeled and excluded thereafter. Robots.txt checks, about one a day per host, are left out of these figures and of every health label: they fetch no publication, so a source's health rests on the requests that fetch its publications. They are still logged and counted against our request budget.

### Last 30 days, day by day

Each day runs midnight to midnight on Eastern time (Washington, D.C.), the publication day the digests use; the stored request stamps remain UTC.

| Day | Items ingested | Requests to www.gao.gov | Mean response time (ms) |
|---|---|---|---|
| 2026-12-01 | 2 | 26 | 146 |
| 2026-12-02 | 0 | 25 | 175 |
| 2026-12-03 | 8 | 24 | 185 |
| 2026-12-04 | 0 | 25 | 176 |
| 2026-12-05 | 0 | 25 | 172 |
| 2026-12-06 | 0 | 25 | 211 |
| 2026-12-07 | 1 | 25 | 180 |
| 2026-12-08 | 5 | 25 | 176 |
| 2026-12-09 | 7 | 25 | 175 |
| 2026-12-10 | 4 | 26 | 227 |
| 2026-12-11 | 5 | 26 | 173 |
| 2026-12-12 | 0 | 25 | 172 |
| 2026-12-13 | 0 | 25 | 184 |
| 2026-12-14 | 2 | 25 | 198 |
| 2026-12-15 | 4 | 25 | 181 |
| 2026-12-16 | 9 | 25 | 188 |
| 2026-12-17 | 6 | 25 | 175 |
| 2026-12-18 | 8 | 26 | 110 |
| 2026-12-19 | 0 | 25 | 155 |
| 2026-12-20 | 0 | 28 | 208 |
| 2026-12-21 | 2 | 25 | 206 |
| 2026-12-22 | 5 | 25 | 180 |
| 2026-12-23 | 0 | 25 | 168 |
| 2026-12-24 | 0 | 24 | 183 |
| 2026-12-25 | 0 | 26 | 188 |
| 2026-12-26 | 0 | 25 | 188 |
| 2026-12-27 | 0 | 24 | 196 |
| 2026-12-28 | 0 | 25 | 191 |
| 2026-12-29 | 2 | 25 | 196 |
| 2026-12-30 | 0 | 1 | 391 |

## Our ingestion assessment

**Model-written ingestion assessment**

We ingest GAO Reports & Testimonies in feed-only mode through the RSS feed, following a 2026-07-28 posture decision recorded in the registry. Feed descriptions are used as the content, and article pages are not fetched; the registry records both modes per item, with 16 bootstrap items fetched in full before the switch. We honor the Crawl-delay of 420 seconds in the site's robots.txt. Over the 14-day window we measured 36 items at 2.57 per day, the most recent dated 2026-12-22, with descriptions averaging 3,729 characters (median 3,791, range 814 to 4,829). Daily activity recorded 2 items on 2026-12-21 and 5 on 2026-12-22, with none on the following days. All 330 requests to www.gao.gov were answered, with no client errors, server errors, or non-responses. Compared with the previous assessment of 2026-11-27, which recorded 29 items at 2.07 per day with the most recent dated 2026-11-23, the window count rose from 29 to 36, the rate rose to 2.57 per day, the most recent date advanced to 2026-12-22, and the average description length fell from 3,829 to 3,729 characters. Health reads delivering.

_Model-written assessment of our own ingestion, generated 2026-12-27 by haiku, prompt version 1, trigger: age-30d. It restates our measured figures and is not official-record content._
