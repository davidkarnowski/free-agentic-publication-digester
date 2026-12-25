<!-- Markdown twin of https://fapd.info/sources/govinfo-bills.html · Free Agentic Publication Digester -->
> This is the Markdown form of https://fapd.info/sources/govinfo-bills.html. Content is licensed CC BY 4.0
> (credit "FAPD — Free Agentic Publication Digester"); quoted official government
> text is public domain. For factual claims, cite the official source each item
> links to. Canonical source: `sources/registry.yaml (id: govinfo-bills)` in https://github.com/davidkarnowski/free-agentic-publication-digester.

# Congressional Bills (BILLS)

active · ingestion health: degraded · Legislative · Tier 1 · govinfo collection · U.S. Congress

Official site: https://www.govinfo.gov/app/collection/BILLS · All sources: [sources.md](../sources.md)

## What this source is

Congress publishes bill and resolution text through the Government Publishing Office at each printed stage (introduced, engrossed, enrolled, and others). This collection carries the full text as XML, with roughly 60-70 new or revised bill printings on a typical publication day (~28 KB of text each).

**Model-written orientation**

Congressional Bills contains the complete official text of U.S. House and Senate bills and resolutions at each stage of publication by the Government Publishing Office, from initial introduction through enactment.

Congressional Bills is the authoritative collection of legislation text. When a bill is introduced in the House or Senate, the Government Publishing Office publishes it in a standardized format. As the bill advances through the legislative process—amended in committee, passed by one chamber, amended by the other chamber, or sent to the President—new versions are published. Each published version is included in this collection.

Congress publishes bills at specific stages. An introduced bill shows the original text. When a committee reports out a bill with amendments, a new version (engrossed) is published. When a chamber passes a bill, that version is published. If the other chamber amends it, another version appears. When both chambers pass identical text and the bill moves to the President, a final enrolled version is published. This collection contains text from all these stages, allowing readers to trace how language changed as a bill progressed.

The collection sits at the center of the legislative record. It works alongside the Congressional Record (which documents floor debate) and committee reports (which explain legislative intent). Together, these sources provide a complete picture of what Congress did and why. Congressional Bills provides the actual statutory language, updated at each major procedural checkpoint.

The data is published as structured text by the Government Publishing Office. Each bill is typically 20-40 kilobytes of XML text, depending on the bill's length. The collection is complete—every bill introduced receives a bill number, is published in text form, and appears in this source.

In this digest, readers encounter Congressional Bills when new legislation is introduced or when bills reach a significant procedural milestone (passage by a chamber, committee markup, or presidential action). The digest extracts from bills to show what they propose, what provisions they contain, or what they would change in existing law. Readers see the official legislative language, as published by the Government Publishing Office, grounding reports about legislative activity in the statutory text itself.

Note: bills that fail to be introduced formally, or that exist only as draft proposals before introduction, do not appear here. This collection contains only formally introduced measures given bill numbers by Congress.

_Model-written orientation, generated 2026-08-04 by haiku, prompt version 1. It may draw on general knowledge of public institutions and is not official-record content._

## Identity and registry record

| Field | Value |
|---|---|
| Registry id | `govinfo-bills` |
| Agency / parent organization | U.S. Congress |
| Branch | legislative |
| Type | govinfo collection |
| Status | active |
| Tier | 1 |
| URL (collection) | https://www.govinfo.gov/app/collection/BILLS |
| Registered | 2026-07-26 |
| Registry notes | Coverage (gate 3, backfilled 2026-07-30): the complete official bill-text record — every printed stage of every bill GPO publishes is listed by delta sync and extracted; nothing is sampled or filtered. |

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

**degraded** — 5743 of 28533 request(s) to api.govinfo.gov returned no content (20.1%, at or above the 10% mark).

This label has held since 2026-08-03T18:46:01Z (UTC) and was last re-checked 2026-12-25T04:46:29Z (UTC).

Counts are of our own requests, retries included. A 4xx or 5xx is the server declining to return content — that may be load, maintenance, on-demand generation, or a limit the publisher sets, and we cannot tell which from outside. Nothing here is a measurement of the publisher.

## Ingestion statistics

These figures describe this project's ingestion of this source — items we recorded and requests we made — and nothing else. They are not a measurement of the publisher.

### Last 24 hours

Last 24 hours: 2,230 request(s) (1,863 answered, 367 returned no content) · 108 item(s) ingested

### Last 14 days

