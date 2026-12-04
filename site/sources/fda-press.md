<!-- Markdown twin of https://fapd.info/sources/fda-press.html · Free Agentic Publication Digester -->
> This is the Markdown form of https://fapd.info/sources/fda-press.html. Content is licensed CC BY 4.0
> (credit "FAPD — Free Agentic Publication Digester"); quoted official government
> text is public domain. For factual claims, cite the official source each item
> links to. Canonical source: `sources/registry.yaml (id: fda-press)` in https://github.com/davidkarnowski/free-agentic-publication-digester.

# FDA Press Announcements

active · ingestion health: delivering · Executive · Tier 2 · RSS feed · Department of Health and Human Services

Official site: https://www.fda.gov/news-events/fda-newsroom/press-announcements · All sources: [sources.md](../sources.md)

## What this source is

The Food and Drug Administration regulates drugs, medical devices, food safety, and tobacco. This RSS feed carries its press announcements — approvals, recalls, enforcement actions, and public-health advisories — as teaser descriptions (20 recent items, ~230 characters each; article pages extract cleanly at ~7,000 characters).

**Model-written orientation**

The Food and Drug Administration regulates the safety and efficacy of drugs, medical devices, food, dietary supplements, and tobacco products.

The Food and Drug Administration (FDA) is a federal agency within the Department of Health and Human Services responsible for regulating the safety, efficacy, and labeling of drugs, biological products, and medical devices; ensuring the safety of the nation's food supply and dietary supplements; regulating the manufacture, marketing, and sale of tobacco products; and overseeing other products under its jurisdiction. The FDA reviews and approves new drugs and medical devices before they can be marketed, based on evidence of safety and efficacy submitted by manufacturers. The agency monitors the safety of products already on the market through adverse event reporting systems, inspection programs, and post-market surveillance, and investigates reports of product defects or safety concerns. When products are found to pose risks to public health, the FDA may request or require recalls, issue warnings, or take enforcement actions. The agency also establishes and enforces standards for food production, manufacturing, labeling, and safety, inspects food facilities, and works with state and local authorities on food safety. The FDA's press office announces new drug approvals and medical device clearances, product recalls and safety warnings, enforcement actions taken against manufacturers or distributors, public health advisories, guidance documents, and policy announcements. Readers of FDA press releases in this digest will see announcements of FDA approval of new medications or medical devices, notices of product recalls due to safety defects or contamination risks, enforcement actions taken against companies for regulatory violations, public health warnings or advisories issued by the agency regarding risks associated with specific products or practices, recalls of food products due to contamination or safety concerns, and information about FDA policies and regulatory initiatives. The press feed carries descriptions of recent announcements, with full article texts providing additional detail and context. FDA materials document the agency's regulatory activities and public health actions and provide information about the government's oversight of drugs, medical devices, food, dietary supplements, and tobacco products.

_Model-written orientation, generated 2026-08-04 by haiku, prompt version 1. It may draw on general knowledge of public institutions and is not official-record content._

## Identity and registry record

| Field | Value |
|---|---|
| Registry id | `fda-press` |
| Agency / parent organization | Department of Health and Human Services |
| Branch | executive |
| Type | RSS feed |
| Status | active |
| Tier | 2 |
| URL (feed) | https://www.fda.gov/about-fda/contact-fda/stay-informed/rss-feeds/press-releases/rss.xml |
| URL (home) | https://www.fda.gov/news-events/fda-newsroom/press-announcements |
| Registered | 2026-07-26 |
| Registry notes | Probed 2026-07-26: RSS verified end-to-end — 20 items, avg description 233 chars, sample article extracted (7227 chars text). Email sibling registered 2026-07-29: fda-email (GUIDE §3 email class; the web status here is unchanged). |

## How we ingest it

| Term | Description |
|---|---|
| Channel | RSS feed |
| Method | RSS poll via AgencyClient (pending content evaluation) |
| Poll cadence | about every 60 minutes while the collector runs |
| Request budget | the agency class: at most 3,000 requests per day shared across every agency web source, counted from the fetch log (failed requests count too) |
| Politeness | robots.txt is honored as observed — including each host's crawl-delay, exactly — and every request identifies itself as fapd/0.1 (Free Agentic Publication Digester; +https://fapd.info/bot.html; contact: hustleyourcity@gmail.com); a refusal is recorded, never evaded |
| Capture and hash | captured raw content is hashed (SHA-256) into the day's committed provenance manifest, hash-chained day to day (PROVENANCE.md) |

## Ingestion health

**delivering** — 3 item(s) in the last 14 days; most recent 2026-12-03; 0 of 334 request(s) to www.fda.gov returned no content.

This label has held since 2026-12-03T20:37:04Z (UTC) and was last re-checked 2026-12-04T04:47:24Z (UTC).

