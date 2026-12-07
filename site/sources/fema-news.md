<!-- Markdown twin of https://fapd.info/sources/fema-news.html · Free Agentic Publication Digester -->
> This is the Markdown form of https://fapd.info/sources/fema-news.html. Content is licensed CC BY 4.0
> (credit "FAPD — Free Agentic Publication Digester"); quoted official government
> text is public domain. For factual claims, cite the official source each item
> links to. Canonical source: `sources/registry.yaml (id: fema-news)` in https://github.com/davidkarnowski/free-agentic-publication-digester.

# FEMA Press Releases

active · ingestion health: delivering · Executive · Tier 2 · HTML index · Department of Homeland Security

Official site: https://www.fema.gov/about/news-multimedia/press-releases · All sources: [sources.md](../sources.md)

## What this source is

The Federal Emergency Management Agency, within DHS, coordinates federal disaster response and recovery. Its national press-release index carries disaster declarations, response updates, and assistance-program announcements; volume rises sharply during active disasters.

**Model-written orientation**

The Federal Emergency Management Agency coordinates federal disaster response and recovery and publishes announcements of disaster declarations, recovery operations, and assistance programs.

The Federal Emergency Management Agency (FEMA) is an agency within the Department of Homeland Security responsible for coordinating the federal government's response to and recovery from disasters—including natural disasters such as hurricanes, earthquakes, wildfires, and flooding; human-caused disasters such as industrial accidents and hazardous materials releases; and terrorism-related events. FEMA works with state and local emergency management agencies, the American Red Cross, and other organizations to provide emergency response coordination and financial assistance.

FEMA operates the Disaster Assistance Program, which provides grants and loans to individuals, businesses, and state and local governments affected by declared disasters. The agency also maintains the National Response Framework, which coordinates response resources across federal agencies, and operates the National Incident Management System, the standardized incident management framework used by emergency responders nationwide. FEMA also manages risk reduction programs including flood insurance through the National Flood Insurance Program and hazard mitigation initiatives.

FEMA's press releases cover disaster declarations (which trigger federal assistance eligibility), major disasters as they occur, updates on ongoing disaster response operations, recovery milestones, assistance program announcements, grant and funding opportunities, preparedness initiatives, and administrative notices. During active disasters, release volume increases substantially as the agency issues daily updates on response activities and recovery progress.

In this digest, readers will encounter disaster declarations, response updates and operational announcements, recovery milestones, assistance program notices, preparedness announcements, and administrative updates. Volume and frequency of releases vary significantly based on active disasters; periods without major active disasters produce fewer releases, while major disaster events generate multiple daily updates. For comprehensive information on ongoing disaster response, readers should consult FEMA's dedicated disaster pages and other emergency management resources.

_Model-written orientation, generated 2026-08-05 by haiku, prompt version 1. It may draw on general knowledge of public institutions and is not official-record content._

## Identity and registry record

| Field | Value |
|---|---|
| Registry id | `fema-news` |
| Agency / parent organization | Department of Homeland Security |
| Branch | executive |
| Type | HTML index |
| Status | active |
| Tier | 2 |
| URL (home) | https://www.fema.gov/about/news-multimedia/press-releases |
| URL (index) | https://www.fema.gov/about/news-multimedia/press-releases |
| Registered | 2026-07-26 |
| Registry notes | FEMA also posts per-disaster releases; the national index is a subset. Probed 2026-07-26: index reachable (HTTP 200), no RSS/Atom feed found or autodiscovered. Re-probed 2026-07-31: HTTP 200, robots allows (crawl-delay 15s, honored), still no feed. ACTIVATED 2026-07-31 with the html-index adapter. Gate 3: the index paginates at 10 entries per page and we read page 1 only; each entry carries a <time datetime> with a full timestamp and a 150-300-char body paragraph, both read from FEMA's own markup — so every listed item is agency-dated, none observation-dated, and the stored text is the agency's own summary (mode feed-only, one request per poll, no article fetches). Under-coverage, and it is real here: FEMA's volume rises sharply during an active disaster, and at 10 entries per page an hourly poll would miss releases published faster than that; the per-disaster release pages are a separate channel this entry does not cover. |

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

**delivering** — 18 item(s) in the last 14 days; most recent 2026-12-07; 0 of 329 request(s) to www.fema.gov returned no content.

This label has held since 2026-08-03T18:46:01Z (UTC) and was last re-checked 2026-12-07T04:58:29Z (UTC).

Counts are of our own requests, retries included. A 4xx or 5xx is the server declining to return content — that may be load, maintenance, on-demand generation, or a limit the publisher sets, and we cannot tell which from outside. Nothing here is a measurement of the publisher.

## Ingestion statistics

