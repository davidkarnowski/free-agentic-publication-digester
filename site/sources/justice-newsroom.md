<!-- Markdown twin of https://fapd.info/sources/justice-newsroom.html · Free Agentic Publication Digester -->
> This is the Markdown form of https://fapd.info/sources/justice-newsroom.html. Content is licensed CC BY 4.0
> (credit "FAPD — Free Agentic Publication Digester"); quoted official government
> text is public domain. For factual claims, cite the official source each item
> links to. Canonical source: `sources/registry.yaml (id: justice-newsroom)` in https://github.com/davidkarnowski/free-agentic-publication-digester.

# Justice Press Releases

active · ingestion health: degraded · Executive · Tier 1 · RSS feed · Department of Justice

Official site: https://www.justice.gov/news · All sources: [sources.md](../sources.md)

## What this source is

The Department of Justice enforces federal law and represents the United States in court. Its Office of Public Affairs channel carries national press releases — indictments, plea agreements, settlements, and policy announcements — typically many items per business day across litigating divisions.

**Model-written orientation**

The Department of Justice publishes press releases on federal law enforcement, litigation outcomes, and legal policy through its Office of Public Affairs, covering criminal prosecutions, civil litigation, and policy announcements.

The Department of Justice enforces federal law and represents the United States in litigation. Its Office of Public Affairs channel serves as the official press release mechanism for departmental announcements to the press and public. The Justice Department publishes many releases per business day during typical operational periods, reflecting the scope and complexity of federal law enforcement.

The department's litigating divisions and components conduct distinct enforcement activities: the Criminal Division handles federal crimes; the Civil Division represents the United States in civil litigation; the Antitrust Division addresses anticompetitive business conduct; the Tax Division pursues federal tax enforcement and litigation; the Civil Rights Division enforces federal civil rights laws; and U.S. Attorneys' Offices, located in judicial districts across the country, prosecute federal crimes in their districts. The news channel carries announcements from all these components.

Readers will encounter releases on federal criminal prosecutions (indictments, plea agreements, convictions, sentencing), civil litigation outcomes, antitrust investigations or enforcement actions, tax prosecutions, civil rights enforcement, and policy statements on legal matters within the department's authority. Each release is attributed to the specific division or U.S. Attorney's Office that handled the matter, providing readers information about which part of the federal government took action.

The news feed carries the most recent releases with full descriptions and links to department pages with additional detail. Volume of releases varies based on enforcement activity; heavy prosecution periods or major legal actions may generate many releases per day, while quieter periods may have fewer. The Justice Department also publishes separate channels for specific divisions and regional U.S. Attorneys' Offices.

_Model-written orientation, generated 2026-08-04 by haiku, prompt version 1. It may draw on general knowledge of public institutions and is not official-record content._

## Identity and registry record

| Field | Value |
|---|---|
| Registry id | `justice-newsroom` |
| Agency / parent organization | Department of Justice |
| Branch | executive |
| Type | RSS feed |
| Status | active |
| Tier | 1 |
| URL (feed) | https://www.justice.gov/feeds/justice-news.xml?type=All&component%5B436%5D=436&organization=All |
| URL (home) | https://www.justice.gov/news |
| Registered | 2026-07-26 |
| Registry notes | Probed 2026-07-26: HTTP 404 at the old /feeds/opa/justice-news.xml path — a stale path, not a block. Re-probed 2026-07-28 at the corrected URL: feed verified — 25 items, ~250-char descriptions; the probe's single sample article extracted (3,117 chars). First full ingest 2026-07-28 revealed the catch: sustained article fetching (25 pages at the host's own 10s crawl-delay) is answered with Akamai bm-verify challenge interstitials (~2.5 KB, no content) — captured as evidence. Following the challenge URL would be bot-check circumvention, which we never do, so the posture is feed-only (adapter rss-feed-only): titles + descriptions, honestly disclosed per item. Content evaluation: DOJ publishes many items per business day; 25-item feed depth can under-cover heavy days — disclosed; division/USAO sibling feeds are the expansion path. A working DOJ feed also partially covers DEA and ATF (their enforcement news is republished here, DOJ-attributed). Activated 2026-07-28 (feed-only). Email sibling registered 2026-07-29: justice-email and usattorneys-email (GUIDE §3 email class; the web status here is unchanged). |

## How we ingest it

| Term | Description |
|---|---|
| Channel | RSS feed |
| Method | Polls the Drupal views news feed (component parameter filters to Office of Public Affairs) via AgencyClient, feed metadata only. |
| Adapter | rss-feed-only |
| Poll cadence | about every 60 minutes while the collector runs |
| Request budget | the agency class: at most 3,000 requests per day shared across every agency web source, counted from the fetch log (failed requests count too) |
| Politeness | robots.txt is honored as observed — including each host's crawl-delay, exactly — and every request identifies itself as fapd/0.1 (Free Agentic Publication Digester; +https://fapd.info/bot.html; contact: hustleyourcity@gmail.com); a refusal is recorded, never evaded |
| Capture and hash | captured raw content is hashed (SHA-256) into the day's committed provenance manifest, hash-chained day to day (PROVENANCE.md) |

## Ingestion health

