<!-- Markdown twin of https://fapd.info/sources/nist-news.html · Free Agentic Publication Digester -->
> This is the Markdown form of https://fapd.info/sources/nist-news.html. Content is licensed CC BY 4.0
> (credit "FAPD — Free Agentic Publication Digester"); quoted official government
> text is public domain. For factual claims, cite the official source each item
> links to. Canonical source: `sources/registry.yaml (id: nist-news)` in https://github.com/davidkarnowski/free-agentic-publication-digester.

# NIST News

active · ingestion health: delivering · Executive · Tier 2 · RSS feed · Department of Commerce

Official site: https://www.nist.gov/news-events/news · All sources: [sources.md](../sources.md)

## What this source is

The National Institute of Standards and Technology, within Commerce, develops measurement science and technical standards. Its news index carries announcements on standards publications, research results, and technology programs, typically several items per week.

**Model-written orientation**

The National Institute of Standards and Technology (NIST), within the Commerce Department, publishes news on standards development, measurement science research, and technology programs.

The National Institute of Standards and Technology (NIST) is a non-regulatory agency of the U.S. Department of Commerce. Founded in 1901 as the National Bureau of Standards, NIST conducts research and develops standards and technical guidelines across a wide range of scientific, technological, and industrial applications. The institute maintains laboratories, develops measurement science, and collaborates with industry, academia, and other government agencies.

NIST's news channel covers announcements related to the institute's research programs, published standards, technology initiatives, and partnerships. Content typically includes notices of new or updated standards publications, results from laboratory research programs, announcements of research collaborations, information about NIST conferences and technical working groups, organizational changes, and program updates. The news feed provides both broad announcements and specialized topic-specific updates.

Items appearing in this digest from NIST will reflect news the agency has chosen to publish. These may include published or revised standards in various technical fields, research project completions or breakthroughs, partnerships with private companies or academic institutions, grant opportunities, cybersecurity standards or guidelines, manufacturing technology development, or organizational announcements. NIST's publications serve industry, government, and the public by establishing technical baselines and advancing measurement science.

NIST's role as a standards-development agency means its publications carry significant weight across multiple sectors. The institute produces standards and guidelines used in manufacturing, cybersecurity, healthcare, energy, and many other fields. The news channel provides a direct window into what standards and research initiatives NIST is prioritizing and completing.

_Model-written orientation, generated 2026-08-05 by haiku, prompt version 1. It may draw on general knowledge of public institutions and is not official-record content._

## Identity and registry record

| Field | Value |
|---|---|
| Registry id | `nist-news` |
| Agency / parent organization | Department of Commerce |
| Branch | executive |
| Type | RSS feed |
| Status | active |
| Tier | 2 |
| URL (feed) | https://www.nist.gov/news-events/news/rss.xml |
| URL (home) | https://www.nist.gov/news-events/news |
| Registered | 2026-07-26 |
| Registry notes | Probed 2026-07-26: no feed autodiscovered in the index HTML — but NIST's own feed documentation page (nist.gov/pao/nist-rss-feeds) lists news-events/news/rss.xml plus ~24 topic feeds and 4 blogs; autodiscovery alone under-finds. Re-probed 2026-07-28 at the documented URL: verified end-to-end — 40 items, short teaser descriptions (~134 chars), sample article page extracted cleanly. Content evaluation: article fetch is the substance (descriptions are teasers); ~24 topic feeds remain unregistered depth. Activated 2026-07-28. |

## How we ingest it

| Term | Description |
|---|---|
| Channel | RSS feed |
| Method | Polls the documented news RSS feed via AgencyClient. |
| Poll cadence | about every 60 minutes while the collector runs |
| Request budget | the agency class: at most 3,000 requests per day shared across every agency web source, counted from the fetch log (failed requests count too) |
| Politeness | robots.txt is honored as observed — including each host's crawl-delay, exactly — and every request identifies itself as fapd/0.1 (Free Agentic Publication Digester; +https://fapd.info/bot.html; contact: hustleyourcity@gmail.com); a refusal is recorded, never evaded |
| Capture and hash | captured raw content is hashed (SHA-256) into the day's committed provenance manifest, hash-chained day to day (PROVENANCE.md) |

## Ingestion health

**delivering** — 2 item(s) in the last 14 days; most recent 2026-12-30; 0 of 333 request(s) to www.nist.gov returned no content.

This label has held since 2026-12-30T22:58:53Z (UTC) and was last re-checked 2026-12-31T04:53:37Z (UTC).

Counts are of our own requests, retries included. A 4xx or 5xx is the server declining to return content — that may be load, maintenance, on-demand generation, or a limit the publisher sets, and we cannot tell which from outside. Nothing here is a measurement of the publisher.

