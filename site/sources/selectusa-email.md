<!-- Markdown twin of https://fapd.info/sources/selectusa-email.html · Free Agentic Publication Digester -->
> This is the Markdown form of https://fapd.info/sources/selectusa-email.html. Content is licensed CC BY 4.0
> (credit "FAPD — Free Agentic Publication Digester"); quoted official government
> text is public domain. For factual claims, cite the official source each item
> links to. Canonical source: `sources/registry.yaml (id: selectusa-email)` in https://github.com/davidkarnowski/free-agentic-publication-digester.

# SelectUSA (email)

active · ingestion health: delivering · Executive · Tier 2 · email bulletin · Department of Commerce (International Trade Administration)

Official site: https://www.trade.gov/selectusa · All sources: [sources.md](../sources.md)

## What this source is

SelectUSA, within the International Trade Administration, promotes business investment into the United States. Its bulletins carry investment news, program updates, and event announcements.

**Model-written orientation**

SelectUSA is part of the International Trade Administration and works to attract foreign direct investment to the United States. Its email bulletins deliver news on investment opportunities, programs, and events.

SelectUSA operates within the International Trade Administration, a bureau of the Department of Commerce. SelectUSA promotes foreign direct investment in the United States.

The International Trade Administration sits within the Department of Commerce and works on U.S. international trade and investment matters. SelectUSA specifically focuses on foreign direct investment into the United States, serving as a coordinating entity that brings together federal, state, and local government resources with information and services for foreign investors.

SelectUSA distributes email bulletins to businesses, investors, and organizations interested in U.S. investment opportunities. These bulletins carry announcements about investment opportunities and sectors, updates on SelectUSA programs and initiatives, event announcements and networking opportunities, and information on U.S. business resources.

The communications share information about investment possibilities across different U.S. states and sectors, program updates affecting investment processes and the resources available to investors, and invitations to events, conferences, and webinars where foreign investors can connect with U.S. business and government officials.

SelectUSA's public communications reach investors, business organizations, state economic development agencies, and others interested in U.S. investment opportunities. The bulletins provide information about sectors and locations and connections between foreign investors and U.S. business opportunities.

In this digest, readers will see SelectUSA's official announcements drawn from its email bulletins—primarily investment news, program updates, and event notices that the organization publishes to its subscription audience.

_Model-written orientation, generated 2026-10-02 by haiku, prompt version 1. It may draw on general knowledge of public institutions and is not official-record content._

## Identity and registry record

| Field | Value |
|---|---|
| Registry id | `selectusa-email` |
| Agency / parent organization | Department of Commerce (International Trade Administration) |
| Branch | executive |
| Type | email bulletin |
| Status | active |
| Tier | 2 |
| URL (home) | https://www.trade.gov/selectusa |
| Registered | 2026-10-01 |
| Registry notes | Activated 2026-10-01 on observed delivery (operator approval). SelectUSA mail arrived from two sender addresses over the changeover window ([address withheld] and [address withheld]), both carrying 'SelectUSA News & Updates'-style investment news; both are listed on this one ITA entry. Subscribed through ITA's own flow; exact topic selection is in the operator's subscription records, not transcribed here. DKIM recorded per message at ingest. |

## How we ingest it

| Term | Description |
|---|---|
| Channel | email bulletin |
| Method | Subscription bulletins to the project mailbox, ingested by the email adapter (src/fapd/email_sources.py; raw RFC-5322 capture, DKIM verify-and-archive). |
| Adapter | govdelivery |
| Poll cadence | the project mailbox is read about every 15 minutes |
| Requests | none — bulletins are delivered to the project mailbox by the agency's own subscription service |
| Authenticity | every message's DKIM signature is checked on arrival and the result is disclosed on each item; in the inbox a failing signature is labeled, never silently dropped; in the junk folder, which is read too, only a message whose signature verifies and matches the sender's domain is accepted, and the rest are refused and counted |
| Capture and hash | captured raw content is hashed (SHA-256) into the day's committed provenance manifest, hash-chained day to day (PROVENANCE.md) |

