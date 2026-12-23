<!-- Markdown twin of https://fapd.info/sources/govinfo-crec.html · Free Agentic Publication Digester -->
> This is the Markdown form of https://fapd.info/sources/govinfo-crec.html. Content is licensed CC BY 4.0
> (credit "FAPD — Free Agentic Publication Digester"); quoted official government
> text is public domain. For factual claims, cite the official source each item
> links to. Canonical source: `sources/registry.yaml (id: govinfo-crec)` in https://github.com/davidkarnowski/free-agentic-publication-digester.

# Congressional Record (CREC)

active · ingestion health: degraded · Legislative · Tier 1 · govinfo collection · U.S. Congress

Official site: https://www.govinfo.gov/app/collection/CREC · All sources: [sources.md](../sources.md)

## What this source is

The Congressional Record is the official verbatim record of congressional proceedings, published by the Government Publishing Office each day a chamber is in session. This collection carries the daily edition — House and Senate floor debate, Extensions of Remarks, and the Daily Digest — as structured XML (~2 MB of text on a typical session day) with PDF page images.

**Model-written orientation**

The Congressional Record is the official verbatim account of U.S. House and Senate floor proceedings, published daily by the Government Publishing Office when the chambers are in session.

The Congressional Record serves as the federal government's permanent account of legislative floor activity. Published by the Government Publishing Office, the Record is produced on each day the House or Senate meets and captures floor speeches, procedural motions, votes, committee announcements, and statements entered into the record. It is the official source document for understanding what transpired during a day's legislative session.

The Record comprises four main sections. The Senate section contains floor debate and remarks, arranged by bill or topic. The House section similarly captures floor activity. Both chambers' sections include statements members submit for the record without having been delivered orally (called Extensions of Remarks in the House). The Daily Digest provides a summary of the day's actions—bills introduced, votes taken, unanimous-consent agreements, committee meetings scheduled, and similar procedural events. This index allows readers to track specific actions or subjects.

The Record occupies a specific place in the legislative process. It is not committee work (captured in committee reports), not bill text (published separately), and not floor voting records alone—it is the complete operational transcript of the chambers' public proceedings. Congress publishes it as a matter of constitutional and statutory obligation to maintain a public record of legislative actions.

Data from the Congressional Record reaches this digest as structured text, with each granule of content (speeches, diary entries, bills listed) marked by speaker, chamber, date, and topic. The Government Publishing Office publishes the Record with page images included, allowing readers to see the original formatting and any graphics originally published alongside the text.

In this digest, readers encounter Congressional Record items when floor debate occurs, bills are introduced, or other chamber proceedings are documented. A reader will see floor speeches or remarks on substantive topics, procedural actions, or announcements about committee meetings and legislative schedules. The digested items reflect what the chambers actually did on a given day, sourced from the official floor record.

One note: the Record reflects only public proceedings of the chambers. Closed hearings, private meetings, or side conversations among members are not included; they are recorded, if at all, in other sources like committee hearing transcripts.

_Model-written orientation, generated 2026-08-04 by haiku, prompt version 1. It may draw on general knowledge of public institutions and is not official-record content._

## Identity and registry record

| Field | Value |
|---|---|
| Registry id | `govinfo-crec` |
| Agency / parent organization | U.S. Congress |
| Branch | legislative |
| Type | govinfo collection |
| Status | active |
| Tier | 1 |
| URL (collection) | https://www.govinfo.gov/app/collection/CREC |
| Registered | 2026-07-26 |
| Registry notes | Coverage (gate 3, backfilled 2026-07-30): the collection is itself the complete official record of the daily edition; delta sync lists every package and extraction reads every granule, so ingestion sees 100% of what GPO publishes here. |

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

**degraded** — 5865 of 28489 request(s) to api.govinfo.gov returned no content (20.6%, at or above the 10% mark).

This label has held since 2026-08-03T18:46:01Z (UTC) and was last re-checked 2026-12-23T04:53:51Z (UTC).

Counts are of our own requests, retries included. A 4xx or 5xx is the server declining to return content — that may be load, maintenance, on-demand generation, or a limit the publisher sets, and we cannot tell which from outside. Nothing here is a measurement of the publisher.

## Ingestion statistics

These figures describe this project's ingestion of this source — items we recorded and requests we made — and nothing else. They are not a measurement of the publisher.

### Last 24 hours

Last 24 hours: 2,838 request(s) (2,342 answered, 496 returned no content) · 169 item(s) ingested

### Last 14 days

