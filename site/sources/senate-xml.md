<!-- Markdown twin of https://fapd.info/sources/senate-xml.html · Free Agentic Publication Digester -->
> This is the Markdown form of https://fapd.info/sources/senate-xml.html. Content is licensed CC BY 4.0
> (credit "FAPD — Free Agentic Publication Digester"); quoted official government
> text is public domain. For factual claims, cite the official source each item
> links to. Canonical source: `sources/registry.yaml (id: senate-xml)` in https://github.com/davidkarnowski/free-agentic-publication-digester.

# Senate.gov XML services

active · ingestion health: delivering · Legislative · Tier 1 · XML index · Secretary of the Senate (LIS)

Official site: https://www.senate.gov/general/common/generic/XML_Availability.htm · All sources: [sources.md](../sources.md)

## What this source is

The Senate's officially documented directory of XML files: roll-call vote menus and individual votes, the committee hearings/meetings schedule, the floor schedule, and nine nomination-status files (pending, confirmed, withdrawn, failed — civilian and non-civilian). The only machine source for Senate votes.

**Model-written orientation**

Senate.gov's officially documented set of XML files, covering roll-call votes, committee hearing and meeting schedules, the floor schedule, and nomination status. It is the only machine-readable source in this digest for Senate votes.

Senate.gov XML services is the Senate's publicly documented collection of machine-readable files, published on the Senate website. The files are maintained under the Secretary of the Senate, which operates the Senate's Legislative Information System (LIS). The Senate is one of the two chambers of the United States Congress, the legislative branch of the federal government. The Secretary of the Senate is an officer of the Senate itself and is responsible for the chamber's legislative records. The files listed here are produced from those records.

The directory contains several kinds of XML files. The roll-call vote menu lists the recorded votes taken during a session of Congress. Each vote also has its own individual XML record that shows the question voted on, the result, and the position each senator took. Other files cover the committee hearings and meetings schedule, the Senate floor schedule, and nine nomination-status files. The nomination files sort nominations by status (pending, confirmed, withdrawn, or failed) and by whether the nomination is civilian or non-civilian.

Congress is numbered in two-year periods called Congresses, and each Congress has two annual sessions. The index files name a specific Congress and session, so the vote menu covers one session at a time.

In this digest, this source is the reference for Senate recorded votes. Entries drawn from it give the vote date, the question voted on, and the result. Because the source is structured data rather than narrative text, digest entries summarize fields in the files and do not quote prose from them. Schedule and nomination entries reflect what the files listed when they were retrieved. The files record only the fields described above and do not explain the reasons for any vote, scheduling decision, or nomination. Readers who want context on a particular action should consult the Senate's own pages.

Not every field is filled in every case. In the vote menu, the vote date may appear without a year, and the tally may appear only in the individual vote record. Some en-bloc confirmations are identified by their title alone, because the menu lists no question or result for them.

_Model-written orientation, generated 2026-11-14 by haiku, prompt version 1. It may draw on general knowledge of public institutions and is not official-record content._

## Identity and registry record

