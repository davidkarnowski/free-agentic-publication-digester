<!-- Markdown twin of https://fapd.info/sources/govinfo-plaw.html · Free Agentic Publication Digester -->
> This is the Markdown form of https://fapd.info/sources/govinfo-plaw.html. Content is licensed CC BY 4.0
> (credit "FAPD — Free Agentic Publication Digester"); quoted official government
> text is public domain. For factual claims, cite the official source each item
> links to. Canonical source: `sources/registry.yaml (id: govinfo-plaw)` in https://github.com/davidkarnowski/free-agentic-publication-digester.

# Public and Private Laws (PLAW)

active · ingestion health: degraded · Legislative · Tier 1 · govinfo collection · U.S. Congress

Official site: https://www.govinfo.gov/app/collection/PLAW · All sources: [sources.md](../sources.md)

## What this source is

After a bill becomes law by presidential signature or veto override, the Government Publishing Office publishes the enacted text as a slip law. This collection carries public and private law text, typically appearing weeks after enactment; same-day text is available through the BILLS enrolled stage.

**Model-written orientation**

Public and Private Laws contains the official text of enacted federal legislation, published as slip laws by the Government Publishing Office after bills receive presidential signature or veto override.

Public and Private Laws represent the final, enacted form of legislation. After Congress passes a bill and the President signs it (or Congress overrides a veto), the Government Publishing Office publishes the enacted law in a standardized format called a slip law. This collection contains that official published text for all public laws (legislation affecting the general public or the government) and private laws (legislation affecting specific individuals or entities).

Slip laws serve as the intermediate step between bill passage and codification into the United States Code. When a law is enacted, the slip law is the first official publication of the complete text in its final form. Slip laws include the statutory language and a front matter section showing the bill number, the date of enactment, the President who signed it (if applicable), and procedural details. The Government Publishing Office publishes slip laws as they are enacted, which typically occurs weeks after a bill passes Congress—the time lag accounts for the process of enrolling the bill (producing the final, ceremonial copy Congress and the President sign).

Within the legislative record, slip laws serve as the authoritative source for understanding what Congress actually enacted. They sit between the Congressional Record and Bills (which show the legislative process) and the U.S. Code (which integrates laws into the standing legal framework). A reader tracing a law from proposal to enactment would encounter the bill text in the Bills collection, debate in the Congressional Record, and final enacted language here.

The collection is complete for the modern era: every public and private law enacted and published receives a law number and appears here. The Government Publishing Office publishes slip laws as structured text, making them machine-readable and consistent across publications.

In this digest, readers encounter enacted laws when legislation passes both chambers and is signed into law. The digest reports on new public laws affecting policy areas of national interest—legislation on budgets, regulations, benefits, or other matters Congress has enacted. Readers see the official Government Publishing Office publication, providing the authoritative text of what the law actually says.

Note: the collection captures only laws that have reached enactment. Bills that fail, vetoes that are not overridden, or other legislation that does not become law do not appear here.

_Model-written orientation, generated 2026-08-04 by haiku, prompt version 1. It may draw on general knowledge of public institutions and is not official-record content._

## Identity and registry record

| Field | Value |
|---|---|
| Registry id | `govinfo-plaw` |
| Agency / parent organization | U.S. Congress |
| Branch | legislative |
| Type | govinfo collection |
| Status | active |
| Tier | 1 |
| URL (collection) | https://www.govinfo.gov/app/collection/PLAW |
| Registered | 2026-07-26 |
| Registry notes | Coverage (gate 3, backfilled 2026-07-30): the complete enacted-laws record, delta-only from 2026-07-25 (deeper history via bulkdata if ever needed). No packages listed in the window yet — govinfo has published no slip law since activation, so the digest's Enacted Laws section correctly renders its empty state. |

## How we ingest it

