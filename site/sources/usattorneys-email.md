<!-- Markdown twin of https://fapd.info/sources/usattorneys-email.html · Free Agentic Publication Digester -->
> This is the Markdown form of https://fapd.info/sources/usattorneys-email.html. Content is licensed CC BY 4.0
> (credit "FAPD — Free Agentic Publication Digester"); quoted official government
> text is public domain. For factual claims, cite the official source each item
> links to. Canonical source: `sources/registry.yaml (id: usattorneys-email)` in https://github.com/davidkarnowski/free-agentic-publication-digester.

# U.S. Attorneys News (email)

active · ingestion health: delivering · Executive · Tier 2 · email bulletin · Department of Justice (Executive Office for U.S. Attorneys)

Official site: https://www.justice.gov/usao/pressreleases · All sources: [sources.md](../sources.md)

## What this source is

The 93 United States Attorneys prosecute federal criminal cases and represent the United States in civil litigation across every district. Their combined news bulletins carry district-level charging announcements, convictions, and sentencings. Volume is high relative to departmental releases; the content evaluation will measure it rather than estimate it. Bulletins are multi-item digests: one message carries many district releases.

**Model-written orientation**

The 93 U.S. Attorneys prosecute federal criminal cases and represent the federal government in civil litigation nationwide. Their subscription bulletins carry district-level announcements of charges filed, convictions, and sentencings.

The United States Attorneys are federal prosecutors stationed in 93 districts covering the entire country, one per district. Each U.S. Attorney reports to the Attorney General and prosecutes federal criminal cases in their jurisdiction, including offenses related to federal law: fraud, drug trafficking, terrorism, civil rights violations, and other federal crimes. The office also represents the United States in civil litigation in federal court.

The U.S. Attorneys collectively distribute a consolidated email bulletin to which this project subscribes. The bulletins report on prosecution activity across all 93 districts: charges filed against individuals and organizations, guilty pleas, jury verdicts, sentencings, and civil settlements. A single bulletin often contains announcements from multiple districts. Each item typically includes the name of the defendant or defendant organization, a description of the conduct alleged or proven, the applicable federal statute, the judicial proceeding (which court and which judge), and the sentence or settlement terms where applicable. The bulletin also includes the name and contact information for the prosecuting Assistant U.S. Attorney.

The Office of the Executive U.S. Attorneys coordinates the consolidated bulletin and is the source point for this subscription. While the same releases appear on the individual U.S. Attorneys' web newsrooms and on justice.gov/usao/pressreleases, those channels cannot currently be accessed by our client, making the bulletin the primary input channel for this content.

Readers will see announcements of federal prosecutions of all types, with geographic breadth: one bulletin may include a terrorism prosecution in one district, a drugs case in another, and a white-collar case in a third. The publication cadence and specificity are set by the rate of prosecutorial activity and the districts' own communications practices.

_Model-written orientation, generated 2026-08-05 by haiku, prompt version 1. It may draw on general knowledge of public institutions and is not official-record content._

## Identity and registry record