**degraded** — The collector for this source has recorded 3 consecutive failed cycles (threshold 3).

This label has held since 2026-12-22T01:37:32Z (UTC) and was last re-checked 2026-12-22T04:56:37Z (UTC).

Counts are of our own requests, retries included. A 4xx or 5xx is the server declining to return content — that may be load, maintenance, on-demand generation, or a limit the publisher sets, and we cannot tell which from outside. Nothing here is a measurement of the publisher.

## Ingestion statistics

These figures describe this project's ingestion of this source — items we recorded and requests we made — and nothing else. They are not a measurement of the publisher.

### Last 24 hours

Last 24 hours: 16 request(s) (14 answered, 2 returned no content) · 14 item(s) ingested

### Last 14 days

| Measure | Value |
|---|---|
| Items ingested | 606 in 14 days (43.29 per day) · most recent 2026-12-21 |
| Content length | 321 characters average, 317 median (shortest 27, longest 1,525) |
| Delivery mode | feed-only — the feed's own summary — the source publishes no more than this through this channel |
| Our requests to www.justice.gov | 323 request(s) · 315 answered · 8 declined (4xx) · 0 server declined (5xx) · 0 no response — 2.5% returned no content |
| Collector | 3 consecutive cycle(s) ended in an error; last completed cycle 2026-12-21T18:01:31Z |

last answered request 2026-12-21T18:01:25.458+00:00 UTC.

The collector for this source has recorded 3 consecutive failed cycles (threshold 3).

### All time

- **Our requests to www.justice.gov, all time (since 2026-07-30):** 3,803 request(s) · 3,727 answered · 76 returned no content

Request counts begin 2026-07-30, the day this service went into production; earlier development-machine traffic is excluded. Counts before 2026-08-03 include unmarked source-probe traffic; probes are labeled and excluded thereafter. Robots.txt checks, about one a day per host, are left out of these figures and of every health label: they fetch no publication, so a source's health rests on the requests that fetch its publications. They are still logged and counted against our request budget.

### Last 30 days, day by day

Each day runs midnight to midnight on Eastern time (Washington, D.C.), the publication day the digests use; the stored request stamps remain UTC.

| Day | Items ingested | Requests to www.justice.gov | Mean response time (ms) |
|---|---|---|---|
| 2026-11-23 | 76 | 25 | 629 |
| 2026-11-24 | 34 | 29 | 235 |
| 2026-11-25 | 46 | 26 | 267 |
| 2026-11-26 | 17 | 25 | 221 |
| 2026-11-27 | 0 | 25 | 308 |
| 2026-11-28 | 0 | 25 | 175 |
| 2026-11-29 | 10 | 25 | 197 |
| 2026-11-30 | 35 | 25 | 332 |
| 2026-12-01 | 72 | 25 | 309 |
| 2026-12-02 | 50 | 24 | 404 |
| 2026-12-03 | 48 | 25 | 328 |
| 2026-12-04 | 28 | 25 | 277 |
| 2026-12-05 | 0 | 25 | 284 |
| 2026-12-06 | 0 | 24 | 234 |
| 2026-12-07 | 74 | 25 | 343 |
| 2026-12-08 | 73 | 25 | 564 |
| 2026-12-09 | 76 | 26 | 357 |
| 2026-12-10 | 75 | 26 | 393 |
| 2026-12-11 | 46 | 27 | 393 |
| 2026-12-12 | 0 | 25 | 303 |
| 2026-12-13 | 17 | 25 | 393 |
| 2026-12-14 | 49 | 25 | 532 |
| 2026-12-15 | 84 | 25 | 405 |
| 2026-12-16 | 82 | 25 | 502 |
| 2026-12-17 | 99 | 25 | 356 |
| 2026-12-18 | 56 | 25 | 432 |
| 2026-12-19 | 8 | 25 | 282 |
| 2026-12-20 | 0 | 27 | 328 |
| 2026-12-21 | 14 | 17 | 380 |
| 2026-12-22 | 0 | 0 | — |

## Our ingestion assessment

**Model-written ingestion assessment**

This source is measured in feed-only delivery mode, delivering the feed's own summaries because the publisher provides no further content through this channel. Over the 14-day observation window, we recorded 606 items at an average rate of approximately 43 items per day. Measured character counts average 321, with a median of 317 and a range from 27 to 1,525 characters. Daily activity varies, with notable item counts on business days and lower counts on weekends, alongside occasional hourly request failures. The www.justice.gov host recorded a fetch error rate of 2.5 percent across 323 attempts. Registry notes document a 404 response on a stale feed path during initial probing on 2026-07-26, and Akamai challenge interstitials returned during sustained article crawling on 2026-07-28, which led to adopting the current feed-only posture. The collector currently reports three consecutive failed cycles, resulting in a degraded health status. Compared with the previous assessment on 2026-12-06, total item volume and daily rate have increased, the host error rate has decreased from 7.3 percent, the last item date has advanced to 2026-12-21, and the health status has transitioned to degraded due to consecutive collection errors.

_Model-written assessment of our own ingestion, generated 2026-12-22 by gemini-2.5-flash, prompt version 1, trigger: health-change. It restates our measured figures and is not official-record content._