| Term | Description |
|---|---|
| Channel | govinfo collection |
| Method | Syncs via the govinfo collections API delta mechanism (activated 2026-07-28, delta-only). |
| Poll cadence | about every 30 minutes while the collector runs |
| Request budget | the govinfo class: at most 6,000 requests per day and 800 per hour, counted from the fetch log (failed requests count too); collectors stop at 85% so the end-of-day finalizer always has headroom |
| Politeness | keyed govinfo API access; every request is logged before it is made and identified as fapd/0.1 (Free Agentic Publication Digester; +https://fapd.info/bot.html; contact: hustleyourcity@gmail.com) |
| Capture and hash | captured raw content is hashed (SHA-256) into the day's committed provenance manifest, hash-chained day to day (PROVENANCE.md) |

## Ingestion health

**degraded** — 4047 of 22455 request(s) to api.govinfo.gov returned no content (18.0%, at or above the 10% mark).

This label has held since 2026-08-03T18:46:01Z (UTC) and was last re-checked 2026-12-31T04:53:37Z (UTC).

Counts are of our own requests, retries included. A 4xx or 5xx is the server declining to return content — that may be load, maintenance, on-demand generation, or a limit the publisher sets, and we cannot tell which from outside. Nothing here is a measurement of the publisher.

## Ingestion statistics

These figures describe this project's ingestion of this source — items we recorded and requests we made — and nothing else. They are not a measurement of the publisher.

### Last 24 hours

Last 24 hours: 4,243 request(s) (3,438 answered, 805 returned no content) · 8 item(s) ingested

### Last 14 days

| Measure | Value |
|---|---|
| Items ingested | 16 in 14 days (1.14 per day) · most recent 2026-12-31 |
| Content length | 549,681 characters average, 72,452 median (shortest 1,748, longest 3,490,560) |
| Our requests to api.govinfo.gov | 22,455 request(s) · 18,408 answered · 35 declined (4xx) · 4,010 server declined (5xx) · 2 no response — 18.0% returned no content |

last answered request 2026-12-31T05:01:01.405+00:00 UTC; this host serves 5 registered sources, so these figures are host-wide.

4047 of 22455 request(s) to api.govinfo.gov returned no content (18.0%, at or above the 10% mark).

### All time

- **Our requests to api.govinfo.gov, all time (since 2026-07-30):** 317,852 request(s) · 246,930 answered · 70,922 returned no content

This host serves 5 registered sources, so these figures are host-wide.

Request counts begin 2026-07-30, the day this service went into production; earlier development-machine traffic is excluded. Counts before 2026-08-03 include unmarked source-probe traffic; probes are labeled and excluded thereafter. Robots.txt checks, about one a day per host, are left out of these figures and of every health label: they fetch no publication, so a source's health rests on the requests that fetch its publications. They are still logged and counted against our request budget.

### Last 30 days, day by day

Each day runs midnight to midnight on Eastern time (Washington, D.C.), the publication day the digests use; the stored request stamps remain UTC.

| Day | Items ingested | Requests to api.govinfo.gov (host-wide) | Mean response time (ms) |
|---|---|---|---|
| 2026-12-02 | 0 | 2813 | 997 |
| 2026-12-03 | 3 | 3083 | 856 |
| 2026-12-04 | 0 | 2256 | 562 |
| 2026-12-05 | 0 | 2565 | 663 |
| 2026-12-06 | 0 | 492 | 4539 |
| 2026-12-07 | 1 | 788 | 989 |
| 2026-12-08 | 0 | 3139 | 403 |
| 2026-12-09 | 3 | 3018 | 496 |
| 2026-12-10 | 1 | 3277 | 541 |
| 2026-12-11 | 0 | 1453 | 549 |
| 2026-12-12 | 0 | 3587 | 555 |
| 2026-12-13 | 0 | 625 | 434 |
| 2026-12-14 | 2 | 1113 | 598 |
| 2026-12-15 | 0 | 3178 | 511 |
| 2026-12-16 | 0 | 2393 | 510 |
| 2026-12-17 | 0 | 3051 | 434 |
| 2026-12-18 | 3 | 2852 | 697 |
| 2026-12-19 | 0 | 2531 | 539 |
| 2026-12-20 | 0 | 1188 | 538 |
| 2026-12-21 | 0 | 350 | 703 |
| 2026-12-22 | 5 | 2886 | 443 |
| 2026-12-23 | 0 | 2544 | 1274 |
| 2026-12-24 | 0 | 2230 | 987 |
| 2026-12-25 | 0 | 559 | 381 |
| 2026-12-26 | 0 | 352 | 402 |
| 2026-12-27 | 0 | 330 | 244 |
| 2026-12-28 | 0 | 318 | 268 |
| 2026-12-29 | 0 | 2067 | 613 |
| 2026-12-30 | 0 | 4217 | 506 |
| 2026-12-31 | 8 | 31 | 1046 |

## Our ingestion assessment

**Model-written ingestion assessment**

Over the 14-day window we recorded 7 public and private law items, about 0.5 per day, with a mean of 3,992 characters (median 2,961, range 1,389 to 12,767). The registry describes the collection as enacted text that typically appears weeks after enactment, delta-only from 2026-07-25. Daily activity shows 4 items on 2026-12-01 and 3 on 2026-12-03, with none on 2026-11-30, 2026-12-02, 2026-12-04, 2026-12-05, or 2026-12-06. The 2026-07-30 backfill note states that no packages were listed in the window, which no longer matches this measurement. Requests to api.govinfo.gov, shared with five sources, returned no content for 18.8 percent of attempts (4,363 of 23,265), and the collection is marked degraded on that basis. We cannot tell from outside whether a given failure reflects load, maintenance, or a limit set by the publisher. The most recent item is dated 2026-12-03. Compared with the 2026-11-05 assessment (17 items, about 1.2 per day, mean 4,650 characters, median 4,443, last item 2026-11-04), the item count, daily rate, mean size, and median size are lower, the host failure rate is higher, and the last item date has advanced. The registry notes record no other incidents.

_Model-written assessment of our own ingestion, generated 2026-12-06 by haiku, prompt version 1, trigger: age-30d. It restates our measured figures and is not official-record content._
