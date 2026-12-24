<!-- Markdown twin of https://fapd.info/sources/govinfo-fr.html · Free Agentic Publication Digester -->
> This is the Markdown form of https://fapd.info/sources/govinfo-fr.html. Content is licensed CC BY 4.0
> (credit "FAPD — Free Agentic Publication Digester"); quoted official government
> text is public domain. For factual claims, cite the official source each item
> links to. Canonical source: `sources/registry.yaml (id: govinfo-fr)` in https://github.com/davidkarnowski/free-agentic-publication-digester.

# Federal Register (FR)

active · ingestion health: degraded · Executive · Tier 1 · govinfo collection · National Archives and Records Administration

Official site: https://www.govinfo.gov/app/collection/FR · All sources: [sources.md](../sources.md)

## What this source is

The Federal Register is the executive branch's daily journal, compiled by the Office of the Federal Register and published each business day. This collection carries final rules, proposed rules, notices, and presidential documents as structured XML (~2.6 MB of text per issue), with an agency-written abstract per document.

**Model-written orientation**

The Federal Register is the executive branch's daily journal, published each business day by the Office of the Federal Register, containing executive actions, agency rules, and notices.

The Federal Register is the official gazette of the executive branch and independent agencies. Published each business day, it serves as the primary channel through which federal agencies announce actions, publish new rules, solicit public comment, or inform the public of administrative decisions. The Office of the Federal Register, part of the National Archives and Records Administration, compiles and publishes the Register.

The Register contains several classes of documents. Final rules are agency regulations that have been through a public-comment period and are now in effect. Proposed rules are agencies' announcements of potential new regulations, opened for public comment. Notices cover agency announcements, committee meetings, policy positions, and other agency actions that don't fit other categories. Presidential documents—including executive orders, proclamations, memoranda, and determinations—are published here as well. Each document is typically accompanied by an abstract written by the publishing agency, explaining the action in plain language.

