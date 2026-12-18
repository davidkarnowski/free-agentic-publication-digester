<!-- Markdown twin of https://fapd.info/sources/atf-email.html · Free Agentic Publication Digester -->
> This is the Markdown form of https://fapd.info/sources/atf-email.html. Content is licensed CC BY 4.0
> (credit "FAPD — Free Agentic Publication Digester"); quoted official government
> text is public domain. For factual claims, cite the official source each item
> links to. Canonical source: `sources/registry.yaml (id: atf-email)` in https://github.com/davidkarnowski/free-agentic-publication-digester.

# ATF News (email)

planned · ingestion health: delivering · Executive · Tier 2 · email bulletin · Department of Justice (ATF)

Official site: https://www.atf.gov/news · All sources: [sources.md](../sources.md)

## What this source is

The Bureau of Alcohol, Tobacco, Firearms and Explosives regulates the firearms and explosives industries and investigates related crime. Its bulletins carry enforcement announcements, industry rulings and open letters to licensees, and regulatory guidance.

**Model-written orientation**

The Bureau of Alcohol, Tobacco, Firearms and Explosives regulates firearms and explosives and investigates related federal crimes. Its subscription bulletins carry enforcement announcements, industry rulings, and regulatory guidance.

The Bureau of Alcohol, Tobacco, Firearms and Explosives (ATF) is a federal law-enforcement agency within the Department of Justice. The ATF has two main functions: regulating the firearms and explosives industries, and investigating federal crimes involving firearms, explosives, arson, and alcohol-tax violations.

In its regulatory capacity, the ATF issues licenses to firearms dealers, manufacturers, importers, and explosive handlers. It sets standards for the manufacture, sale, and possession of firearms and explosives and enforces those standards through inspections and enforcement actions. The agency maintains a tracing system for firearms recovered in crimes, which provides data on trafficking patterns and source channels. The agency also issues guidance to licensees through open letters, rulings on specific factual scenarios, and formal regulatory notices addressing compliance questions.

In its law-enforcement capacity, the ATF investigates crimes such as firearms trafficking, illegal weapons manufacture, explosives offenses, and arson. The agency also participates in joint task forces with state and local law enforcement and provides technical investigative assistance, forensic support, and explosives expertise.

The ATF distributes a subscription bulletin service to which this project subscribes. The bulletins report on enforcement operations (arrests, prosecutions, significant seizures and forfeitures), industry rulings and guidance documents, and regulatory actions affecting licensees. A bulletin may include an open letter to all firearms dealers on a compliance matter, an announcement of a major investigation, or a notice of a change in regulatory requirements.

Readers will see a mix of guidance documents and enforcement announcements, reflecting the ATF's dual role as regulator and law-enforcement agency.

_Model-written orientation, generated 2026-08-05 by haiku, prompt version 1. It may draw on general knowledge of public institutions and is not official-record content._

## Identity and registry record

| Field | Value |
|---|---|
| Registry id | `atf-email` |
| Agency / parent organization | Department of Justice (ATF) |
| Branch | executive |
| Type | email bulletin |
| Status | planned |
| Tier | 2 |
| URL (home) | https://www.atf.gov/news |
| URL (signup) | https://public.govdelivery.com/accounts/USATF/subscriber/new |
| Registered | 2026-07-29 |
| Registry notes | Subscribed and confirmed 2026-07-29 (sender [address withheld]). Sibling of atf-news, which returns HTTP 403 to our identified client — the first working input for this agency. Corrects the 2026-07-29 access research, which concluded no ATF-specific bulletin account existed; the account exists under a different code than the one guessed. No bulletin observed as of the 2026-07-29 evening poll (~45-minute window); subscription confirmed, window open — activate on first parsed bulletin. |

## How we ingest it

| Term | Description |
|---|---|
| Channel | email bulletin |
| Method | Subscription bulletins to the project mailbox, ingested by the email adapter (src/fapd/email_sources.py; raw RFC-5322 capture, DKIM verify-and-archive). |
| Adapter | govdelivery |
| Requests | none — bulletins are delivered to the project mailbox by the agency's own subscription service |
| Authenticity | every message's DKIM signature is checked on arrival and the result is disclosed on each item; in the inbox a failing signature is labeled, never silently dropped; in the junk folder, which is read too, only a message whose signature verifies and matches the sender's domain is accepted, and the rest are refused and counted |
| Capture and hash | captured raw content is hashed (SHA-256) into the day's committed provenance manifest, hash-chained day to day (PROVENANCE.md) |

## Ingestion health

**delivering** — 1 item(s) in the last 14 days; most recent 2026-12-17, delivered by email.

This label has held since 2026-12-17T17:04:44Z (UTC) and was last re-checked 2026-12-18T04:47:11Z (UTC).

Counts are of our own requests, retries included. A 4xx or 5xx is the server declining to return content — that may be load, maintenance, on-demand generation, or a limit the publisher sets, and we cannot tell which from outside. Nothing here is a measurement of the publisher.

## Ingestion statistics

These figures describe this project's ingestion of this source — items we recorded and requests we made — and nothing else. They are not a measurement of the publisher.

### Last 24 hours

Last 24 hours: 1 item(s) ingested

### Last 14 days

| Measure | Value |
|---|---|
| Items ingested | 1 in 14 days (0.07 per day) · most recent 2026-12-17 |
| Content length | 826 characters average, 826 median (shortest 826, longest 826) |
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
| 2026-11-23 | 1 |
| 2026-11-24 | 0 |
| 2026-11-25 | 0 |
| 2026-11-26 | 0 |
| 2026-11-27 | 0 |
| 2026-11-28 | 0 |
| 2026-11-29 | 0 |
| 2026-11-30 | 0 |
| 2026-12-01 | 0 |
| 2026-12-02 | 0 |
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

We ingest ATF News through GovDelivery bulletins sent from atf@service.govdelivery.com to the project mailbox. The email adapter captures each raw message and verifies DKIM, and the measured delivery mode is email-full. The subscription was confirmed on 2026-07-29, and the registry notes call for activation on the first parsed bulletin. The registry status still reads planned, although a bulletin has been parsed. The 14-day window holds one bulletin, dated 2026-12-17 and measuring 826 characters, at a rate of 0.07 per day. The mailbox shows one message and one bulletin, with no errors and no refused messages, last received 2026-12-17T16:49:08Z. Health reads delivering. The registry notes record that the sibling web entry atf-news has returned HTTP 403 to our identified client. The previous assessment, dated 2026-12-02, recorded one bulletin dated 2026-11-23 measuring 622 characters, with health reading quiet. Since then the bulletin date has moved to 2026-12-17, the length has risen by 204 characters, and health has moved from quiet to delivering.

_Model-written assessment of our own ingestion, generated 2026-12-18 by haiku, prompt version 1, trigger: health-change. It restates our measured figures and is not official-record content._
