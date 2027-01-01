<!-- Markdown twin of https://fapd.info/sources/ftc-newsroom.html · Free Agentic Publication Digester -->
> This is the Markdown form of https://fapd.info/sources/ftc-newsroom.html. Content is licensed CC BY 4.0
> (credit "FAPD — Free Agentic Publication Digester"); quoted official government
> text is public domain. For factual claims, cite the official source each item
> links to. Canonical source: `sources/registry.yaml (id: ftc-newsroom)` in https://github.com/davidkarnowski/free-agentic-publication-digester.

# FTC Press Releases

active · ingestion health: quiet · Executive · Tier 1 · RSS feed · Independent agency

Official site: https://www.ftc.gov/news-events/news/press-releases · All sources: [sources.md](../sources.md)

## What this source is

The Federal Trade Commission enforces antitrust and consumer-protection law. This RSS feed carries its press releases — complaints, settlements, rule actions, and consumer-refund programs — with paragraph-length descriptions (10 most recent items, ~500 characters each; article pages extract at ~9,000 characters).

**Model-written orientation**

The FTC publishes press releases announcing enforcement actions, settlements, and initiatives related to antitrust law and consumer protection.

The Federal Trade Commission is an independent agency responsible for enforcing federal antitrust statutes and consumer-protection laws. The FTC's authority extends to unfair methods of competition affecting commerce and unfair or deceptive acts or practices affecting consumers. The Commission's Bureau of Competition enforces the Sherman Act and the Clayton Act; the Bureau of Consumer Protection enforces statutes governing consumer transactions, privacy, data security, and unfair business practices.

The FTC's press-release channel announces enforcement actions and policy initiatives: civil complaints and settlements against firms accused of antitrust violations or unfair competition, consumer-protection enforcement against deceptive or unfair business practices, negotiated consent orders establishing remedies and behavioral requirements, civil penalties and monetary awards, and consumer redress or refund programs established through settlements.

Pressure releases summarize allegations against defendants, factual bases for enforcement actions, agreed remedies and behavioral requirements, monetary penalties imposed, and any consumer compensation programs or data-security enhancements mandated. Readers will encounter a range of enforcement matters including merger investigations and challenges, monopoly and exclusive-dealing enforcement, price-fixing and bid-rigging cases, privacy violations and data-security breaches, identity theft and fraud schemes, and violations of specific consumer-protection statutes. Each release provides an accessible overview of an enforcement action, with references to detailed complaint documents, consent orders, and factual records filed with the Commission and available through its website.

_Model-written orientation, generated 2026-08-04 by haiku, prompt version 1. It may draw on general knowledge of public institutions and is not official-record content._

## Identity and registry record

| Field | Value |
|---|---|
| Registry id | `ftc-newsroom` |
| Agency / parent organization | Independent agency |
| Branch | executive |
| Type | RSS feed |
| Status | active |
| Tier | 1 |
| URL (feed) | https://www.ftc.gov/feeds/press-release.xml |
| URL (home) | https://www.ftc.gov/news-events/news/press-releases |
| Registered | 2026-07-26 |
| Registry notes | Probed 2026-07-26: RSS verified end-to-end — 10 items, avg description 520 chars, sample article extracted (9347 chars text). |

## How we ingest it

| Term | Description |
|---|---|
| Channel | RSS feed |
| Method | Would poll the press-release RSS feed daily for new items. |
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

Last 24 hours: 25 request(s) (25 answered, 0 returned no content) · no items ingested

### Last 14 days

| Measure | Value |
|---|---|
| Items ingested | 4 in 14 days (0.29 per day) · most recent 2026-12-22 |
| Content length | 12,961 characters average, 12,115 median (shortest 11,612, longest 16,003) |
| Delivery mode | full — full article text, fetched from the item's own page |
| Our requests to www.ftc.gov | 334 request(s) · 334 answered · 0 declined (4xx) · 0 server declined (5xx) · 0 no response — 0.0% returned no content |