These figures describe this project's ingestion of this source — items we recorded and requests we made — and nothing else. They are not a measurement of the publisher.

### Last 24 hours

Last 24 hours: 24 request(s) (24 answered, 0 returned no content) · 1 item(s) ingested

### Last 14 days

| Measure | Value |
|---|---|
| Items ingested | 18 in 14 days (1.29 per day) · most recent 2026-12-07 |
| Content length | 453 characters average, 440 median (shortest 226, longest 787) |
| Delivery mode | feed-only — the feed's own summary — the source publishes no more than this through this channel |
| Our requests to www.fema.gov | 329 request(s) · 329 answered · 0 declined (4xx) · 0 server declined (5xx) · 0 no response — 0.0% returned no content |

last answered request 2026-12-07T05:00:25.125+00:00 UTC.

18 item(s) in the last 14 days; most recent 2026-12-07; 0 of 329 request(s) to www.fema.gov returned no content.

### All time

- **Our requests to www.fema.gov, all time (since 2026-08-01):** 3,398 request(s) · 3,352 answered · 46 returned no content

Request counts begin 2026-07-30, the day this service went into production; earlier development-machine traffic is excluded. Counts before 2026-08-03 include unmarked source-probe traffic; probes are labeled and excluded thereafter. Robots.txt checks, about one a day per host, are left out of these figures and of every health label: they fetch no publication, so a source's health rests on the requests that fetch its publications. They are still logged and counted against our request budget.

### Last 30 days, day by day

Each day runs midnight to midnight on Eastern time (Washington, D.C.), the publication day the digests use; the stored request stamps remain UTC.

| Day | Items ingested | Requests to www.fema.gov | Mean response time (ms) |
|---|---|---|---|
| 2026-11-08 | 0 | 26 | 140 |
| 2026-11-09 | 0 | 26 | 276 |
| 2026-11-10 | 0 | 26 | 149 |
| 2026-11-11 | 1 | 25 | 117 |
| 2026-11-12 | 0 | 31 | 160 |
| 2026-11-13 | 0 | 26 | 170 |
| 2026-11-14 | 0 | 25 | 190 |
| 2026-11-15 | 0 | 25 | 233 |
| 2026-11-16 | 3 | 25 | 333 |
| 2026-11-17 | 9 | 25 | 143 |
| 2026-11-18 | 0 | 24 | 267 |
| 2026-11-19 | 0 | 24 | 208 |
| 2026-11-20 | 1 | 25 | 180 |
| 2026-11-21 | 0 | 26 | 185 |
| 2026-11-22 | 0 | 25 | 155 |
| 2026-11-23 | 7 | 25 | 151 |
| 2026-11-24 | 9 | 26 | 125 |
| 2026-11-25 | 1 | 27 | 147 |
| 2026-11-26 | 0 | 25 | 158 |
| 2026-11-27 | 0 | 24 | 190 |
| 2026-11-28 | 0 | 25 | 126 |
| 2026-11-29 | 0 | 25 | 118 |
| 2026-11-30 | 0 | 25 | 138 |
| 2026-12-01 | 1 | 25 | 159 |
| 2026-12-02 | 4 | 26 | 175 |
| 2026-12-03 | 1 | 25 | 183 |
| 2026-12-04 | 1 | 26 | 161 |
| 2026-12-05 | 0 | 25 | 244 |
| 2026-12-06 | 0 | 24 | 173 |
| 2026-12-07 | 1 | 1 | 333 |

## Our ingestion assessment

**Model-written ingestion assessment**

We read the FEMA Press Releases national index in feed-only mode through the html-index adapter, with one listing fetch per poll and no article fetches. Each entry carries FEMA's own full timestamp, so items are dated from the publisher's markup, and the stored text is the listing's body paragraph. The index paginates at 10 entries per page and we read page 1 only, so more than ten releases between two polls would not be seen. The per-disaster release pages are a separate channel that this entry does not cover. Over the 14-day window we recorded 24 items at 1.71 per day, up from 19 items at 1.36 per day in the prior assessment. Item text averaged 514 characters (median 499, range 226 to 984), compared with 488 characters in the prior assessment. The most recent item is dated 2026-12-04, compared with 2026-11-02. Of 330 requests to www.fema.gov, all returned content, an error rate of 0.0 percent. The prior assessment recorded 328 requests, of which 13 returned no content (4.0 percent), 12 of them on 2026-11-04. Within the displayed days, four items were recorded on 2026-12-02, one each on 2026-12-01, 2026-12-03 and 2026-12-04.

_Model-written assessment of our own ingestion, generated 2026-12-06 by haiku, prompt version 1, trigger: age-30d. It restates our measured figures and is not official-record content._
