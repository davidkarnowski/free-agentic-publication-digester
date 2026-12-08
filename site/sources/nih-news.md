<!-- Markdown twin of https://fapd.info/sources/nih-news.html · Free Agentic Publication Digester -->
> This is the Markdown form of https://fapd.info/sources/nih-news.html. Content is licensed CC BY 4.0
> (credit "FAPD — Free Agentic Publication Digester"); quoted official government
> text is public domain. For factual claims, cite the official source each item
> links to. Canonical source: `sources/registry.yaml (id: nih-news)` in https://github.com/davidkarnowski/free-agentic-publication-digester.

# NIH News Releases

active · ingestion health: delivering · Executive · Tier 2 · RSS feed · Department of Health and Human Services

Official site: https://www.nih.gov/news-events/news-releases · All sources: [sources.md](../sources.md)

## What this source is

The National Institutes of Health is the federal biomedical research agency within HHS. Its news-release index carries announcements of research findings, grant programs, and institute actions, typically one or more items per business day.

**Model-written orientation**

The National Institutes of Health, the federal biomedical research agency within the Department of Health and Human Services, publishes announcements of research discoveries and grant programs.

The National Institutes of Health (NIH) is the federal government's primary research agency supporting biomedical and behavioral science. Part of the Department of Health and Human Services, NIH conducts intramural research in its own laboratories on the NIH campus in Maryland and supports extramural research through grants to universities, medical schools, research hospitals, and independent research institutions across the nation and internationally. With an annual budget of tens of billions of dollars, NIH is among the world's largest funding sources for medical research.

NIH is organized into twenty-seven institutes and centers (ICs), each focused on particular diseases or research areas: the National Cancer Institute, National Heart, Lung, and Blood Institute, National Institute of Diabetes and Digestive and Kidney Diseases, and many others. Each IC manages research programs, training initiatives, and intramural labs within its domain. NIH research spans basic science (molecular biology, genetics, neuroscience) to clinical investigation and translational research aimed at developing new treatments and therapies. The agency also funds science education and training for the next generation of biomedical researchers.

In this digest, you will see NIH announcements of research discoveries from NIH-supported scientists, major grant awards and program announcements, updates on research initiatives and collaborative consortia, and statements from NIH leadership. The news releases highlight significant research findings, new funding opportunities, and scientific advances with potential bearing on human health. NIH news typically includes links to peer-reviewed publications, detailed research descriptions, and information on grant programs, serving researchers, healthcare professionals, patients, and the science-interested public.

_Model-written orientation, generated 2026-08-07 by haiku, prompt version 1. It may draw on general knowledge of public institutions and is not official-record content._

## Identity and registry record