last answered request 2027-01-01T05:00:18.385+00:00 UTC.

Most recent item 2026-12-22, 10 days ago (quiet past 7 days).

### All time

- **Our requests to www.ftc.gov, all time (since 2026-07-30):** 4,152 request(s) · 4,127 answered · 25 returned no content

Request counts begin 2026-07-30, the day this service went into production; earlier development-machine traffic is excluded. Counts before 2026-08-03 include unmarked source-probe traffic; probes are labeled and excluded thereafter. Robots.txt checks, about one a day per host, are left out of these figures and of every health label: they fetch no publication, so a source's health rests on the requests that fetch its publications. They are still logged and counted against our request budget.

### Last 30 days, day by day

Each day runs midnight to midnight on Eastern time (Washington, D.C.), the publication day the digests use; the stored request stamps remain UTC.

| Day | Items ingested | Requests to www.ftc.gov | Mean response time (ms) |
|---|---|---|---|
| 2026-12-03 | 4 | 30 | 266 |
| 2026-12-04 | 0 | 24 | 249 |
| 2026-12-05 | 0 | 25 | 345 |
| 2026-12-06 | 0 | 25 | 235 |
| 2026-12-07 | 0 | 25 | 247 |
| 2026-12-08 | 0 | 25 | 257 |
| 2026-12-09 | 1 | 31 | 298 |
| 2026-12-10 | 1 | 30 | 314 |
| 2026-12-11 | 0 | 26 | 290 |
| 2026-12-12 | 0 | 26 | 245 |
| 2026-12-13 | 0 | 25 | 265 |
| 2026-12-14 | 0 | 25 | 312 |
| 2026-12-15 | 2 | 27 | 334 |
| 2026-12-16 | 2 | 27 | 344 |
| 2026-12-17 | 2 | 27 | 266 |
| 2026-12-18 | 0 | 25 | 186 |
| 2026-12-19 | 0 | 25 | 206 |
| 2026-12-20 | 0 | 27 | 276 |
| 2026-12-21 | 1 | 26 | 276 |
| 2026-12-22 | 3 | 28 | 312 |
| 2026-12-23 | 0 | 25 | 233 |
| 2026-12-24 | 0 | 25 | 239 |
| 2026-12-25 | 0 | 26 | 229 |
| 2026-12-26 | 0 | 25 | 238 |
| 2026-12-27 | 0 | 25 | 296 |
| 2026-12-28 | 0 | 25 | 233 |
| 2026-12-29 | 0 | 26 | 245 |
| 2026-12-30 | 0 | 25 | 242 |
| 2026-12-31 | 0 | 25 | 239 |
| 2027-01-01 | 0 | 1 | 339 |

## Our ingestion assessment

**Model-written ingestion assessment**

We ingest FTC Press Releases from the press-release RSS feed in full mode, fetching each new item's own page for article text; feed descriptions average about 520 characters. In the 14-day window we measured 4 items at 0.29 per day, the most recent dated 2026-12-22, and health reads quiet with 9 days since the last item. Extracted article text averaged 12,961 characters (median 12,115, range 11,612 to 16,003). Of 334 requests to www.ftc.gov, all were answered and none returned no content. The collector shows no consecutive errors, and the registry notes record a verified end-to-end probe on 2026-07-26 and no delivery incident. Compared with the 2026-12-06 assessment, which recorded 8 items at 0.57 per day with the most recent dated 2026-12-03, the window count fell from 8 to 4, the rate fell to 0.29 per day, and the most recent item date advanced to 2026-12-22. Average article text length rose from 11,423 to 12,961 characters, and the request count moved from 335 to 334, all still returning content.

_Model-written assessment of our own ingestion, generated 2026-12-31 by haiku, prompt version 1, trigger: health-change. It restates our measured figures and is not official-record content._
