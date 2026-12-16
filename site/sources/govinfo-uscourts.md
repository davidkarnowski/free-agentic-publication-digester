<!-- Markdown twin of https://fapd.info/sources/govinfo-uscourts.html · Free Agentic Publication Digester -->
> This is the Markdown form of https://fapd.info/sources/govinfo-uscourts.html. Content is licensed CC BY 4.0
> (credit "FAPD — Free Agentic Publication Digester"); quoted official government
> text is public domain. For factual claims, cite the official source each item
> links to. Canonical source: `sources/registry.yaml (id: govinfo-uscourts)` in https://github.com/davidkarnowski/free-agentic-publication-digester.

# U.S. Courts Opinions (USCOURTS)

active · ingestion health: degraded · Judicial · Tier 1 · govinfo collection · Federal judiciary

Official site: https://www.govinfo.gov/app/collection/USCOURTS · All sources: [sources.md](../sources.md)

## What this source is

The federal judiciary provides opinions to the Government Publishing Office through a partnership with the Administrative Office of the U.S. Courts. This collection carries opinions from ~140 participating appellate, district, bankruptcy, and national courts as case-shaped packages, posted with a lag after filing; it is participation-based, not the complete federal judicial record.

**Model-written orientation**

U.S. Courts Opinions collects decisions and opinions from approximately 140 federal appellate, district, bankruptcy, and specialized courts, published through the Government Publishing Office.

U.S. Courts Opinions represents the judicial branch's participation in the official publication ecosystem. Through a partnership with the Administrative Office of the U.S. Courts, federal judges' opinions are compiled and published by the Government Publishing Office. The collection includes decisions from appellate courts (circuit courts and the Supreme Court, where participated), district courts, bankruptcy courts, and specialized federal courts such as the Court of International Trade and the Court of Federal Claims.

The collection is participation-based, meaning it includes opinions from courts that actively submit them. Approximately 140 courts participate, covering most federal judicial activity. However, participation is not universal—some courts do not submit opinions to this system, and some opinions may not be published immediately or at all. This collection therefore represents a substantial but incomplete picture of federal judicial activity.

Within the judicial system, this collection serves as one of several opinion-publication channels. The Supreme Court publishes its opinions independently through multiple official and commercial channels. Federal appellate courts publish through this system and through other services. The Government Publishing Office collection standardizes publication and makes opinions available in a consistent format.

Opinions are published with a lag after filing—courts may take weeks to submit opinions to the Government Publishing Office, and the office requires time to process and publish them. As a result, an opinion listed today may have been filed and decided some days or weeks ago. The collection includes metadata on each opinion: the court, the parties, the date decided, the docket number, and a judge-authored summary.

In this digest, readers encounter federal court opinions when appellate decisions are issued on questions of national interest, district-court rulings on important cases, or specialized-court opinions on their respective domains (patents, international trade, federal employment claims, etc.). Each opinion is sourced from the official publication, meaning readers see the court's own account of the decision and its reasoning.

Readers should understand that this collection, while substantial, does not capture every federal court opinion issued. Some courts do not participate, and the lag between decision and publication means recent decisions may not yet appear. The digest carries a standing note acknowledging this—the opinions shown represent only those available through this source.

_Model-written orientation, generated 2026-08-04 by haiku, prompt version 1. It may draw on general knowledge of public institutions and is not official-record content._

## Identity and registry record

| Field | Value |
|---|---|
| Registry id | `govinfo-uscourts` |
| Agency / parent organization | Federal judiciary |
| Branch | judicial |
| Type | govinfo collection |
| Status | active |
| Tier | 1 |
| URL (collection) | https://www.govinfo.gov/app/collection/USCOURTS |
| Registered | 2026-07-26 |
| Registry notes | Rule USCOURTS-FETCH-01: courts post opinions with delay, so each sync re-checks a trailing 7-day archive window rather than a single date. Participation-based (~140 courts), not the complete federal judicial record — every digest's judicial section carries the standing completeness disclosure (GUIDE §3). |

## How we ingest it