Counts are of our own requests, retries included. A 4xx or 5xx is the server declining to return content — that may be load, maintenance, on-demand generation, or a limit the publisher sets, and we cannot tell which from outside. Nothing here is a measurement of the publisher.

## Ingestion statistics

These figures describe this project's ingestion of this source — items we recorded and requests we made — and nothing else. They are not a measurement of the publisher.

### Last 24 hours

Last 24 hours: 26 request(s) (26 answered, 0 returned no content) · 1 item(s) ingested

### Last 14 days

| Measure | Value |
|---|---|
| Items ingested | 3 in 14 days (0.21 per day) · most recent 2026-12-03 |
| Content length | 6,719 characters average, 6,585 median (shortest 6,229, longest 7,343) |
| Delivery mode | full — full article text, fetched from the item's own page |
| Our requests to www.fda.gov | 334 request(s) · 334 answered · 0 declined (4xx) · 0 server declined (5xx) · 0 no response — 0.0% returned no content |

last answered request 2026-12-04T05:00:17.840+00:00 UTC.

3 item(s) in the last 14 days; most recent 2026-12-03; 0 of 334 request(s) to www.fda.gov returned no content.

### All time

- **Our requests to www.fda.gov, all time (since 2026-07-30):** 3,394 request(s) · 3,392 answered · 2 returned no content

Request counts begin 2026-07-30, the day this service went into production; earlier development-machine traffic is excluded. Counts before 2026-08-03 include unmarked source-probe traffic; probes are labeled and excluded thereafter. Robots.txt checks, about one a day per host, are left out of these figures and of every health label: they fetch no publication, so a source's health rests on the requests that fetch its publications. They are still logged and counted against our request budget.

### Last 30 days, day by day

Each day runs midnight to midnight on Eastern time (Washington, D.C.), the publication day the digests use; the stored request stamps remain UTC.

| Day | Items ingested | Requests to www.fda.gov | Mean response time (ms) |
|---|---|---|---|
| 2026-11-05 | 1 | 27 | 195 |
| 2026-11-06 | 0 | 25 | 163 |
| 2026-11-07 | 0 | 25 | 138 |
| 2026-11-08 | 0 | 26 | 153 |
| 2026-11-09 | 1 | 27 | 308 |
| 2026-11-10 | 0 | 25 | 144 |
| 2026-11-11 | 0 | 26 | 145 |
| 2026-11-12 | 0 | 29 | 255 |
| 2026-11-13 | 0 | 26 | 239 |
| 2026-11-14 | 0 | 26 | 189 |
| 2026-11-15 | 0 | 25 | 193 |
| 2026-11-16 | 0 | 25 | 209 |
| 2026-11-17 | 2 | 27 | 164 |
| 2026-11-18 | 1 | 25 | 271 |
| 2026-11-19 | 0 | 25 | 236 |
| 2026-11-20 | 0 | 25 | 289 |
| 2026-11-21 | 0 | 26 | 266 |
| 2026-11-22 | 0 | 24 | 200 |
| 2026-11-23 | 2 | 27 | 181 |
| 2026-11-24 | 0 | 26 | 129 |
| 2026-11-25 | 0 | 27 | 216 |
| 2026-11-26 | 0 | 25 | 192 |
| 2026-11-27 | 0 | 25 | 215 |
| 2026-11-28 | 0 | 26 | 142 |
| 2026-11-29 | 0 | 25 | 167 |
| 2026-11-30 | 0 | 25 | 163 |
| 2026-12-01 | 0 | 26 | 147 |
| 2026-12-02 | 0 | 25 | 176 |
| 2026-12-03 | 1 | 26 | 177 |
| 2026-12-04 | 0 | 1 | 196 |

## Our ingestion assessment

**Model-written ingestion assessment**

We ingest FDA Press Announcements by polling the press-release RSS feed and fetching each item's own page for full article text, which is the recorded delivery mode; the feed descriptions are teasers of about 233 characters on average. The 14-day window holds three items measuring 6,229 to 7,343 characters, averaging 6,719, at a rate of 0.21 per day. The most recent item is dated 2026-12-03, and health reads delivering. Across the seven days shown in the daily activity, the only recorded item falls on 2026-12-03. Of 334 requests to www.fda.gov, all were answered and none returned no content; the host is shared with one other source. The registry notes record end-to-end verification on 2026-07-26 and no incidents, and list the email sibling fda-email, registered 2026-07-29, as a separate entry. Since the 2026-12-02 assessment, the window count has risen from two items to three, the most recent date has moved from 2026-11-23 to 2026-12-03, health has moved from quiet to delivering, and the request count has risen from 333 to 334.

_Model-written assessment of our own ingestion, generated 2026-12-04 by haiku, prompt version 1, trigger: health-change. It restates our measured figures and is not official-record content._