| Field | Value |
|---|---|
| Registry id | `senate-xml` |
| Agency / parent organization | Secretary of the Senate (LIS) |
| Branch | legislative |
| Type | XML index |
| Status | active |
| Tier | 1 |
| URL (home) | https://www.senate.gov/general/common/generic/XML_Availability.htm |
| URL (index) | https://www.senate.gov/legislative/LIS/roll_call_lists/vote_menu_119_2.xml |
| Registered | 2026-07-28 |
| Status change | 2026-11-13: returned to active. A fresh probe through the identified client on 2026-11-13 at 15:50 UTC answered normally: HTTP 200, 168,372 bytes, the whole session's 262 votes. The refusal that began on 2026-10-23 has ended; its cause is not known, and the record of it is kept in the notes. Polling resumes. Votes taken while this source was unavailable are not listed in section 7 of the digests for those days; the Congressional Record granules in which they were printed appear in section 1.3. |
| Registry notes | Status history, the card's change note from 2026-11-08 to 2026-11-13: 2026-11-08: moved from active to unavailable. The Senate's roll-call vote menu answered normally through 2026-10-23 10:18 UTC, then refused our honestly-identified client with HTTP 403 on every poll from 2026-10-23 11:16 UTC (408 consecutive refusals by 2026-11-08), while robots.txt on the same host kept answering 200. The cause is not known. The refusal is recorded as observed and never evaded, and polling stops with this change. This is the only active source for the digest's recorded-votes section, so that section lists no votes while this source is unavailable. Votes captured before the change stay on the record. This source is to be re-probed in the future for a possible service update, and it returns to active only on a fresh probe through the identified client. Gate 3 (2026-07-31, live through the identified client): the menu answers 200 text/xml, 123,670 bytes, and lists the WHOLE session — 217 <vote> elements from 05-Jan to 30-Jul, so ingestion sees 100% of the Senate's recorded votes but must bound itself (8 fell inside the 7-day lookback that day: 1 index fetch + 8 records = 9 requests). Two coverage limits, both disclosed rather than papered over: (a) vote_date carries NO YEAR ('30-Jul') and vote_tally is present but EMPTY on all 217, so the tally exists only in the per-vote record, which is why wants_article() is True; (b) 2 of 217 rows are en-bloc confirmations carrying no issue/question/result — their title alone identifies them. Per-vote URL pattern vote{congress}{session}/vote_{c}_{s}_{NNNNN}.xml verified by fetching vote_119_2_00217.xml (200, 28,745 bytes, all 100 member positions). The index URL names the current congress/session and must be advanced when session 3 opens. Complements congress-gov-api, whose roll-call endpoint is House-only. |

## How we ingest it

| Term | Description |
|---|---|
| Channel | XML index |
| Method | Conditional GET of the current session's roll-call vote menu; the senate-votes adapter bounds enumeration to config.INDEX_LOOKBACK_DAYS and fetches one per-vote XML record per in-window vote. Stored under the VOTES collection (GUIDE §3 recorded votes), never AGENCYPR. |
| Adapter | senate-votes |
| Poll cadence | about every 60 minutes while the collector runs |
| Request budget | the agency class: at most 3,000 requests per day shared across every agency web source, counted from the fetch log (failed requests count too) |
| Politeness | robots.txt is honored as observed — including each host's crawl-delay, exactly — and every request identifies itself as fapd/0.1 (Free Agentic Publication Digester; +https://fapd.info/bot.html; contact: hustleyourcity@gmail.com); a refusal is recorded, never evaded |
| Capture and hash | captured raw content is hashed (SHA-256) into the day's committed provenance manifest, hash-chained day to day (PROVENANCE.md) |

## Ingestion health

**delivering** — 46 item(s) in the last 14 days; most recent 2026-12-20; 3 of 378 request(s) to www.senate.gov returned no content.

This label has held since 2026-12-01T00:53:50Z (UTC) and was last re-checked 2026-12-21T04:56:53Z (UTC).

Counts are of our own requests, retries included. A 4xx or 5xx is the server declining to return content — that may be load, maintenance, on-demand generation, or a limit the publisher sets, and we cannot tell which from outside. Nothing here is a measurement of the publisher.

## Ingestion statistics

These figures describe this project's ingestion of this source — items we recorded and requests we made — and nothing else. They are not a measurement of the publisher.

### Last 24 hours

Last 24 hours: 37 request(s) (37 answered, 0 returned no content) · 10 item(s) ingested

### Last 14 days

| Measure | Value |
|---|---|
| Items ingested | 46 in 14 days (3.29 per day) · most recent 2026-12-20 |
| Content length | 2,399 characters average, 2,056 median (shortest 133, longest 14,546) |
| Delivery mode | full — full article text, fetched from the item's own page |
| Our requests to www.senate.gov | 378 request(s) · 375 answered · 3 declined (4xx) · 0 server declined (5xx) · 0 no response — 0.8% returned no content |

last answered request 2026-12-21T05:00:28.398+00:00 UTC.