| Field | Value |
|---|---|
| Registry id | `usattorneys-email` |
| Agency / parent organization | Department of Justice (Executive Office for U.S. Attorneys) |
| Branch | executive |
| Type | email bulletin |
| Status | active |
| Tier | 2 |
| URL (home) | https://www.justice.gov/usao/pressreleases |
| URL (signup) | https://public.govdelivery.com/accounts/USDOJUSAO/subscriber/new |
| Registered | 2026-07-29 |
| Registry notes | Subscribed and confirmed 2026-07-29 (sender [address withheld]); a real news bulletin arrived the same day. Signup URL recovered from the bulletin List-Unsubscribe header and verified (account USDOJUSAO); an earlier address inferred from the sender had not resolved. [Note corrected 2026-07-30: this entry and ofr-email carried each other's signup-URL provenance sentences; see WORKLOG.] Gate-3 coverage evaluation (2026-07-30, from the 2026-07-29 bulletins): the subscription is EOUSA's consolidated all-districts distribution — 3 bulletins carried 25 district releases (20 with full text, 5 teaser-mode), DKIM-verified, one bulletin alone carrying sixteen. The open question is resolved: the digest lists district releases individually, as the adapter already parses them; per-district volume is whatever EOUSA distributes, and the coverage statement counts every item. Fraction of the visible newsroom stream: the same releases appear on justice.gov/usao/pressreleases, which sustained article fetching cannot use (recorded DOJ challenge behavior) — the bulletin channel is the fuller input, and under-coverage relative to it has not been observed in the window. |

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

**delivering** — 491 item(s) in the last 14 days; most recent 2026-12-10, delivered by email.

This label has held since 2026-08-03T18:46:01Z (UTC) and was last re-checked 2026-12-11T04:48:15Z (UTC).

Counts are of our own requests, retries included. A 4xx or 5xx is the server declining to return content — that may be load, maintenance, on-demand generation, or a limit the publisher sets, and we cannot tell which from outside. Nothing here is a measurement of the publisher.

## Ingestion statistics

These figures describe this project's ingestion of this source — items we recorded and requests we made — and nothing else. They are not a measurement of the publisher.

### Last 24 hours

Last 24 hours: 47 item(s) ingested

### Last 14 days

| Measure | Value |
|---|---|
| Items ingested | 491 in 14 days (35.07 per day) · most recent 2026-12-10 |
| Content length | 325 characters average, 306 median (shortest 38, longest 1,177) |
| Delivery mode | email-full — the bulletin carried the full item text |
| Mailbox | 118 bulletin(s), 0 subscription notice(s) in the last 14 days; most recent message 2026-12-11 |

Bulletins from this source are delivered to the project mailbox, so there are no requests to report. Its health is read from delivery recency alone.

491 item(s) in the last 14 days; most recent 2026-12-10, delivered by email.

### All time

Bulletins from this source are delivered to the project mailbox, so there are no requests to report. Its health is read from delivery recency alone.

### Last 30 days, day by day

Each day runs midnight to midnight on Eastern time (Washington, D.C.), the publication day the digests use; the stored request stamps remain UTC.

| Day | Items ingested |
|---|---|
| 2026-11-12 | 44 |
| 2026-11-13 | 28 |
| 2026-11-14 | 1 |
| 2026-11-15 | 0 |
| 2026-11-16 | 29 |
| 2026-11-17 | 47 |
| 2026-11-18 | 51 |
| 2026-11-19 | 56 |
| 2026-11-20 | 23 |
| 2026-11-21 | 1 |
| 2026-11-22 | 0 |
| 2026-11-23 | 23 |
| 2026-11-24 | 33 |
| 2026-11-25 | 70 |
| 2026-11-26 | 0 |
| 2026-11-27 | 11 |
| 2026-11-28 | 0 |
| 2026-11-29 | 1 |
| 2026-11-30 | 36 |
| 2026-12-01 | 56 |
| 2026-12-02 | 45 |
| 2026-12-03 | 94 |
| 2026-12-04 | 82 |
| 2026-12-05 | 1 |
| 2026-12-06 | 2 |
| 2026-12-07 | 40 |
| 2026-12-08 | 31 |
| 2026-12-09 | 56 |
| 2026-12-10 | 47 |
| 2026-12-11 | 0 |

## Our ingestion assessment

**Model-written ingestion assessment**

Our ingestion of U.S. Attorneys News runs through multi-item digest bulletins delivered to the project mailbox, with DKIM verification. Each digest lists its district releases individually. The registry notes record that most releases arrived with full text, while some arrived in teaser mode at the 2026-07-30 evaluation. Over the 14-day window the mailbox recorded 96 bulletins and 96 messages, with no errors and no refused messages. We recorded 452 items, or 32.29 per day, with the most recent on 2026-12-05. The displayed days from 2026-11-30 to 2026-12-06 show 36, 56, 45, 94, 82, 1 and 0 items, so one item arrived on a Saturday and none on the Sunday. Item text has a median of 312 characters, a minimum of 38 and a maximum of 1,166, averaging 328 characters. The registry notes record that the same releases appear on justice.gov/usao/pressreleases, which we do not use for sustained article fetching. Compared with the previous assessment, which recorded 465 items at 33.21 per day, 112 bulletins and one refused message, the item count, daily rate and bulletin count are lower, and the most recent item is later. The median is lower (312 against 323) and the maximum is higher (1,166 against 1,062).

_Model-written assessment of our own ingestion, generated 2026-12-06 by haiku, prompt version 1, trigger: age-30d. It restates our measured figures and is not official-record content._