## Ingestion statistics

These figures describe this project's ingestion of this source — items we recorded and requests we made — and nothing else. They are not a measurement of the publisher.

### Last 24 hours

Last 24 hours: 26 request(s) (26 answered, 0 returned no content) · 1 item(s) ingested

### Last 14 days

| Measure | Value |
|---|---|
| Items ingested | 2 in 14 days (0.14 per day) · most recent 2026-12-30 |
| Content length | 9,584 characters average, 9,584 median (shortest 7,009, longest 12,160) |
| Delivery mode | full — full article text, fetched from the item's own page |
| Our requests to www.nist.gov | 333 request(s) · 333 answered · 0 declined (4xx) · 0 server declined (5xx) · 0 no response — 0.0% returned no content |

last answered request 2026-12-31T05:01:04.540+00:00 UTC.

2 item(s) in the last 14 days; most recent 2026-12-30; 0 of 333 request(s) to www.nist.gov returned no content.

### All time

- **Our requests to www.nist.gov, all time (since 2026-07-30):** 4,052 request(s) · 4,046 answered · 6 returned no content

Request counts begin 2026-07-30, the day this service went into production; earlier development-machine traffic is excluded. Counts before 2026-08-03 include unmarked source-probe traffic; probes are labeled and excluded thereafter. Robots.txt checks, about one a day per host, are left out of these figures and of every health label: they fetch no publication, so a source's health rests on the requests that fetch its publications. They are still logged and counted against our request budget.

### Last 30 days, day by day

Each day runs midnight to midnight on Eastern time (Washington, D.C.), the publication day the digests use; the stored request stamps remain UTC.

| Day | Items ingested | Requests to www.nist.gov | Mean response time (ms) |
|---|---|---|---|
| 2026-12-02 | 1 | 26 | 129 |
| 2026-12-03 | 0 | 25 | 128 |
| 2026-12-04 | 0 | 25 | 129 |
| 2026-12-05 | 0 | 25 | 137 |
| 2026-12-06 | 0 | 25 | 138 |
| 2026-12-07 | 0 | 24 | 161 |
| 2026-12-08 | 1 | 26 | 153 |
| 2026-12-09 | 1 | 27 | 148 |
| 2026-12-10 | 0 | 27 | 136 |
| 2026-12-11 | 0 | 26 | 137 |
| 2026-12-12 | 0 | 25 | 119 |
| 2026-12-13 | 0 | 25 | 126 |
| 2026-12-14 | 0 | 25 | 153 |
| 2026-12-15 | 0 | 25 | 149 |
| 2026-12-16 | 0 | 26 | 136 |
| 2026-12-17 | 1 | 26 | 126 |
| 2026-12-18 | 1 | 26 | 131 |
| 2026-12-19 | 0 | 26 | 118 |
| 2026-12-20 | 0 | 28 | 130 |
| 2026-12-21 | 0 | 24 | 136 |
| 2026-12-22 | 0 | 26 | 122 |
| 2026-12-23 | 0 | 25 | 123 |
| 2026-12-24 | 0 | 25 | 112 |
| 2026-12-25 | 0 | 26 | 137 |
| 2026-12-26 | 0 | 25 | 115 |
| 2026-12-27 | 0 | 24 | 131 |
| 2026-12-28 | 0 | 25 | 137 |
| 2026-12-29 | 0 | 26 | 200 |
| 2026-12-30 | 1 | 26 | 127 |
| 2026-12-31 | 0 | 1 | 116 |

## Our ingestion assessment

**Model-written ingestion assessment**

Our ingestion of NIST News uses the documented news RSS feed, and full article text is fetched from each item's own page because the feed descriptions are teasers of about 134 characters. The source was activated on 2026-07-28. Only the news feed is registered; the roughly 24 topic feeds listed in the agency's feed documentation are not. Over the 14-day window we measured 2 items at 0.14 per day, the most recent dated 2026-12-30, and health reads delivering. Extracted article text ranges from 7,009 to 12,160 characters, with a median and average of 9,584. Of 333 requests to www.nist.gov, all were answered and none returned no content. The collector shows no consecutive errors, and the registry notes record no delivery incident. Compared with the 2026-12-27 assessment, which recorded 2 items at 0.14 per day with the most recent dated 2026-12-18, the window count and rate are unchanged. The most recent date advanced to 2026-12-30, the minimum text length fell from 8,441 to 7,009 characters, the average fell from 10,300 to 9,584 characters, and the request count fell from 334 to 333, all answered.

_Model-written assessment of our own ingestion, generated 2026-12-31 by haiku, prompt version 1, trigger: health-change. It restates our measured figures and is not official-record content._