| Field | Value |
|---|---|
| Registry id | `nih-news` |
| Agency / parent organization | Department of Health and Human Services |
| Branch | executive |
| Type | RSS feed |
| Status | active |
| Tier | 2 |
| URL (feed) | https://www.nih.gov/news-releases/feed.xml |
| URL (home) | https://www.nih.gov/news-events/news-releases |
| Registered | 2026-07-26 |
| Registry notes | Probed 2026-07-26: index reachable (HTTP 200), no RSS/Atom feed found or autodiscovered — HTML index diffing required. Probed 2026-07-31 (from the operator machine, outside the server's daily budget): reachable, HTTP 200, robots allows, but no machine-readable feed is advertised — ingestion waits on an html-index adapter, not on the publisher. Phase 5, 2026-07-31: the html-index adapter now exists and was run against this source's captured index bytes. Against the 2026-07-31 capture it reads listing has 56 article link(s); 3 dated inside the 7-day lookback, 7 dated outside it, 46 skipped for no readable date, and the entries it lists carry the publisher's own dates. Activation awaits the operator's polling-cadence decision (the agency class holds 500 requests a day). Feed FOUND 2026-08-06 by mining the 2026-07-31 captured page for feed-shaped links (autodiscovery had missed it — NIH links its feed from the page body, not <link rel=alternate> in <head>): https://www.nih.gov/news-releases/feed.xml probes feed-ok, 10 items, 10/10 with guid and date, sample article extracts at 9,549 chars, newest item current. NOT activated: the feed states dates as 'Wed, 08/05/2026 - 08:00', a Drupal format report._claimed_day cannot read (verified — it returns None). An unreadable claimed date falls to LISTED, not backfill, so activating as-is would publish the feed's whole window as today's news — the 721-item failure of 2026-07-31 through a new door. Activation needs a date-parsing extension for the Drupal 'm/d/Y - H:i' form, then a re-probe. ACTIVATED 2026-08-06. Feed found by mining the 2026-07-31 captured page for feed-shaped links — autodiscovery had missed it because NIH links its feed from the page body, not <link rel=alternate> in <head>. Probed feed-ok twice: 10 items, 10/10 with guid and date, sample release extracts at 9,549 chars; the feed's description is a ~123-character teaser, so full mode is required. Activation was blocked until the same day by the date format: NIH's Drupal site emits 'Wed, 08/05/2026 - 08:00' in <pubDate>, which neither the RFC 822 nor the ISO reader could parse, and an unreadable claimed date falls to LISTED rather than backfill — activating unparsed would have published the feed's seven-week window as today's news. The third dating tier (GUIDE §3, 2026-08-06) reads it; verified against the live feed, all ten items now sort to backfill because none was published today. Expect zero listed items from this source on days NIH does not publish, which is most days. |

## How we ingest it

| Term | Description |
|---|---|
| Channel | RSS feed |
| Method | Polls the news-releases RSS feed via AgencyClient, then fetches each new release for full text (mode full). |
| Poll cadence | about every 60 minutes while the collector runs |
| Request budget | the agency class: at most 3,000 requests per day shared across every agency web source, counted from the fetch log (failed requests count too) |
| Politeness | robots.txt is honored as observed — including each host's crawl-delay, exactly — and every request identifies itself as fapd/0.1 (Free Agentic Publication Digester; +https://fapd.info/bot.html; contact: hustleyourcity@gmail.com); a refusal is recorded, never evaded |
| Capture and hash | captured raw content is hashed (SHA-256) into the day's committed provenance manifest, hash-chained day to day (PROVENANCE.md) |

## Ingestion health

**delivering** — 3 item(s) in the last 14 days; most recent 2026-12-07; 10 of 339 request(s) to www.nih.gov returned no content.

This label has held since 2026-12-04T13:49:49Z (UTC) and was last re-checked 2026-12-08T04:54:28Z (UTC).

Counts are of our own requests, retries included. A 4xx or 5xx is the server declining to return content — that may be load, maintenance, on-demand generation, or a limit the publisher sets, and we cannot tell which from outside. Nothing here is a measurement of the publisher.

## Ingestion statistics

These figures describe this project's ingestion of this source — items we recorded and requests we made — and nothing else. They are not a measurement of the publisher.

### Last 24 hours

Last 24 hours: 25 request(s) (25 answered, 0 returned no content) · 1 item(s) ingested

### Last 14 days

| Measure | Value |
|---|---|
| Items ingested | 3 in 14 days (0.21 per day) · most recent 2026-12-07 |
| Content length | 8,063 characters average, 7,854 median (shortest 7,381, longest 8,955) |
| Delivery mode | full — full article text, fetched from the item's own page |
| Our requests to www.nih.gov | 339 request(s) · 329 answered · 0 declined (4xx) · 10 server declined (5xx) · 0 no response — 2.9% returned no content |

last answered request 2026-12-08T05:00:14.633+00:00 UTC.

3 item(s) in the last 14 days; most recent 2026-12-07; 10 of 339 request(s) to www.nih.gov returned no content.

### All time

- **Our requests to www.nih.gov, all time (since 2026-08-06):** 3,234 request(s) · 3,224 answered · 10 returned no content

Request counts begin 2026-07-30, the day this service went into production; earlier development-machine traffic is excluded. Counts before 2026-08-03 include unmarked source-probe traffic; probes are labeled and excluded thereafter. Robots.txt checks, about one a day per host, are left out of these figures and of every health label: they fetch no publication, so a source's health rests on the requests that fetch its publications. They are still logged and counted against our request budget.

### Last 30 days, day by day

Each day runs midnight to midnight on Eastern time (Washington, D.C.), the publication day the digests use; the stored request stamps remain UTC.

| Day | Items ingested | Requests to www.nih.gov | Mean response time (ms) |
|---|---|---|---|
| 2026-11-09 | 0 | 25 | 267 |
| 2026-11-10 | 0 | 25 | 267 |
| 2026-11-11 | 0 | 26 | 202 |
| 2026-11-12 | 1 | 30 | 233 |
| 2026-11-13 | 0 | 27 | 256 |
| 2026-11-14 | 0 | 25 | 214 |
| 2026-11-15 | 0 | 25 | 220 |
| 2026-11-16 | 1 | 26 | 214 |
| 2026-11-17 | 0 | 25 | 254 |
| 2026-11-18 | 2 | 27 | 295 |
| 2026-11-19 | 0 | 25 | 278 |
| 2026-11-20 | 1 | 26 | 216 |
| 2026-11-21 | 0 | 26 | 219 |
| 2026-11-22 | 0 | 25 | 207 |
| 2026-11-23 | 0 | 25 | 223 |
| 2026-11-24 | 1 | 27 | 194 |
| 2026-11-25 | 0 | 27 | 221 |
| 2026-11-26 | 0 | 33 | 665 |
| 2026-11-27 | 0 | 25 | 229 |
| 2026-11-28 | 0 | 25 | 195 |
| 2026-11-29 | 0 | 25 | 177 |
| 2026-11-30 | 0 | 25 | 210 |
| 2026-12-01 | 0 | 26 | 216 |
| 2026-12-02 | 0 | 25 | 232 |
| 2026-12-03 | 0 | 25 | 251 |
| 2026-12-04 | 2 | 27 | 257 |
| 2026-12-05 | 0 | 25 | 309 |
| 2026-12-06 | 0 | 25 | 240 |
| 2026-12-07 | 1 | 25 | 243 |
| 2026-12-08 | 0 | 1 | 304 |

## Our ingestion assessment

**Model-written ingestion assessment**

We ingest NIH News Releases from the feed at nih.gov/news-releases/feed.xml in full mode, fetching each release page because the feed descriptions are teasers of about 123 characters. Activation on 2026-08-06 waited for a third dating tier that reads the feed's Drupal-format dates. The registry notes record that an earlier attempt without date parsing would have published the feed's window as current news, and refer to a 721-item failure dated 2026-07-31. Over the 14-day window we recorded 3 items, a rate of 0.21 per day, with the most recent dated 2026-12-04. The daily activity shows two items, both dated 2026-12-04. Article text averaged 8,603 characters, with a range of 7,854 to 9,000. Of 341 requests to www.nih.gov, 331 were answered and 10 went unanswered. The measurement records 10 server errors and reports 10 of 341 requests as returning no content. We cannot tell from our side whether this reflects load, maintenance, or a limit set by the publisher. Since the previous assessment, the item count rose from 2 to 3, the most recent date moved from 2026-11-24 to 2026-12-04, the average length rose from 8,199 to 8,603 characters, the request counts are unchanged, and health moved from quiet to delivering.

_Model-written assessment of our own ingestion, generated 2026-12-05 by haiku, prompt version 1, trigger: health-change. It restates our measured figures and is not official-record content._
