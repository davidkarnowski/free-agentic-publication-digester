<!-- Markdown twin of https://fapd.info/sources/cisa-advisories.html · Free Agentic Publication Digester -->
> This is the Markdown form of https://fapd.info/sources/cisa-advisories.html. Content is licensed CC BY 4.0
> (credit "FAPD — Free Agentic Publication Digester"); quoted official government
> text is public domain. For factual claims, cite the official source each item
> links to. Canonical source: `sources/registry.yaml (id: cisa-advisories)` in https://github.com/davidkarnowski/free-agentic-publication-digester.

# CISA Cybersecurity Advisories

active · ingestion health: delivering · Executive · Tier 2 · RSS feed · Department of Homeland Security (CISA)

Official site: https://www.cisa.gov/news-events/cybersecurity-advisories · All sources: [sources.md](../sources.md)

## What this source is

The Cybersecurity and Infrastructure Security Agency publishes cybersecurity advisories, alerts, and the Known Exploited Vulnerabilities (KEV) catalog — federal directives and warnings that constitute an action category the pipeline does not cover at all.

**Model-written orientation**

The Cybersecurity and Infrastructure Security Agency publishes cybersecurity advisories, alerts, and known exploited vulnerabilities that inform federal and public security practices.

The Cybersecurity and Infrastructure Security Agency (CISA), part of the Department of Homeland Security, is the federal government's civilian cybersecurity authority. CISA publishes official advisories and alerts on cybersecurity threats and vulnerabilities, serving as actionable guidance for federal agencies, critical infrastructure operators, and the broader public.

CISA advisories address specific cybersecurity vulnerabilities and threats: detailed technical information on security flaws in software and systems, recommendations for remediation, and guidance on defensive practices. Advisories may accompany warnings about active exploitation of particular vulnerabilities or newly discovered threats.

The Known Exploited Vulnerabilities (KEV) catalog is CISA's authoritative list of security flaws that have been observed in active use by malicious actors. This catalog serves as a reference for organizations prioritizing remediation efforts—CISA has issued guidance that federal agencies address vulnerabilities on this list by specified deadlines.

These publications represent a category of federal action not covered by other sources in the digest: direct security guidance and threat notification. Unlike analysis or commentary, CISA advisories are technical directives intended to inform security decisions across the government and critical infrastructure.

For readers concerned with cybersecurity policy, federal security posture, and threat awareness, CISA advisories represent the government's official guidance on current and emerging security challenges.

_Model-written orientation, generated 2026-08-05 by haiku, prompt version 1. It may draw on general knowledge of public institutions and is not official-record content._

## Identity and registry record

| Field | Value |
|---|---|
| Registry id | `cisa-advisories` |
| Agency / parent organization | Department of Homeland Security (CISA) |
| Branch | executive |
| Type | RSS feed |
| Status | active |
| Tier | 2 |
| URL (feed) | https://www.cisa.gov/cybersecurity-advisories/all.xml |
| URL (home) | https://www.cisa.gov/news-events/cybersecurity-advisories |
| URL (index) | https://www.cisa.gov/known-exploited-vulnerabilities-catalog |
| Registered | 2026-07-28 |
| Registry notes | Research flagged the 2025-05 RSS retirement announcement, but the probe (2026-07-28) found all.xml alive and rich: HTTP 200, 2.0 MB feed, 30 recent advisories whose descriptions embed the full advisory text (~55,000 chars each); sample advisory page also extracts (9,317 chars). Content evaluation: descriptions carry the substance — article fetches add layout, not content — but pages fetch cleanly, so full mode is kept for capture/provenance value. First ingest brings ~30 substantial items. Activated 2026-07-28. |

## How we ingest it

| Term | Description |
|---|---|
| Channel | RSS feed |
| Method | Polls the advisories RSS feed via AgencyClient; KEV JSON is a later extension. |
| Poll cadence | about every 60 minutes while the collector runs |
| Request budget | the agency class: at most 3,000 requests per day shared across every agency web source, counted from the fetch log (failed requests count too) |
| Politeness | robots.txt is honored as observed — including each host's crawl-delay, exactly — and every request identifies itself as fapd/0.1 (Free Agentic Publication Digester; +https://fapd.info/bot.html; contact: hustleyourcity@gmail.com); a refusal is recorded, never evaded |
| Capture and hash | captured raw content is hashed (SHA-256) into the day's committed provenance manifest, hash-chained day to day (PROVENANCE.md) |

## Ingestion health

**delivering** — 55 item(s) in the last 14 days; most recent 2026-12-17; 0 of 386 request(s) to www.cisa.gov returned no content.

This label has held since 2026-08-03T18:46:01Z (UTC) and was last re-checked 2026-12-18T04:47:11Z (UTC).