Within the federal structure, the Federal Register occupies a unique position: it is the official publication channel for almost all executive-branch regulatory activity. When an agency decides to change a rule, it must publish in the Register. When a committee meets, the notice goes to the Register. The Register thus serves as both a transparency tool (making government action public) and a legal requirement (regulations don't take effect until published there). It is the government's central bulletin board for executive-branch activity.

The data is published as structured text by the Office of the Federal Register. Each issue typically contains 50-100 documents, varying by the time of year and the number of agencies' announcements. The Register is published in full-text form, with each document indexed by agency, subject matter, effective date, and comment deadline (if applicable).

In this digest, readers encounter Federal Register items when agencies announce new rules, solicit public input, or make policy decisions. A reader might see a proposed rule from an environmental agency, a final regulation from a financial regulator, a notice of a committee meeting, or a presidential executive order. Each item comes with the government's own explanation of what the action means and when it takes effect, sourced from the official Register text.

_Model-written orientation, generated 2026-08-04 by haiku, prompt version 1. It may draw on general knowledge of public institutions and is not official-record content._

## Identity and registry record

| Field | Value |
|---|---|
| Registry id | `govinfo-fr` |
| Agency / parent organization | National Archives and Records Administration |
| Branch | executive |
| Type | govinfo collection |
| Status | active |
| Tier | 1 |
| URL (collection) | https://www.govinfo.gov/app/collection/FR |
| Registered | 2026-07-26 |
| Registry notes | Coverage (gate 3, backfilled 2026-07-30): the complete daily issue — every document in each day's Federal Register is listed, extracted, and carries its official agency abstract; companion graphics PDFs are fetched for flagged documents under rule FR-GPH-01. |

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

**degraded** — 5715 of 27756 request(s) to api.govinfo.gov returned no content (20.6%, at or above the 10% mark).

This label has held since 2026-08-03T18:46:01Z (UTC) and was last re-checked 2026-12-24T04:52:23Z (UTC).

Counts are of our own requests, retries included. A 4xx or 5xx is the server declining to return content — that may be load, maintenance, on-demand generation, or a limit the publisher sets, and we cannot tell which from outside. Nothing here is a measurement of the publisher.

## Ingestion statistics

These figures describe this project's ingestion of this source — items we recorded and requests we made — and nothing else. They are not a measurement of the publisher.

### Last 24 hours

Last 24 hours: 2,544 request(s) (2,154 answered, 390 returned no content) · 142 item(s) ingested

### Last 14 days

| Measure | Value |
|---|---|
| Items ingested | 1,048 in 14 days (74.86 per day) · most recent 2026-12-23 |
| Content length | 27,493 characters average, 7,322 median (shortest 626, longest 2,158,632) |
| Our requests to api.govinfo.gov | 27,756 request(s) · 22,041 answered · 12 declined (4xx) · 5,702 server declined (5xx) · 1 no response — 20.6% returned no content |

last answered request 2026-12-24T05:00:12.595+00:00 UTC; this host serves 5 registered sources, so these figures are host-wide.

5715 of 27756 request(s) to api.govinfo.gov returned no content (20.6%, at or above the 10% mark).

### All time

- **Our requests to api.govinfo.gov, all time (since 2026-07-30):** 307,753 request(s) · 238,569 answered · 69,184 returned no content

This host serves 5 registered sources, so these figures are host-wide.

Request counts begin 2026-07-30, the day this service went into production; earlier development-machine traffic is excluded. Counts before 2026-08-03 include unmarked source-probe traffic; probes are labeled and excluded thereafter. Robots.txt checks, about one a day per host, are left out of these figures and of every health label: they fetch no publication, so a source's health rests on the requests that fetch its publications. They are still logged and counted against our request budget.

### Last 30 days, day by day

Each day runs midnight to midnight on Eastern time (Washington, D.C.), the publication day the digests use; the stored request stamps remain UTC.

| Day | Items ingested | Requests to api.govinfo.gov (host-wide) | Mean response time (ms) |
|---|---|---|---|
| 2026-11-25 | 72 | 2993 | 652 |
| 2026-11-26 | 0 | 2131 | 916 |
| 2026-11-27 | 137 | 419 | 458 |
| 2026-11-28 | 0 | 432 | 1079 |
| 2026-11-29 | 0 | 364 | 608 |
| 2026-11-30 | 143 | 411 | 1683 |
| 2026-12-01 | 45 | 2449 | 905 |
| 2026-12-02 | 68 | 2813 | 997 |
| 2026-12-03 | 118 | 3083 | 856 |
| 2026-12-04 | 112 | 2256 | 562 |
| 2026-12-05 | 0 | 2565 | 663 |
| 2026-12-06 | 0 | 492 | 4539 |
| 2026-12-07 | 102 | 788 | 989 |
| 2026-12-08 | 100 | 3139 | 403 |
| 2026-12-09 | 112 | 3018 | 496 |
| 2026-12-10 | 132 | 3277 | 541 |
| 2026-12-11 | 115 | 1453 | 549 |
| 2026-12-12 | 0 | 3587 | 555 |
| 2026-12-13 | 0 | 625 | 434 |
| 2026-12-14 | 120 | 1113 | 598 |
| 2026-12-15 | 129 | 3178 | 511 |
| 2026-12-16 | 94 | 2393 | 510 |
| 2026-12-17 | 113 | 3051 | 434 |
| 2026-12-18 | 104 | 2852 | 697 |
| 2026-12-19 | 0 | 2531 | 539 |
| 2026-12-20 | 0 | 1188 | 538 |
| 2026-12-21 | 117 | 350 | 703 |
| 2026-12-22 | 114 | 2886 | 443 |
| 2026-12-23 | 142 | 2544 | 1274 |
| 2026-12-24 | 0 | 5 | 299 |

## Our ingestion assessment

**Model-written ingestion assessment**

Over the 14-day window we recorded 908 Federal Register items, about 65 per day, with a mean of 21,131 characters (median 6,749, range 670 to 1,776,107). The registry describes each issue as structured XML with an agency-written abstract per document. Daily activity shows items on 2026-12-01 (45), 2026-12-02 (68), 2026-12-03 (118), 2026-12-04 (112), and 2026-12-05 (102), with none on 2026-11-30 or 2026-12-06. This measurement does not break out the companion graphics PDFs that the registry notes describe as fetched for flagged documents. Requests to api.govinfo.gov, shared with five sources, returned no content for 18.8 percent of attempts (4,363 of 23,265), and the collection is marked degraded on that basis. We cannot tell from outside whether a given failure reflects load, maintenance, or a limit set by the publisher. The most recent item is dated 2026-12-04. Compared with the 2026-11-05 assessment (862 items, about 62 per day, mean 20,866 characters, last item 2026-11-04), the item count and daily rate are higher, the mean size is similar, the host failure rate is higher, and the last item date has advanced. The registry notes record a coverage backfill on 2026-07-30 and no other incidents.

_Model-written assessment of our own ingestion, generated 2026-12-06 by haiku, prompt version 1, trigger: age-30d. It restates our measured figures and is not official-record content._