| Term | Description |
|---|---|
| Channel | govinfo collection |
| Method | govinfo collections API delta sync |
| Poll cadence | about every 30 minutes while the collector runs |
| Request budget | the govinfo class: at most 6,000 requests per day and 800 per hour, counted from the fetch log (failed requests count too); collectors stop at 85% so the end-of-day finalizer always has headroom |
| Politeness | keyed govinfo API access; every request is logged before it is made and identified as fapd/0.1 (Free Agentic Publication Digester; +https://fapd.info/bot.html; contact: hustleyourcity@gmail.com) |
| Capture and hash | captured raw content is hashed (SHA-256) into the day's committed provenance manifest, hash-chained day to day (PROVENANCE.md) |

## Ingestion health

**degraded** — 6030 of 28579 request(s) to api.govinfo.gov returned no content (21.1%, at or above the 10% mark).

This label has held since 2026-08-03T18:46:01Z (UTC) and was last re-checked 2026-12-16T04:40:47Z (UTC).

Counts are of our own requests, retries included. A 4xx or 5xx is the server declining to return content — that may be load, maintenance, on-demand generation, or a limit the publisher sets, and we cannot tell which from outside. Nothing here is a measurement of the publisher.

## Ingestion statistics

These figures describe this project's ingestion of this source — items we recorded and requests we made — and nothing else. They are not a measurement of the publisher.

### Last 24 hours

Last 24 hours: 3,178 request(s) (2,532 answered, 646 returned no content) · 1,065 item(s) ingested

### Last 14 days

| Measure | Value |
|---|---|
| Items ingested | 9,005 in 14 days (643.21 per day) · most recent 2026-12-15 |
| Content length | 11,445 characters average, 5,037 median (shortest 58, longest 270,733) |
| Our requests to api.govinfo.gov | 28,579 request(s) · 22,549 answered · 26 declined (4xx) · 5,946 server declined (5xx) · 58 no response — 21.1% returned no content |

last answered request 2026-12-16T05:00:14.729+00:00 UTC; this host serves 5 registered sources, so these figures are host-wide.

6030 of 28579 request(s) to api.govinfo.gov returned no content (21.1%, at or above the 10% mark).

### All time

- **Our requests to api.govinfo.gov, all time (since 2026-07-30):** 289,958 request(s) · 224,444 answered · 65,514 returned no content

This host serves 5 registered sources, so these figures are host-wide.

Request counts begin 2026-07-30, the day this service went into production; earlier development-machine traffic is excluded. Counts before 2026-08-03 include unmarked source-probe traffic; probes are labeled and excluded thereafter. Robots.txt checks, about one a day per host, are left out of these figures and of every health label: they fetch no publication, so a source's health rests on the requests that fetch its publications. They are still logged and counted against our request budget.

### Last 30 days, day by day

Each day runs midnight to midnight on Eastern time (Washington, D.C.), the publication day the digests use; the stored request stamps remain UTC.

| Day | Items ingested | Requests to api.govinfo.gov (host-wide) | Mean response time (ms) |
|---|---|---|---|
| 2026-11-17 | 931 | 3762 | 1237 |
| 2026-11-18 | 942 | 4723 | 672 |
| 2026-11-19 | 889 | 3134 | 448 |
| 2026-11-20 | 878 | 3581 | 428 |
| 2026-11-21 | 763 | 2273 | 492 |
| 2026-11-22 | 163 | 948 | 1496 |
| 2026-11-23 | 32 | 522 | 379 |
| 2026-11-24 | 985 | 2817 | 700 |
| 2026-11-25 | 1267 | 2993 | 652 |
| 2026-11-26 | 689 | 2131 | 916 |
| 2026-11-27 | 12 | 419 | 458 |
| 2026-11-28 | 63 | 432 | 1079 |
| 2026-11-29 | 2 | 364 | 608 |
| 2026-11-30 | 18 | 411 | 1683 |
| 2026-12-01 | 1086 | 2449 | 905 |
| 2026-12-02 | 971 | 2813 | 997 |
| 2026-12-03 | 852 | 3083 | 856 |
| 2026-12-04 | 1000 | 2256 | 562 |
| 2026-12-05 | 1113 | 2565 | 663 |
| 2026-12-06 | 54 | 492 | 4539 |
| 2026-12-07 | 20 | 788 | 989 |
| 2026-12-08 | 949 | 3139 | 403 |
| 2026-12-09 | 1044 | 3018 | 496 |
| 2026-12-10 | 1061 | 3277 | 541 |
| 2026-12-11 | 362 | 1453 | 549 |
| 2026-12-12 | 1288 | 3587 | 555 |
| 2026-12-13 | 100 | 625 | 434 |
| 2026-12-14 | 97 | 1113 | 598 |
| 2026-12-15 | 1065 | 3178 | 511 |
| 2026-12-16 | 0 | 5 | 210 |

## Our ingestion assessment

**Model-written ingestion assessment**

Over the 14-day window we recorded 7,949 opinion items, about 568 per day, with a mean of 11,967 characters (median 4,822, range 58 to 912,999). The registry describes a participation-based collection of about 140 courts, and this measurement covers only participating courts. Under rule USCOURTS-FETCH-01, each sync re-checks a trailing 7-day archive window. Daily activity shows items on 2026-12-01 (1,059), 2026-12-02 (960), 2026-12-03 (839), 2026-12-04 (986), and 2026-12-05 (1,084), with none on 2026-11-30 or 2026-12-06. Requests to api.govinfo.gov, shared with five sources, returned no content for 18.8 percent of attempts (4,363 of 23,265), and the collection is marked degraded on that basis. We cannot tell from outside whether a given failure reflects load, maintenance, or a limit set by the publisher. The most recent item is dated 2026-12-05. Compared with the 2026-11-05 assessment (9,056 items, about 647 per day, mean 11,689 characters, median 4,662, last item 2026-11-04), the daily rate is lower, the mean and median sizes are higher, the host failure rate is higher, and the last item date has advanced. The registry notes record a coverage backfill on 2026-07-30 and no other incidents.

_Model-written assessment of our own ingestion, generated 2026-12-06 by haiku, prompt version 1, trigger: age-30d. It restates our measured figures and is not official-record content._