46 item(s) in the last 14 days; most recent 2026-12-20; 3 of 378 request(s) to www.senate.gov returned no content.

### All time

- **Our requests to www.senate.gov, all time (since 2026-08-01):** 3,740 request(s) · 3,323 answered · 417 returned no content

Request counts begin 2026-07-30, the day this service went into production; earlier development-machine traffic is excluded. Counts before 2026-08-03 include unmarked source-probe traffic; probes are labeled and excluded thereafter. Robots.txt checks, about one a day per host, are left out of these figures and of every health label: they fetch no publication, so a source's health rests on the requests that fetch its publications. They are still logged and counted against our request budget.

### Last 30 days, day by day

Each day runs midnight to midnight on Eastern time (Washington, D.C.), the publication day the digests use; the stored request stamps remain UTC.

| Day | Items ingested | Requests to www.senate.gov | Mean response time (ms) |
|---|---|---|---|
| 2026-11-22 | 0 | 25 | 196 |
| 2026-11-23 | 0 | 25 | 399 |
| 2026-11-24 | 0 | 25 | 149 |
| 2026-11-25 | 0 | 27 | 247 |
| 2026-11-26 | 0 | 25 | 202 |
| 2026-11-27 | 0 | 24 | 167 |
| 2026-11-28 | 0 | 25 | 145 |
| 2026-11-29 | 0 | 25 | 246 |
| 2026-11-30 | 1 | 27 | 178 |
| 2026-12-01 | 2 | 27 | 159 |
| 2026-12-02 | 5 | 29 | 161 |
| 2026-12-03 | 6 | 31 | 189 |
| 2026-12-04 | 0 | 26 | 196 |
| 2026-12-05 | 0 | 25 | 206 |
| 2026-12-06 | 0 | 26 | 181 |
| 2026-12-07 | 1 | 25 | 173 |
| 2026-12-08 | 4 | 30 | 190 |
| 2026-12-09 | 2 | 27 | 217 |
| 2026-12-10 | 2 | 29 | 198 |
| 2026-12-11 | 4 | 30 | 184 |
| 2026-12-12 | 0 | 25 | 192 |
| 2026-12-13 | 0 | 25 | 216 |
| 2026-12-14 | 1 | 25 | 224 |
| 2026-12-15 | 1 | 26 | 199 |
| 2026-12-16 | 5 | 31 | 189 |
| 2026-12-17 | 3 | 28 | 154 |
| 2026-12-18 | 12 | 37 | 136 |
| 2026-12-19 | 2 | 27 | 166 |
| 2026-12-20 | 10 | 37 | 154 |
| 2026-12-21 | 0 | 1 | 580 |

## Our ingestion assessment

**Model-written ingestion assessment**

We ingest the Senate.gov XML services through the senate-votes adapter, which reads the current session's roll-call vote menu and fetches one per-vote XML record for each vote inside the seven-day lookback. Full article text is fetched from each item's own page. Over the 14-day window we recorded 15 items, most recently dated 2026-11-30, at 1.07 per day, with a median of 2,052 characters, an average of 1,667, and a range of 136 to 2,103. Of 343 requests to www.senate.gov, 341 were answered and two returned no content, on 2026-11-25 and 2026-11-29. Health reads delivering. The source was set to unavailable on 2026-11-08 after HTTP 403 responses to our identified client from 2026-10-23 onward; the cause is not known to us. It returned to active after a fresh probe answered HTTP 200 on 2026-11-13. Votes taken during the unavailable period are not listed in digest section 7 for those days; their Congressional Record granules appear in section 1.3. The index URL names congress 119, session 2, and must be advanced when session 3 opens. Since the previous assessment on 2026-11-29, which recorded 17 items at 1.21 per day with health reading quiet, the count has fallen to 15, the most recent item date has moved from 2026-11-20 to 2026-11-30, and health has moved to delivering. The request count moved from 345 with three client errors to 343 with two no-content requests.

_Model-written assessment of our own ingestion, generated 2026-12-01 by haiku, prompt version 1, trigger: health-change. It restates our measured figures and is not official-record content._