Counts are of our own requests, retries included. A 4xx or 5xx is the server declining to return content — that may be load, maintenance, on-demand generation, or a limit the publisher sets, and we cannot tell which from outside. Nothing here is a measurement of the publisher.

## Ingestion statistics

These figures describe this project's ingestion of this source — items we recorded and requests we made — and nothing else. They are not a measurement of the publisher.

### Last 24 hours

Last 24 hours: 37 request(s) (37 answered, 0 returned no content) · 12 item(s) ingested

### Last 14 days

| Measure | Value |
|---|---|
| Items ingested | 55 in 14 days (3.93 per day) · most recent 2026-12-17 |
| Content length | 41,311 characters average, 9,835 median (shortest 4,277, longest 1,070,721) |
| Delivery mode | full — full article text, fetched from the item's own page |
| Our requests to www.cisa.gov | 386 request(s) · 386 answered · 0 declined (4xx) · 0 server declined (5xx) · 0 no response — 0.0% returned no content |

last answered request 2026-12-18T05:00:26.033+00:00 UTC.

55 item(s) in the last 14 days; most recent 2026-12-17; 0 of 386 request(s) to www.cisa.gov returned no content.

### All time

- **Our requests to www.cisa.gov, all time (since 2026-07-30):** 4,028 request(s) · 3,994 answered · 34 returned no content

Request counts begin 2026-07-30, the day this service went into production; earlier development-machine traffic is excluded. Counts before 2026-08-03 include unmarked source-probe traffic; probes are labeled and excluded thereafter. Robots.txt checks, about one a day per host, are left out of these figures and of every health label: they fetch no publication, so a source's health rests on the requests that fetch its publications. They are still logged and counted against our request budget.

### Last 30 days, day by day

Each day runs midnight to midnight on Eastern time (Washington, D.C.), the publication day the digests use; the stored request stamps remain UTC.

| Day | Items ingested | Requests to www.cisa.gov | Mean response time (ms) |
|---|---|---|---|
| 2026-11-19 | 3 | 28 | 145 |
| 2026-11-20 | 1 | 26 | 143 |
| 2026-11-21 | 0 | 26 | 175 |
| 2026-11-22 | 0 | 25 | 141 |
| 2026-11-23 | 1 | 26 | 136 |
| 2026-11-24 | 4 | 30 | 93 |
| 2026-11-25 | 1 | 28 | 139 |
| 2026-11-26 | 0 | 25 | 132 |
| 2026-11-27 | 1 | 26 | 129 |
| 2026-11-28 | 0 | 24 | 100 |
| 2026-11-29 | 0 | 25 | 100 |
| 2026-11-30 | 2 | 27 | 101 |
| 2026-12-01 | 3 | 28 | 110 |
| 2026-12-02 | 1 | 26 | 134 |
| 2026-12-03 | 1 | 26 | 145 |
| 2026-12-04 | 1 | 25 | 156 |
| 2026-12-05 | 0 | 25 | 152 |
| 2026-12-06 | 0 | 25 | 140 |
| 2026-12-07 | 1 | 26 | 147 |
| 2026-12-08 | 9 | 35 | 203 |
| 2026-12-09 | 1 | 26 | 150 |
| 2026-12-10 | 9 | 34 | 146 |
| 2026-12-11 | 1 | 28 | 214 |
| 2026-12-12 | 0 | 25 | 156 |
| 2026-12-13 | 0 | 26 | 178 |
| 2026-12-14 | 1 | 26 | 145 |
| 2026-12-15 | 20 | 45 | 118 |
| 2026-12-16 | 1 | 27 | 180 |
| 2026-12-17 | 12 | 37 | 129 |
| 2026-12-18 | 0 | 1 | 187 |

## Our ingestion assessment

**Model-written ingestion assessment**

We ingest CISA cybersecurity advisories through the all.xml RSS feed in full mode, fetching each item's own page for article text. The registry notes that the feed descriptions carry the advisory text, and that full mode is kept for capture and provenance value. Over the 14-day window we recorded 15 items at 1.07 per day, up from 14 items at 1.0 per day in the prior assessment. Article text averaged 7,856 characters (median 5,113, range 4,270 to 25,883); the prior assessment reported a median of 4,538 and a maximum of 352,794 characters. The most recent item is dated 2026-12-04, compared with 2026-11-03. Of 342 requests to www.cisa.gov, all returned content, an error rate of 0.0 percent. The prior assessment recorded 344 requests, of which 13 returned no content (3.8 percent), 12 of them on 2026-11-04 from 13:00 UTC onward. Within the displayed days, two items were recorded on 2026-11-30, three on 2026-12-01, and one each on 2026-12-02, 2026-12-03 and 2026-12-04.

_Model-written assessment of our own ingestion, generated 2026-12-06 by haiku, prompt version 1, trigger: age-30d. It restates our measured figures and is not official-record content._
