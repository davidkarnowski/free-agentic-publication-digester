<!-- Markdown twin of https://fapd.info/sources/whitehouse-briefing-room.html · Free Agentic Publication Digester -->
> This is the Markdown form of https://fapd.info/sources/whitehouse-briefing-room.html. Content is licensed CC BY 4.0
> (credit "FAPD — Free Agentic Publication Digester"); quoted official government
> text is public domain. For factual claims, cite the official source each item
> links to. Canonical source: `sources/registry.yaml (id: whitehouse-briefing-room)` in https://github.com/davidkarnowski/free-agentic-publication-digester.

# White House Briefing Room

active · ingestion health: delivering · Executive · Tier 1 · HTML index · Executive Office of the President

Official site: https://www.whitehouse.gov/briefing-room/ · All sources: [sources.md](../sources.md)

## What this source is

The White House briefing room is the Executive Office of the President's direct publication channel. It carries statements, releases, remarks, and presidential actions — executive orders and proclamations as first announced, ahead of their official compilation in DCPD — typically several items per day.

**Model-written orientation**

White House statements, remarks, press releases, and presidential actions released ahead of formal publication.

The White House Briefing Room is the direct publication channel of the Executive Office of the President, serving as the administration's primary means of communicating official actions, policy, and statements to the public and media. The Briefing Room publishes statements and remarks by the President and other administration officials, press releases on administration initiatives and policy announcements, remarks delivered at events and ceremonies, and presidential actions in the form of executive orders and proclamations.

The Briefing Room publishes these materials as they are announced, typically several items per day, making it a rapid channel for official White House communications. Executive orders and proclamations appear first in the Briefing Room and are later published in the Federal Register and in the official compilations maintained by the Government Publishing Office (the Daily Compilation of Presidential Documents and the Code of Federal Regulations). Presidential statements may address pending legislation, foreign policy, domestic policy initiatives, or ceremonial matters. Press releases cover administration announcements on policy, personnel, and initiatives. Remarks include speeches, statements on current events, and remarks at ceremonies.

Readers will find official statements on administration policy priorities and decisions, the full text of executive orders and proclamations upon signing, press releases on administration actions and announcements, and remarks by the President and senior officials. The Briefing Room serves the media, policymakers, legal researchers tracking presidential actions, government employees implementing presidential directives, and the public seeking to understand White House decisions and policy.

_Model-written orientation, generated 2026-09-29 by haiku, prompt version 1. It may draw on general knowledge of public institutions and is not official-record content._

## Identity and registry record