| Measure | Value |
|---|---|
| Items ingested | 751 in 14 days (53.64 per day) · most recent 2026-12-24 |
| Content length | 25,314 characters average, 4,854 median (shortest 464, longest 1,301,734) |
| Our requests to api.govinfo.gov | 28,533 request(s) · 22,790 answered · 12 declined (4xx) · 5,730 server declined (5xx) · 1 no response — 20.1% returned no content |

last answered request 2026-12-25T05:00:29.370+00:00 UTC; this host serves 5 registered sources, so these figures are host-wide.

5743 of 28533 request(s) to api.govinfo.gov returned no content (20.1%, at or above the 10% mark).

### All time

- **Our requests to api.govinfo.gov, all time (since 2026-07-30):** 309,983 request(s) · 240,432 answered · 69,551 returned no content

This host serves 5 registered sources, so these figures are host-wide.

Request counts begin 2026-07-30, the day this service went into production; earlier development-machine traffic is excluded. Counts before 2026-08-03 include unmarked source-probe traffic; probes are labeled and excluded thereafter. Robots.txt checks, about one a day per host, are left out of these figures and of every health label: they fetch no publication, so a source's health rests on the requests that fetch its publications. They are still logged and counted against our request budget.

### Last 30 days, day by day

Each day runs midnight to midnight on Eastern time (Washington, D.C.), the publication day the digests use; the stored request stamps remain UTC.

| Day | Items ingested | Requests to api.govinfo.gov (host-wide) | Mean response time (ms) |
|---|---|---|---|
| 2026-11-26 | 7 | 2131 | 916 |
| 2026-11-27 | 8 | 419 | 458 |
| 2026-11-28 | 0 | 432 | 1079 |
| 2026-11-29 | 0 | 364 | 608 |
| 2026-11-30 | 0 | 411 | 1683 |
| 2026-12-01 | 25 | 2449 | 905 |
| 2026-12-02 | 33 | 2813 | 997 |
| 2026-12-03 | 97 | 3083 | 856 |
| 2026-12-04 | 11 | 2256 | 562 |
| 2026-12-05 | 46 | 2565 | 663 |
| 2026-12-06 | 2 | 492 | 4539 |
| 2026-12-07 | 0 | 788 | 989 |
| 2026-12-08 | 35 | 3139 | 403 |
| 2026-12-09 | 70 | 3018 | 496 |
| 2026-12-10 | 167 | 3277 | 541 |
| 2026-12-11 | 30 | 1453 | 549 |
| 2026-12-12 | 68 | 3587 | 555 |
| 2026-12-13 | 0 | 625 | 434 |
| 2026-12-14 | 2 | 1113 | 598 |
| 2026-12-15 | 84 | 3178 | 511 |
| 2026-12-16 | 44 | 2393 | 510 |
| 2026-12-17 | 69 | 3051 | 434 |
| 2026-12-18 | 44 | 2852 | 697 |
| 2026-12-19 | 96 | 2531 | 539 |
| 2026-12-20 | 23 | 1188 | 538 |
| 2026-12-21 | 0 | 350 | 703 |
| 2026-12-22 | 177 | 2886 | 443 |
| 2026-12-23 | 36 | 2544 | 1274 |
| 2026-12-24 | 108 | 2230 | 987 |
| 2026-12-25 | 0 | 5 | 2569 |

## Our ingestion assessment

**Model-written ingestion assessment**

Over the 14-day window we recorded 362 bill-text items, about 26 per day, with a mean of 13,385 characters (median 5,174, range 399 to 472,075). The registry describes printed bill stages as XML at roughly 28 KB each, with about 60 to 70 printings per publication day; our measured average of about 26 per day is below that range. Daily activity shows items on 2026-12-01 (25), 2026-12-02 (33), 2026-12-03 (97), 2026-12-04 (11), and 2026-12-05 (46), with none on 2026-11-30 or 2026-12-06. Requests to api.govinfo.gov, a host shared with five sources, returned no content for 18.8 percent of attempts (4,363 of 23,265), and the collection is marked degraded on that basis. We cannot tell from outside whether a given failure reflects load, maintenance, or a limit set by the publisher. The most recent item is dated 2026-12-05. Compared with the 2026-11-05 assessment (145 items, about 10 per day, mean 11,269 characters, host failure rate 17.1 percent, last item 2026-11-05), the item count, daily rate, and mean size are higher, the host failure rate is higher, and the last item date has advanced. The registry notes record a coverage backfill on 2026-07-30 stating that bill text is listed and extracted without sampling or filtering, and no other incidents.

_Model-written assessment of our own ingestion, generated 2026-12-06 by haiku, prompt version 1, trigger: age-30d. It restates our measured figures and is not official-record content._