| Measure | Value |
|---|---|
| Items ingested | 2,256 in 14 days (161.14 per day) · most recent 2026-12-22 |
| Content length | 12,119 characters average, 1,513 median (shortest 53, longest 5,322,684) |
| Our requests to api.govinfo.gov | 28,489 request(s) · 22,624 answered · 12 declined (4xx) · 5,844 server declined (5xx) · 9 no response — 20.6% returned no content |

last answered request 2026-12-23T05:00:14.134+00:00 UTC; this host serves 5 registered sources, so these figures are host-wide.

5865 of 28489 request(s) to api.govinfo.gov returned no content (20.6%, at or above the 10% mark).

### All time

- **Our requests to api.govinfo.gov, all time (since 2026-07-30):** 305,209 request(s) · 236,415 answered · 68,794 returned no content

This host serves 5 registered sources, so these figures are host-wide.

Request counts begin 2026-07-30, the day this service went into production; earlier development-machine traffic is excluded. Counts before 2026-08-03 include unmarked source-probe traffic; probes are labeled and excluded thereafter. Robots.txt checks, about one a day per host, are left out of these figures and of every health label: they fetch no publication, so a source's health rests on the requests that fetch its publications. They are still logged and counted against our request budget.

### Last 30 days, day by day

Each day runs midnight to midnight on Eastern time (Washington, D.C.), the publication day the digests use; the stored request stamps remain UTC.

| Day | Items ingested | Requests to api.govinfo.gov (host-wide) | Mean response time (ms) |
|---|---|---|---|
| 2026-11-24 | 0 | 2817 | 700 |
| 2026-11-25 | 59 | 2993 | 652 |
| 2026-11-26 | 0 | 2131 | 916 |
| 2026-11-27 | 0 | 419 | 458 |
| 2026-11-28 | 29 | 432 | 1079 |
| 2026-11-29 | 0 | 364 | 608 |
| 2026-11-30 | 0 | 411 | 1683 |
| 2026-12-01 | 181 | 2449 | 905 |
| 2026-12-02 | 188 | 2813 | 997 |
| 2026-12-03 | 209 | 3083 | 856 |
| 2026-12-04 | 193 | 2256 | 562 |
| 2026-12-05 | 38 | 2565 | 663 |
| 2026-12-06 | 0 | 492 | 4539 |
| 2026-12-07 | 0 | 788 | 989 |
| 2026-12-08 | 57 | 3139 | 403 |
| 2026-12-09 | 287 | 3018 | 496 |
| 2026-12-10 | 248 | 3277 | 541 |
| 2026-12-11 | 246 | 1453 | 549 |
| 2026-12-12 | 205 | 3587 | 555 |
| 2026-12-13 | 0 | 625 | 434 |
| 2026-12-14 | 0 | 1113 | 598 |
| 2026-12-15 | 196 | 3178 | 511 |
| 2026-12-16 | 276 | 2393 | 510 |
| 2026-12-17 | 448 | 3051 | 434 |
| 2026-12-18 | 219 | 2852 | 697 |
| 2026-12-19 | 141 | 2531 | 539 |
| 2026-12-20 | 108 | 1188 | 538 |
| 2026-12-21 | 0 | 350 | 703 |
| 2026-12-22 | 169 | 2886 | 443 |
| 2026-12-23 | 0 | 5 | 226 |

## Our ingestion assessment

**Model-written ingestion assessment**

Over the 14-day window we recorded 897 Congressional Record items, about 64 per day, with a mean of 5,011 characters (median 1,427, range 53 to 609,339). The registry describes the collection as structured XML with PDF page images. Daily activity shows items on 2026-12-01 (181), 2026-12-02 (188), 2026-12-03 (209), 2026-12-04 (193), and 2026-12-05 (38), with none on 2026-11-30 or 2026-12-06. Requests to api.govinfo.gov, a host shared with five sources, returned no content for 18.8 percent of attempts (4,363 of 23,265), and the collection is marked degraded on that basis. Failures clustered in the 15 to 18 hour buckets on several days. We cannot tell from outside whether a given failure reflects load, maintenance, or a limit set by the publisher. The most recent item is dated 2026-12-05. Compared with the 2026-11-05 assessment (351 items, about 25 per day, mean 1,859 characters, host failure rate 17.1 percent, last item 2026-11-03), the item count, daily rate, and mean size are higher, the host failure rate is higher, and the last item date has advanced. The registry notes record a coverage backfill on 2026-07-30 and no other incidents.

_Model-written assessment of our own ingestion, generated 2026-12-06 by haiku, prompt version 1, trigger: age-30d. It restates our measured figures and is not official-record content._