| Field | Value |
|---|---|
| Registry id | `whitehouse-briefing-room` |
| Agency / parent organization | Executive Office of the President |
| Branch | executive |
| Type | HTML index |
| Status | active |
| Tier | 1 |
| URL (home) | https://www.whitehouse.gov/briefing-room/ |
| URL (index) | https://www.whitehouse.gov/news/ |
| Registered | 2026-07-26 |
| Registry notes | Fast channel: the official compilation of the same material arrives later via the planned govinfo DCPD collection. Probed 2026-07-26: index reachable (HTTP 200), no RSS/Atom feed found or autodiscovered — HTML index diffing required. Research 2026-07-28: site confirmed WordPress (~2-3 items/day); the platform's /feed/ convention may be live or disabled (the first Trump-era site disabled WP RSS) — one feed-URL check at probe settles it. For presidential documents specifically, the Federal Register API's public-inspection endpoint (see federal-register-api) is the structured, official near-same-day channel and may obviate scraping this site. Probed 2026-07-31 (from the operator machine, outside the server's daily budget): reachable, HTTP 200, robots allows, but no machine-readable feed is advertised — ingestion waits on an html-index adapter, not on the publisher. Phase 5, 2026-07-31: the html-index adapter now exists and was run against this source's captured index bytes. Against the 2026-07-31 capture it reads listing has 87 article link(s); 10 dated inside the 7-day lookback, 0 dated outside it, 77 skipped for no readable date, and the entries it lists carry the publisher's own dates. Activation awaits the operator's polling-cadence decision (the agency class holds 500 requests a day). Probed live 2026-09-28 from the operator machine as a brief test, outside the server's budget (identified client, robots allows). ACTIVATED 2026-09-28 with the html-index adapter. Gate 3: /briefing-room/ now redirects to /news/, which is registered as the index. 10 entries dated inside the 7-day lookback (2026-09-24..27), each from the page's own <time datetime>, across releases, briefings-statements and fact-sheets. One was a proclamation under /presidential-actions/, already ingested into PRESACT by the presidential-action feeds, so index_exclude_path skips that prefix (9 remain) and no document lists in both section 6 and section 9. Under-coverage: the listing's first page only, so more new entries between two hourly polls than the page holds would not be seen; entries the parser cannot date are dropped, never observation-dated. |

## How we ingest it

| Term | Description |
|---|---|
| Channel | HTML index |
| Method | html-index adapter via AgencyClient — one listing fetch per poll, no article fetches (mode feed-only). |
| Adapter | html-index |
| Poll cadence | about every 60 minutes while the collector runs |
| Request budget | the agency class: at most 3,000 requests per day shared across every agency web source, counted from the fetch log (failed requests count too) |
| Politeness | robots.txt is honored as observed — including each host's crawl-delay, exactly — and every request identifies itself as fapd/0.1 (Free Agentic Publication Digester; +https://fapd.info/bot.html; contact: hustleyourcity@gmail.com); a refusal is recorded, never evaded |
| Capture and hash | captured raw content is hashed (SHA-256) into the day's committed provenance manifest, hash-chained day to day (PROVENANCE.md) |

## Ingestion health

**delivering** — 30 item(s) in the last 14 days; most recent 2026-12-29; 0 of 1317 request(s) to www.whitehouse.gov returned no content.

This label has held since 2026-09-28T18:49:43Z (UTC) and was last re-checked 2026-12-30T04:49:43Z (UTC).

Counts are of our own requests, retries included. A 4xx or 5xx is the server declining to return content — that may be load, maintenance, on-demand generation, or a limit the publisher sets, and we cannot tell which from outside. Nothing here is a measurement of the publisher.

## Ingestion statistics

These figures describe this project's ingestion of this source — items we recorded and requests we made — and nothing else. They are not a measurement of the publisher.

### Last 24 hours

Last 24 hours: 100 request(s) (100 answered, 0 returned no content) · 2 item(s) ingested

### Last 14 days

| Measure | Value |
|---|---|
| Items ingested | 30 in 14 days (2.14 per day) · most recent 2026-12-29 |
| Content length | 116 characters average, 120 median (shortest 60, longest 161) |
| Delivery mode | feed-only — the feed's own summary — the source publishes no more than this through this channel |
| Our requests to www.whitehouse.gov | 1,317 request(s) · 1,317 answered · 0 declined (4xx) · 0 server declined (5xx) · 0 no response — 0.0% returned no content |

last answered request 2026-12-30T05:00:15.871+00:00 UTC; this host serves 4 registered sources, so these figures are host-wide.

30 item(s) in the last 14 days; most recent 2026-12-29; 0 of 1317 request(s) to www.whitehouse.gov returned no content.

### All time

- **Our requests to www.whitehouse.gov, all time (since 2026-08-06):** 12,125 request(s) · 12,108 answered · 17 returned no content

This host serves 4 registered sources, so these figures are host-wide.

Request counts begin 2026-07-30, the day this service went into production; earlier development-machine traffic is excluded. Counts before 2026-08-03 include unmarked source-probe traffic; probes are labeled and excluded thereafter. Robots.txt checks, about one a day per host, are left out of these figures and of every health label: they fetch no publication, so a source's health rests on the requests that fetch its publications. They are still logged and counted against our request budget.

### Last 30 days, day by day

Each day runs midnight to midnight on Eastern time (Washington, D.C.), the publication day the digests use; the stored request stamps remain UTC.

| Day | Items ingested | Requests to www.whitehouse.gov (host-wide) | Mean response time (ms) |
|---|---|---|---|
| 2026-12-01 | 3 | 100 | 93 |
| 2026-12-02 | 5 | 96 | 83 |
| 2026-12-03 | 4 | 105 | 77 |
| 2026-12-04 | 3 | 103 | 77 |
| 2026-12-05 | 1 | 100 | 66 |
| 2026-12-06 | 1 | 96 | 76 |
| 2026-12-07 | 1 | 100 | 82 |
| 2026-12-08 | 4 | 100 | 78 |
| 2026-12-09 | 2 | 102 | 99 |
| 2026-12-10 | 4 | 103 | 89 |
| 2026-12-11 | 2 | 113 | 71 |
| 2026-12-12 | 2 | 100 | 68 |
| 2026-12-13 | 1 | 100 | 70 |
| 2026-12-14 | 6 | 100 | 90 |
| 2026-12-15 | 6 | 102 | 72 |
| 2026-12-16 | 5 | 100 | 84 |
| 2026-12-17 | 4 | 100 | 82 |
| 2026-12-18 | 4 | 100 | 89 |
| 2026-12-19 | 1 | 100 | 71 |
| 2026-12-20 | 2 | 108 | 69 |
| 2026-12-21 | 2 | 97 | 78 |
| 2026-12-22 | 1 | 100 | 78 |
| 2026-12-23 | 4 | 108 | 66 |
| 2026-12-24 | 3 | 100 | 68 |
| 2026-12-25 | 1 | 104 | 67 |
| 2026-12-26 | 0 | 100 | 73 |
| 2026-12-27 | 0 | 96 | 76 |
| 2026-12-28 | 6 | 100 | 65 |
| 2026-12-29 | 2 | 100 | 78 |
| 2026-12-30 | 0 | 4 | 113 |

## Our ingestion assessment

**Model-written ingestion assessment**

We ingest the White House briefing room through an HTML index of the /news/ listing, since /briefing-room/ redirects there. We run in feed-only mode with one listing request per poll and no article pages. The listing carries releases, briefings and statements, and fact sheets. Items under /presidential-actions/ are excluded by an index_exclude_path setting because the presidential-action feeds already ingest them. Entries we cannot date are dropped rather than dated by observation, and only the first page of the listing is read. In the current 14-day window we recorded 30 items, a rate of 2.14 per day, with the most recent dated 2026-12-29. Item text averages 116 characters (median 120, range 60 to 161). Of 1,317 requests to www.whitehouse.gov, all were answered with no requests returning no content, and the host is shared with four registered sources. Health reads delivering. Compared with the previous assessment of 2026-11-29, the item count rose from 29 to 30, the most recent date moved from 2026-11-25 to 2026-12-29, average length fell from 121 to 116 characters, and requests moved from 1,322 to 1,317, all answered.

_Model-written assessment of our own ingestion, generated 2026-12-30 by haiku, prompt version 1, trigger: age-30d. It restates our measured figures and is not official-record content._