## Ingestion health

**delivering** — 1 item(s) in the last 14 days; most recent 2026-12-17, delivered by email.

This label has held since 2026-12-17T14:54:59Z (UTC) and was last re-checked 2026-12-18T04:47:11Z (UTC).

Counts are of our own requests, retries included. A 4xx or 5xx is the server declining to return content — that may be load, maintenance, on-demand generation, or a limit the publisher sets, and we cannot tell which from outside. Nothing here is a measurement of the publisher.

## Ingestion statistics

These figures describe this project's ingestion of this source — items we recorded and requests we made — and nothing else. They are not a measurement of the publisher.

### Last 24 hours

Last 24 hours: 1 item(s) ingested

### Last 14 days

| Measure | Value |
|---|---|
| Items ingested | 1 in 14 days (0.07 per day) · most recent 2026-12-17 |
| Content length | 17,523 characters average, 17,523 median (shortest 17,523, longest 17,523) |
| Delivery mode | email-full — the bulletin carried the full item text |
| Mailbox | 1 bulletin(s), 0 subscription notice(s) in the last 14 days; most recent message 2026-12-17 |

Bulletins from this source are delivered to the project mailbox, so there are no requests to report. Its health is read from delivery recency alone.

1 item(s) in the last 14 days; most recent 2026-12-17, delivered by email.

### All time

Bulletins from this source are delivered to the project mailbox, so there are no requests to report. Its health is read from delivery recency alone.

### Last 30 days, day by day

Each day runs midnight to midnight on Eastern time (Washington, D.C.), the publication day the digests use; the stored request stamps remain UTC.

| Day | Items ingested |
|---|---|
| 2026-11-19 | 0 |
| 2026-11-20 | 0 |
| 2026-11-21 | 0 |
| 2026-11-22 | 0 |
| 2026-11-23 | 0 |
| 2026-11-24 | 0 |
| 2026-11-25 | 0 |
| 2026-11-26 | 0 |
| 2026-11-27 | 0 |
| 2026-11-28 | 0 |
| 2026-11-29 | 0 |
| 2026-11-30 | 0 |
| 2026-12-01 | 0 |
| 2026-12-02 | 1 |
| 2026-12-03 | 0 |
| 2026-12-04 | 0 |
| 2026-12-05 | 0 |
| 2026-12-06 | 0 |
| 2026-12-07 | 0 |
| 2026-12-08 | 0 |
| 2026-12-09 | 0 |
| 2026-12-10 | 0 |
| 2026-12-11 | 0 |
| 2026-12-12 | 0 |
| 2026-12-13 | 0 |
| 2026-12-14 | 0 |
| 2026-12-15 | 0 |
| 2026-12-16 | 0 |
| 2026-12-17 | 1 |
| 2026-12-18 | 0 |

## Our ingestion assessment

**Model-written ingestion assessment**

We ingest SelectUSA bulletins through the email adapter from two sender addresses, selectusa@public.govdelivery.com and selectusa@email.trade.gov, both listed on this entry, with DKIM recorded per message at ingest. The source was activated on 2026-10-01 on observed delivery, and the measured delivery mode is email-full, so each bulletin carries the full item text. The measured record does not break the item down by sender. In the 14-day window we measured one bulletin, dated 2026-12-17 and measuring 17,523 characters, at a rate of 0.07 per day. The mailbox shows one message, last received 2026-12-17T14:49:31Z, with no errors, no administrative messages, and no refused messages. The collector reports no consecutive errors, and health reads delivering, one day after the last item. The registry notes record the activation and do not record an incident. The previous assessment, dated 2026-12-11, recorded one bulletin dated 2026-12-02 measuring 17,810 characters, with health reading quiet. Since then the item date has moved to 2026-12-17, the length has fallen by 287 characters, and health has moved from quiet to delivering.

_Model-written assessment of our own ingestion, generated 2026-12-18 by haiku, prompt version 1, trigger: health-change. It restates our measured figures and is not official-record content._
