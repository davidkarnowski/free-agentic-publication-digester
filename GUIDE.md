# Free Agentic Publication Digester (FAPD) — Project Guide

> The governing document for this project. All design, code, and editorial
> decisions should be checkable against this guide. When we change direction,
> we change this document first and record why in `WORKLOG.md`.

---

## 1. Mission

*Naming: built under the working title "Information Intelligence";
renamed **Free Agentic Publication Digester (FAPD)** on 2026-07-28 —
older worklog entries use the working name.*

Build an automated pipeline that monitors official United States government
publications — congressional transcripts, bills, the Federal Register, and
related primary sources — and produces a **daily digest** that a single person
can ingest with reasonable effort, while preserving a path back to the full,
unadulterated source record for every claim made.

**Why this is legitimate infrastructure:** this project exists to give
citizens ease of access to their government's actions, and it is built
*exclusively* on official government publications — the record a
government produces precisely in order to make it public. We do not
uncover anything; we make what is already published easier to find, read,
verify, and (for AI agents) ingest. The same design generalizes: the
pipeline's source registry, adapters, and editorial gates are intended to
be pointable at *any* government's official publication interfaces by
anyone who forks this codebase for their own jurisdiction.

**Opening the closed sources is standing work (added 2026-07-29).** A
substantial share of federal publication channels is currently closed to
honestly-identified automated clients — WAFs, robots disallows, bot
challenges (the 2026-07-26 probe measured 22 of 72 non-govinfo sources
closed). We treat that not as a final state but as the project's ongoing
engagement agenda: keep reading each publisher's own access
documentation for doors we missed; re-probe on documented channels as
sites change; and engage agency web and API teams directly through their
published contact routes to advocate for safe, sane automated access to
what they already publish for the public. The registry's `unavailable`
records are simultaneously accountability data and the outreach
worklist. Coverage is expected to grow continuously after launch — by
agencies opening doors, never by us picking locks.

Two goals in tension, both mandatory:

1. **Digestible** — summarized and aggregated so the day's most significant
   official activity fits in one sitting.
2. **Faithful** — nothing summarized without a citation to the primary source;
   nothing significant silently dropped; no editorial spin introduced.

### Dual audience: humans and AI agents (amended 2026-07-28)

This project is a publishing house for **two readerships**: people, and AI
agents researching federal government actions. An agent that needs "what
did the government do on date D" should be able to ingest our digest —
summarized, cited, coverage-accounted — instead of crawling a dozen
official sites itself. That substitution is a feature we actively
advertise, and it is respectful infrastructure twice over: agents get
clean structured access, and government servers get one polite,
disciplined crawler (ours) instead of many.

Standing commitments for agentic access:

- **Explicit invitation.** Public-facing documentation states plainly that
  this data is built for agent ingestion; the site's robots.txt allows
  automated access, and an `llms.txt` guide plus a dedicated access page
  tell agents what exists, where, and how to use it.
- **Clean, stable, machine-first surfaces:** canonical Markdown in the
  repository; static no-JS/no-auth HTML with stable URL patterns
  (`/<YYYY-MM-DD>.html`); a machine-readable digest index
  (`digests.json`); an Atom feed for change discovery; the source guide
  and provenance manifests published alongside.
- **Discovery through the conventions agents actually poll (amended
  2026-09-13).** Besides `llms.txt` and the access page, the site
  publishes machine discovery documents at their registered or
  specified locations: Content Signals in robots.txt (search, AI input,
  and AI training are all welcome; CC BY 4.0 attribution still
  applies), RFC 8288 `Link` headers, an RFC 9727 API catalog with an
  OpenAPI description of the static files, an AI Catalog, an Agent
  Skills index, an `auth.md` stating that no authentication exists, and
  a Markdown twin of every page with a Markdown form, served by
  `Accept: text/markdown` content negotiation. **We publish no metadata
  for a capability we do not operate:** a probe for an unoffered
  protocol (OAuth, A2A, payments) receives an honest refusal naming
  where to go instead, never a document that implies the capability
  exists.
- **A read-only MCP service, with no inference (amended 2026-09-13).**
  `https://fapd.info/mcp` answers Model Context Protocol requests using
  only the files this site already publishes. It calls no model, makes
  no outbound connection, writes nothing, keeps no session, and knows
  nothing the static site does not already say. It exists so agents
  that speak MCP reach the same record, with the same disclosures, as
  agents that read files. Its design and security posture are
  documented in `docs/mcp-server.md`; its limits are §2a's.
- **Honesty travels with the data.** Every surface an agent ingests
  carries the same disclosures humans get: citations to the official
  record, inclusion rules, coverage statements, which text is verbatim
  official vs. model-generated, and the §7 provenance trail for
  verification.
- **Guided onward citation.** We ask agents to cite the underlying
  official sources (the govinfo IDs we carry) for claims, and us for the
  aggregation — the digest is a route to the record, never a replacement
  for it.
- **Reciprocity.** We ask of visiting agents exactly the courtesy our own
  crawler practices (§4): honest identification and conditional requests.
  The site is static and cheap to serve precisely so heavy agent traffic
  is harmless.

## 2. Editorial Principles (non-negotiable)

These exist because summarization is where bias creeps in. Every analysis or
reporting component must comply.

- **Primary sources only.** We ingest official government publications, not
  news coverage, not commentary. The source record *is* the product's ground
  truth.
- **Opinion-agnostic output.** Summaries describe what was published, said, or
  enacted — never whether it was good or bad. Banned in generated prose:
  loaded adjectives ("controversial", "landmark", "extreme"), motive
  attribution ("in an attempt to..."), and predictions of political outcomes.
  The canonical banned-term list is `config.BANNED_TERMS`: every prompt
  restates it from that constant and the render-time lexicon gate compiles
  its scan from it — two independent layers that cannot drift.
  - *Scope (amended 2026-08-02, operator).* The ban binds the digest's OWN
    voice only. Official source text — titles, official summaries, captions,
    quoted action sentences — renders verbatim and is never gated, altered,
    or suppressed on lexicon grounds. The rule exists to keep what we write
    unbiased, never to censor what the government published.
  - *Official-name exemption (amended 2026-08-02; broadened 2026-08-30,
    operator).* Generated prose may contain a banned term where it occurs
    inside an exact, word-bounded quotation of text the government
    published for that digest day — not only a title, but the extracted
    body of the document itself, an official (non-LLM) summary, or a
    quoted action sentence. **The test is provenance of the quoted
    phrase, not completeness of the quoted sentence:** the model does not
    have to recite an entire title verbatim to earn the exemption for the
    name inside it. Two bills renaming the National Historic Trails
    Interpretive Center and the Christiansted National Historic Site were
    withdrawn on 2026-08-28/29 because their titles carried "historic" as
    a proper-noun component — exempted where the title rendered whole —
    while the model's own summary sentence, which named the same place in
    different wording, matched nothing, because the prior rule required a
    byte-identical copy of the *complete* title, summary, or action
    sentence to exempt anything inside it. Naming the record is stating a
    fact whether or not the model also recites everything around the
    name.
    The exemption stays bounded three ways. First, positional and
    same-day only: the quoted phrase must appear verbatim in the render,
    and only against that digest day's own published corpus — never
    another day's, never all-time. Second, phrase-scoped, not
    word-scoped: the exempting span is the phrase the term sits in at its
    source occurrence (capped at a sentence boundary, a minimum of one
    adjacent word where the source provides one) — not the bare banned
    word alone, so an unrelated item cannot borrow a license from a
    different item's title that happens to share the word. Third, our own
    voice is never a source of exemption for our own voice: a summary,
    plain-language line, section synopsis, or Day-in-Review paragraph —
    ours, on any item, from any day — is model output and is excluded
    from the corpus that grants exemptions; only text the digest did not
    write can license a banned word in text the digest did write. The
    same term outside such a span remains a violation.
- **Coverage symmetry.** Selection criteria for "what matters today" must be
  mechanical and party-blind: e.g., floor time consumed, number of cosponsors,
  regulatory economic-significance designation, stage of legislative process —
  never subject-matter preference.
- **Cite everything.** Every summarized item links to its govinfo package ID /
  permanent URL. A reader must always be able to check our summary against the
  original in one click.
- **Completeness accounting.** Each digest ends with a coverage statement:
  what was published that day, what we summarized, and what we deliberately
  did not (with counts). Silent omission is the failure mode we most guard
  against.
- **Digest sections are append-only in numbering (added 2026-07-31).** A new
  section is added at the end of the substantive sections, before the
  Glossary — never inserted, because section numbers are anchors and a
  reader who cited `#3-federal-register` in a published digest must not find
  a different subject there tomorrow. Reading order therefore reflects the
  order sections were added, not a hierarchy of importance; nothing in the
  digest ranks its own contents. **Recorded Votes** is the first section
  added under this rule; **Bill Actions** (§8, added the same day) is the
  second; **Presidential Actions** (§9, added 2026-08-06, ratified
  2026-08-07) is the third.
- **Separate the layers.** Raw data → extracted facts → summaries are stored
  as distinct artifacts. The summary layer can be regenerated or audited
  without re-fetching anything.
- **Method transparency.** Prompts, selection rules, and ranking heuristics
  live in this repo, versioned. If someone asks "why did this item make the
  digest?", the answer must be reproducible.
- **Agency statements are attributed speech, never established fact.**
  Press releases and newsroom content are primary sources for what an
  agency *said* — official advocacy, not neutral record. All digest prose
  derived from them must attribute ("the Department stated…", "according
  to the release…") and must never repackage an agency's claims as
  facts the digest itself asserts. Titles quoted verbatim are quoted, not
  endorsed.
- **Plain-language renderings are labeled interpretation.** A digest may
  carry a model-generated "In plain terms" line per item to make official
  register parseable. Constraints: it is derived ONLY from the item's
  stored summary (never from raw text or outside knowledge, so the reader
  can check it against the adjacent official text in place); it adds no
  facts and no significance judgments; it is always visually distinct and
  labeled as our rendering; it is linted un-masked by the banned-lexicon
  gate; an item whose plain rendering fails simply renders without one —
  plain language is a presentation aid, never a substitute for the cited
  summary.
- **Machine-transcribed and machine-described media are derived text, never
  the record (added 2026-08-05).** Audio, video, and images an agency
  publishes are official publications; a machine's transcription or
  description of them is not. Where the publisher supplies an official
  transcript or a caption file, that text *is* the record and is treated
  like any other official text. Where it does not, speech-to-text and
  vision output may enter the corpus to drive selection and summarization,
  under three constraints: it is stored in fields that mark it derived and
  never in fields that read as source-provided (§3, transformation
  ownership); it is never quoted as what the government said, and no digest
  prose may attribute its wording to the agency; and it always renders with
  the producing model and prompt version beside it, like every other model
  surface (§3a). An item whose only text is machine-derived is disclosed as
  such in the coverage accounting. The reader must never have to work out
  whether they are reading the record or a machine's rendering of it.

## 2a. Universal Access (non-negotiable, added 2026-09-05)

*Operator ruling, 2026-09-05. This section is a pillar, not a
preference: it sits beside §2 because it makes the same class of claim.
§2 governs whether what we publish is honest. §2a governs whether it
arrived. A digest that is accurate, cited, validated, frozen, and
unreachable has not been published to the person who could not reach
it.*

This project's entire argument is that the official record of the United
States federal government should be easier to reach. A person who reads
with a screen reader, who runs the screen at 400%, who navigates by
voice, who drives a browser with a switch or a head pointer, or who
simply never uses a mouse has exactly the same claim on that record as
anyone else. Where our presentation is what stands between them and it,
we have taken a public record and made it private to readers whose
equipment happens to match our assumptions. That is the failure this
project exists to oppose, appearing in the presentation layer.

The operative method — the design ladder, the modality list, the
measurement procedure, the reusable patterns — is
`docs/accessibility-doctrine.md`, which is subordinate to this section
and may not weaken it. `docs/accessibility.md` is the dated findings
record, and `docs/site/accessibility.md` is the public statement. This
section governs all three.

- **Equal access is an editorial obligation, not a feature.** It is
  scheduled, resourced, and refused-to-be-traded on the same terms as
  citation and provenance. "We will make it accessible later" is the
  same sentence as "we will make it accurate later."

- **WCAG 2.2 Level AA is the floor, never the target.** Where exceeding
  it is cheap and materially better for a named reader, we exceed it and
  record which criterion and why — as with interactive target sizes,
  built to the enhanced 44×44 CSS-pixel standard (2.5.5) rather than the
  24-pixel minimum (2.5.8), because switch access, head pointers, and
  touch are the readers that minimum fails first.

- **Nothing ships that requires script to be operable.** Every
  capability the site offers exists in HTML and CSS. The site carries
  exactly one script — the live page's local-time display — and it adds
  information to a page that is already complete without it. A control
  that needs JavaScript to work is a control that fails for some
  assistive technology; custom widgets built where a native element
  exists are the most reliably broken pattern on the web, and this
  project does not ship them.

- **The published site accepts no input, exposes no endpoint of its own,
  and loads no third-party asset — with two bounded exceptions.** No
  login, no server-side search, no submitting form, no comment field, no
  analytics, no hosted fonts, no content delivery network, and — outside
  the blog — no embedded third-party player. Choosing among static files
  by a request's `Accept` header, and adding response headers to a GET,
  are neither input nor an endpoint. **The first exception (operator
  ruling, 2026-09-13) is the MCP service at `/mcp`**: it reads a JSON-RPC
  request and answers only from the published static files, mounted
  read-only. It calls no model, makes no outbound connection, writes
  nothing, issues no credential, keeps no session, and runs with no
  privilege. Any widening of that exception (a write, a search index, a
  model call, an outbound request, an account) is a new ruling under the
  next rule, not an implementation detail.
  **The second exception (operator ruling, 2026-09-29) is an editorial
  embed on a blog post.** The blog is commentary, not the digest and not
  the official record, and a post may embed official third-party media —
  for example an official US-government video stream — from an
  allowlisted host, always beside a plain link to the same source so the
  post is complete without the embed. The exception is scoped to blog
  post pages (`blog-<slug>.html`); the digest, the live page, and every
  other page still load no third-party asset, and a blog post still
  hotlinks no external image, script, font, or stylesheet. Because
  viewing such a post contacts the embed's provider, the privacy page
  states exactly which pages this affects; the no-third-party guarantee
  for the digest and every non-blog page is unchanged.

- **The access rule and the security rule are the same rule, and neither
  justification may be traded away for the other.** The two preceding
  rules were adopted for reachability, and they are also the site's
  security posture: a page with no script has nothing to inject, a page
  with no endpoint has nothing to exploit, a page that accepts no input
  cannot leak what it was given, and a page that loads nothing from a
  third party cannot be compromised by a third party. A future change
  that argues one of these constraints away on convenience grounds is
  arguing away both at once, and must say so out loud to the operator
  before it is made. The MCP exception was argued this way on
  2026-09-13 and is recorded in
  `docs/ops/plan-2026-09-13-agent-discovery.md`. Read as access, it lets
  agents that speak MCP reach the record without writing a file reader.
  Read as security, it is a new input surface, contained by a read-only
  mount, no egress, no state, a validation layer with strict parameter
  patterns, and rate limits.

- **We design against a named list of modalities, not a general good
  intention.** "Accessible" without a list collapses silently into "the
  keyboard works." The list, each entry binding a concrete design
  consequence enumerated in the doctrine: screen readers; screen
  magnification to 400%; voice control; switch access and scanning; head
  pointers and eye gaze; keyboard-only navigation; forced-colors and
  high-contrast modes; reduced motion; and readers for whom holding
  state in working memory is itself the barrier.

- **Meaning lives in the markup.** Headings are headings, tables carry a
  caption and scoped headers, a link's purpose survives being read out
  of context, a control's accessible name begins with its visible label,
  and state is expressed in the document rather than held in a script.
  This is one discipline serving three readerships at once — people
  reading in a browser, people reading through assistive technology, and
  software reading programmatically (§1, dual audience) — which is why
  there is one artifact and never an "accessible version."

- **Contrast and target size are computed, never judged by eye.** Ratios
  are derived from the declared color values through the WCAG relative
  luminance formula, with translucent fills and opacity composited over
  their resolved backgrounds first, in every palette the site ships.
  Target sizes are computed from the declared box — font size, line
  height, padding, border. A change touching color or control geometry
  states the resulting numbers where the work is recorded.

- **An access regression is a gate failure.** An affordance is never
  removed to simplify markup, shorten a diff, or accommodate a new
  layout, and a change that removes one does not ship. This has the
  standing of a validation gate under §2: it is not weighed against
  delivery.

- **Conformance claims are honest or absent.** We state the standard we
  build to and the method we build by; we do not claim a level of
  verification we have not performed, and we do not manufacture
  assurance we cannot support. Overclaiming access is the same defect
  class as overclaiming provenance (§7) and is treated the same way.

- **A reader's report of a barrier is a defect report about the
  product,** handled on the same footing as a factual correction to a
  digest: it goes on the record and it gets fixed. No reporter is
  required to identify a cause, name a criterion, or know why something
  went wrong.

- **A new page class is not done until it carries an entry in the
  findings record and pinned tests.** Doctrine that nothing enforces is
  decoration; this project's practice everywhere else is rule → code →
  pinned test → dated audit, and access runs the same ladder.

## 3. Data Sources

### Primary: govinfo (GPO)

- **govinfo API** — `https://api.govinfo.gov` — content and metadata for
  publications from all three branches, in self-describing "packages."
  - Requires a free API key from **api.data.gov** (stored in `.env`, never
    committed).
  - Default rate limits: 36,000 req/hour, 1,200 req/minute, 40 req/second.
    (We will operate far below these — see §4.)
  - Key services:
    - `collections` — list packages by collection code **and last-modified
      date**. This is our change-detection mechanism: poll "what changed since
      timestamp X" instead of re-scanning.
    - `published` — packages by official issue date.
    - `packages` / `granules` — package summaries and sub-documents (e.g.,
      individual Congressional Record sections), with formats: XML, PDF, HTML
      (htm), MODS, PREMIS, ZIP.
    - `search` — POST search service (use sparingly; discovery via
      `collections` is cheaper and deterministic).
  - Pagination: `offsetMark` (start with `*`) + `pageSize` (max 1,000).
  - Quirk: ZIP/MODS may return **503 + Retry-After** while generated
    on-demand; honor the header exactly.
- **govinfo Bulk Data** — `https://www.govinfo.gov/bulkdata` — direct XML for
  BILLS (113th Congress forward), Federal Register, CFR/eCFR, Congressional
  Record, and bill status. Append `/xml` or `/json` to a bulkdata URL for a
  machine-readable directory listing; set proper `Accept` headers or expect
  406. Prefer bulk data over the API for large backfills.
  Docs: `github.com/usgpo/api`, `github.com/usgpo/bulk-data`.

**Amended 2026-08-06 — observation-day filing (operator).** A govinfo
package is filed under the Eastern publication day of its FIRST
OBSERVATION by our collector
(`sync.publication_date_of(first_seen_at)`), written once and never
re-derived — a later revision re-fetch never re-files a document.
FAPD's three clocks, in disclosure order: *Date of Action* (as
described in the text — proceedings date, opinion issue date; may be
unavailable), *Date of Publication* (publisher metadata; may be
unavailable), *Date of Observation* (ours — the only timestamp defined
precisely from our own worker metadata, and the source of truth for
filing and sequencing). Why observation and not publisher metadata: a
source outage under metadata filing files a document into a day whose
digest is already frozen — dropped from the record; under observation
filing nothing observed can ever miss its digest. Per-collection
policy: CREC, BILLS, USCOURTS, PLAW file by observation day; FR files
by its cover date (the FR is legally published on its cover date, and
govinfo posts it early — the 2026-08-03 issue was observed
2026-08-01); AGENCYPR keeps the §3 agency dating rule unchanged
(filing agency feeds by observation is the 721-item backfill failure
of 2026-07-31). Every observation-filed item or section states the
document's own date, and the publisher stamp where available, beside
the digest day. Cutover: filing changed with digest 2026-08-06; rows
first seen earlier keep cover-date filing so every frozen digest
re-renders identically (§5 reproducibility). The two Record issues
observed 2026-08-04/05 (proceedings of 08-03/08-04) predate the
cutover and appear in no digest — their summaries remain in the corpus
and day views; disclosed, not backfilled.

### Collections of interest (initial scope)

| Code | Collection | Why |
|------|-----------|-----|
| `CREC` | Congressional Record (daily) | Floor proceedings & debate — the core transcript source |
| `BILLS` | Congressional Bills | Text of introduced/engrossed/enrolled legislation |
| `FR` | Federal Register | Rules, proposed rules, notices, presidential documents |
| `PLAW` | Public and Private Laws | What actually became law |
| `CHRG` | Congressional Hearings | Committee transcripts (published with lag) |
| `CRPT` | Congressional Reports | Committee analysis accompanying bills |
| `DCPD` | Daily Compilation of Presidential Documents | Executive statements, orders, remarks |
| `USCOURTS` | United States Courts Opinions | Judicial branch: opinions from participating federal courts |

Start with `CREC`, `BILLS`, `FR`; add the rest once the pipeline is stable.

*(Status note, 2026-08-02: this table is the adoption plan, not the
running inventory. Synced today: `CREC`, `BILLS`, `FR`, `USCOURTS`,
`PLAW` (`config.COLLECTIONS`), plus the two later collections defined
below this table — `VOTES` and `BILLACTIONS`. `CHRG`, `CRPT`, and
`DCPD` remain unstarted. The code constant is the inventory; this
table records why each collection is in scope.)*

*(Amended 2026-08-07: `AGENCYPR` (§3 agency newsrooms) and `PRESACT`
(below) are also running collections. Neither is a govinfo sync — they
arrive through the agency poll loop — which is why neither appears in
`config.COLLECTIONS`, and it is why both were missing from this status
note until a doc audit found the gap.)*

### Recorded votes (added 2026-07-31)

| Code | Collection | Why |
|------|-----------|-----|
| `VOTES` | Senate and House roll-call votes | What each chamber actually decided, and how each member voted |

Roll-call votes are published by the chambers themselves as structured
XML — the Senate's vote menu and per-vote records, the House Clerk's
roll-call index — not through govinfo, so they arrive through the agency
poll loop with an `xml-index` adapter rather than a collection sync. They
are nonetheless **legislative record, not agency communication**, and are
stored under their own collection code so they never enter the
`AGENCYPR` accounting, the agency dating rule, or the executive-branch
tagging that class carries.

Why they are in scope at all: the Congressional Record carries floor
*proceedings* and BILLS carries the *text*, but neither states the
outcome in a form a reader can count. A recorded vote is a discrete,
dated, consequential act — exactly the shape mechanical selection can
include without judgement. Selection is by existence, not by importance:
every recorded vote of the day is listed, in vote-number order, with no
rule that could prefer one question over another.

**An index is not a feed.** A chamber's vote index lists an entire
session. Ingestion is bounded to a lookback window
(`config.INDEX_LOOKBACK_DAYS`); older votes are outside the window, not
excluded by judgement, and the §3 dating rule governs what a given digest
day lists exactly as it does for every other source.

### Bill actions (added 2026-07-31)

| Code | Collection | Why |
|------|-----------|-----|
| `BILLACTIONS` | Bill actions from the Library of Congress's bill-status record | What a chamber actually did with a bill on a given day — referred, reported, agreed to, rejected |

`BILLS` carries the *text* of legislation as printed and `CREC` carries
the floor *proceedings*; neither states, in a form a reader can count,
what happened to a particular bill on a particular day. The Library of
Congress publishes exactly that through the Congress.gov API: one dated,
plain-language action per bill (*"Committee on Finance. Ordered to be
reported"*, *"Motion to proceed to consideration of measure rejected in
Senate"*). It is a discrete, dated, consequential act — the shape
mechanical selection can include without judgement. **Selection is by
existence, not by importance:** every bill action inside the window is
listed, in bill-designation order, with no rule that could prefer one
measure over another. The API is reached with the same api.data.gov key
the govinfo client already holds, and the key rides in request
*parameters* so §4's redaction keeps it out of the fetch log.

**These items are dated by the publisher, not by observation.** The
record dates each action by the day the chamber took it (`actionDate`)
and publishes it the *following* morning: measured 2026-07-31, of the
250 most recently updated bill records, 97 carried an action dated
07-30 and **none** carried an action dated 07-31, and the bulk of a
day's actions entered the API between 08:00 and 12:00 UTC the next day.
Bill actions are therefore dated exactly as `CREC`, `FR` and `PLAW` are
dated — by the publisher's own date, so a digest for day D lists the
actions the record says happened on D — and *not* by the agency-newsroom
dating rule above, which exists for a source class that publishes
same-day. The lag is a standing disclosure in the section and under
Known gaps, like the judicial publication lag it resembles.

**An index is not a feed** applies here as it does to votes: the bill
endpoint enumerates the entire corpus (429,331 records on 2026-07-31)
in update-date order. Ingestion reads one page of the most recently
updated records per poll and bounds itself to
`config.INDEX_LOOKBACK_DAYS` by action date; anything older is outside
the window, not excluded by judgement.

### Presidential actions (added 2026-08-06, ratified 2026-08-07)

| Code | Collection | Why |
|------|-----------|-----|
| `PRESACT` | Executive orders, proclamations, memoranda, determinations and other presidential actions as the White House publishes them | What the President actually signed, on the day it was issued rather than weeks later |

The executive branch's own instruments were reaching the digest only by
the slow road. `FR` carries presidential documents once the Office of the
Federal Register has compiled them, and `DCPD` — still unstarted — is a
compilation published on a lag behind the events themselves. Neither is
same-day. The White House publishes its own actions as feeds, so the
instrument is available on the day it is signed, and a digest that claims
to cover all three branches should not report the executive's most
consequential acts weeks after the fact.

`PRESACT` is stored under its own collection code rather than folded into
`AGENCYPR` for the same reason `VOTES` is: a signed executive order is
not agency communication. It is an instrument, and it must not enter the
`AGENCYPR` accounting or carry that class's tagging.

**Dating follows the agency rule, not the publisher rule.** These arrive
through the agency poll loop from the White House's own feeds, so a
release the White House dates outside the digest day is counted and not
listed (`PRESACT-EX-01`), exactly as `AGENCYPR-EX-01` does. On the first
day the collection ran, 54 of 60 observed actions were feed backfill —
which is the rule working, not a gap.

Selection is by existence, like recorded votes: every presidential action
published on the day is listed, typed by instrument
(`PRESACT-SEL-01`–`04` for executive orders, proclamations, memoranda and
determinations, and other actions). No rule can prefer one instrument
over another.

### Judicial branch coverage (amended 2026-07-25)

The digest covers all three branches. Judicial coverage is phased:

- **J1 (active):** the govinfo `USCOURTS` collection — opinions from ~140
  participating appellate, district, bankruptcy, and national courts.
  **Structural completeness disclosure (mandatory, standing):** unlike CREC
  and FR, which are the complete official record of their branches,
  USCOURTS is participation-based and is *not* the complete federal
  judicial record. Every digest's judicial section and Coverage Statement
  must carry this disclosure. Mechanical selection leans on the courts' own
  published/precedential designations and court type (appellate summarized;
  district/bankruptcy counted).
- **J2 (planned):** Supreme Court slip opinions and order lists directly
  from supremecourt.gov — our first non-govinfo primary source, admitted
  deliberately because SCOTUS does not publish via USCOURTS; the official
  syllabus serves as the zero-token drafting input (§6 rule 3).
- **J3 (deferred):** docket/filing activity (PACER/RECAP/CourtListener) —
  partial by nature and outside the official-publication model; revisit
  only with a deliberate GUIDE change.
- **Date semantics:** court packages are case-shaped, not day-shaped; a
  digest's judicial items are opinions *filed* on the digest date, and
  publication lag (courts post with delay) is disclosed under Known gaps.

### Agency newsrooms (amended 2026-07-26)

A second non-GPO source class: official agency press releases, statements,
and announcements published on agency websites (RSS feeds preferred;
direct HTML index pages where no feed exists). Governing rules:

- **The registry is the scope authority.** `sources/registry.yaml` (and
  its generated `SOURCES.md`) records every source ingested, planned,
  evaluated-excluded, or unavailable — coverage of the federal source
  universe is measured there, never assumed.
- **Viability is checked, not presumed, and never forced.** A source
  becomes `active` only after a passing robots.txt + feed check through
  our identified client. **No WAF evasion ever** — no browser user-agent
  spoofing, no header games. A site that blocks honestly-identified
  automated access is recorded `unavailable` with the observed behavior:
  that fact is itself accountability data.
- **Continued engagement (added 2026-07-29).** An `unavailable` verdict
  is a snapshot, not a sentence. For each closed source, the standing
  playbook is: (1) search the publisher's own access documentation for a
  door on another host or path (this alone re-opened FCC, Commerce, and
  NOAA candidates); (2) re-probe when documentation, site redesigns, or
  time suggest the verdict may be stale; (3) engage the agency directly
  — webmaster/developer contacts, API feedback addresses, GovDelivery
  teams — to request or encourage a machine-readable channel, always as
  an identified project with a stated public-interest purpose. Outcomes,
  including refusals, are recorded in the registry notes. §1's rule
  governs throughout: coverage grows by doors opening, never by evasion.
- **Mutable-source disclosure.** Unlike the GPO record, agency web content
  can be edited or removed without notice. Digest sections built on this
  class carry a standing disclosure, and §7 (Provenance) governs how
  captures are preserved and how changes are detected and disclosed.
- **The federal publication day (amended 2026-07-30).** A publication
  day runs **midnight to midnight Eastern time in Washington, D.C.**
  (`America/New_York`, DST handled by the zone), because that is the
  clock the publishers keep: the Federal Register's morning release,
  floor proceedings, opinion postings, agency announcements. This is
  the boundary for every digest date, for the live `/today` view, and
  for the end-of-day finalizer's target.

  The rule replaces dating by UTC day, which was wrong in a specific and
  visible way: midnight UTC is 8 p.m. Eastern, so an agency release
  issued at 8:30 p.m. Eastern was filed under the *following*
  publication day — a day the government had not yet begun — and the
  live view rolled over while Washington was still working.

  **Observation timestamps remain UTC** and are stored, rendered
  (`<time datetime>`), and served in machine surfaces as UTC: what is
  Eastern is the *day a document belongs to*, never the record of when
  we saw it. govinfo material is unaffected — its `dateIssued` is the
  publisher's own, already Eastern-based; the change binds the sources
  we date ourselves (agency web and email releases).

  **Applied forward only.** Items already dated under the UTC rule are
  not re-dated: the published record is never rewritten to match a later
  policy (§7). The transition date is named in the worklog and on the
  public methods page, so a reader comparing an old digest to a new one
  can see why a boundary moved.

  **Amended 2026-08-26 — the publication clock is the clock of
  presentation, and one knob (operator).** The publication clock is the
  project's main clock and schedule guide for every timing question,
  and it is named in exactly one place: `config.PUBLICATION_TZ` (the
  IANA zone `FAPD_PUBLICATION_TZ`, default `America/New_York`), with its
  reader-facing labels beside it (`PUBLICATION_TZ_LABEL`,
  `PUBLICATION_TZ_ABBREV`, `PUBLICATION_TZ_PLACE`). Rendered prose and
  code paths never carry a hard-coded "Eastern", "ET", or "Washington";
  they read the labels, so a fork of this project for a state or another
  country changes its clock once (docs/forking.md; the federal working
  calendar, `fedcal.py`, is the second knob). The knob exists for forks
  only: for this project the value is federal policy fixed by this
  section — Washington's clock is the publishers' clock — and changing
  it is a GUIDE amendment, not a configuration edit.

  Three uses of time, kept distinct:

  1. **Storage** — observation stamps (`first_seen_at`, `observed_at`,
     `ts_utc`) are written, stored, and served in machine surfaces as
     UTC. Unchanged, and never converted for storage.
  2. **Dating and filing** — the day a document belongs to is the
     publication-clock day, computed by the one shared helper
     (`sync.publication_date`, `publication_date_of`) and written once
     (`packages.digest_day`). Unchanged.
  3. **Presentation of activity over time** — a graph or a health window
     that shows a reader *when* we ingested or requested something
     (the source cards' 7-day heatmap and 24-hour micro-bars, the
     per-source day-by-day charts, the trailing health windows) buckets
     its days and hours on the publication clock, so a bar labeled
     2026-08-25 covers the same day the 2026-08-25 digest covers, and
     the surface says which clock it shows. Before this amendment the
     source cards bucketed request stamps by UTC day and hour and item
     stamps by publication day but UTC hour — three clocks on one card,
     none labeled — so an evening's polling fell under the next day's
     bar and lined up with nothing the digests said.

  The rule that follows: **a stored stamp is converted to the
  publication clock for bucketing on a reader-facing surface, never for
  storing or dating, and the two clocks are never mixed in one table or
  one graph.** The conversion happens in Python with the zone itself
  (SQLite has no time zones); on the two nights a year the zone shifts,
  a wall-clock hour holds two hours of activity or none, and the surface
  states the day's hour count rather than normalizing it away.
  Trailing-by-the-clock figures ("last 24 hours") are not buckets and
  are unaffected.
- **Dating rule (added 2026-07-28; boundary amended 2026-07-30).** A
  digest for day D lists only releases the agency itself dates on D
  (claimed publication date, resolved to a federal publication day). Items *first observed* on D but claimed earlier — feed
  backfill, newly activated sources, bootstrap sweeps — are **not**
  today's news and are excluded from the listing under `AGENCYPR-EX-01`,
  but they are never silent: the coverage accounting names their count,
  and their captures/documents are stored normally. An item carrying no
  parseable claimed date falls back to the observed date (listed on the
  publication day we first saw it, disclosed as dated by observation —
  the only honest option **for a feed**, whose publisher bounds it to
  what was just published). **Amended 2026-08-02, ratifying the
  behavior shipped with the index adapters on 2026-07-31:** for an
  **index or listing page** — which carries months of undated archive,
  not just what is new — the same fallback would file dozens of old
  releases as today's news in a way `AGENCYPR-EX-01` cannot catch
  (their claimed day would equal the digest day). An undated index
  entry is therefore **dropped, never observation-dated**, and the
  adapter logs the drop count on every poll; a source that mostly
  drops is a source that should not be active. Claimed dates and
  observed dates remain separately
  stored, always (§7 T3/T4: a claimed date is the agency's assertion, not
  our finding).
- **Multi-channel corroboration (added 2026-08-03, operator decision).**
  Several channels can deliver the same document — a DOJ release
  arrives through the newsroom feed AND the subscription email
  (observed 2026-08-03: three such pairs in one day, the email first
  each time). Same-day items sharing a **normalized canonical URL** are
  one document observed through more than one ingestion channel:
  presentation lists it **once**, marked corroborated with the other
  channels named in place — independent receipt is evidence worth
  stating, never a judgment about the content — while EVERY observation
  stays captured, hashed, counted in the coverage accounting, and
  present in the machine surfaces flagged `duplicate_of` (the
  `is_backfill` precedent: agents get the full observation record).
  The merge key is the URL and only the URL, one shared normalization
  used by every surface; **title similarity never merges** (measured
  the same day: three distinct DOJ job postings shared one title), and
  an item without a URL never merges. The merge is presentation, not
  identity: the two package records, their captures, and their
  manifests remain distinct — de-duplicating at ingest would erase the
  corroborating observation, which is the opposite of its value.
- **Cross-time corroboration (added 2026-10-02, operator decision).**
  The same document also reaches us on *different* days through
  different channels: the White House publishes an executive order or
  proclamation on whitehouse.gov (`PRESACT`), and the Federal Register
  compiles the same instrument days later (`FR`/`PRESDOCU`) — a measured
  5-day median lag, tail to ~15 days. The same-day URL merge above cannot
  see this; the two copies carry different official URLs on different
  days. These cross-day duplicates are **recorded as a stored
  relationship** (the `corroborations` table, `src/fapd/corroboration.py`)
  so the later copy can reference the earlier publication. Binding rules:
  **(1)** a **30-day** look-back window, stated publicly so readers
  understand why a digest references a document first published earlier
  (`docs/site/methods.md`); **(2)** the later copy is **never
  suppressed** — it is listed as what the government said that day,
  carrying the prior publication's **source and date**, in the same
  presentation style as the same-day corroboration note; **(3)** the link
  is recorded and shown on the day the **later** copy appears, pointing
  back — the earlier, already-frozen day is read, never rewritten (§5);
  **(4)** a normalized-title match is only a *candidate*; a programmatic
  **secondary body-similarity confirmation** (word-shingle Jaccard plus a
  containment check, thresholds measured from the corpus — no inference)
  must confirm it before a link is recorded; **(5)** detection is
  mechanical, zero-LLM, write-once, run once in the end-of-day pipeline;
  **(6)** the link is appended to the day's committed, hash-chained
  provenance manifest. As with the same-day rule, **every observation
  stays its own distinct row** — this records a relationship *between*
  rows, it never merges or drops one. Direction is inherent and
  backfill-safe: the Federal Register is the compiler, never the origin,
  so the 2026-08-06 White House-feed activation batch (months of actions
  observed on one day) cannot create a spurious link. Scoped to
  presidential documents for now; it generalizes behind an indexed title
  key.
- Ingestion obeys §4 unchanged: paced, budgeted (its own daily bucket),
  fully logged, conditional requests wherever the server supports them,
  robots.txt honored via an RFC 9309 parser with crawl-delay respected.
- **Tiers (amended 2026-07-26).** The registry classifies sources by tier
  so comprehensiveness is measurable against a defined universe rather
  than the famously uncountable full agency list: **Tier 1** — cabinet
  departments, top independents, legislative support agencies (GAO, CBO,
  CRS), the White House briefing room, and core govinfo collections;
  **Tier 2** — major sub-agency newsrooms (CDC, FDA, IRS, FBI, FEMA,
  FAA, service branches, …) and regulator clusters (Federal Reserve,
  FDIC, CFPB, NRC, …) whose output does not flow through their parent
  department's newsroom; **Tier 3** — the long tail, added
  opportunistically. Coverage claims are always stated per tier.
- **Report publishers.** GAO, CBO, and CRS publish *reports*, not press
  releases — closer in character to the GPO record than to newsrooms.
  They are ingested through the same registry/capture machinery, and
  their documents are treated editorially like official analyses:
  attributed to their institution, with its nonpartisan mandate noted.
- **Aggregator sources.** An aggregator (e.g. oversight.gov, which
  collects reports from ~70 Inspectors General) is transport, not origin:
  digest citations must point to the originating agency's document, and
  the aggregator's role is disclosed.

### Email-distributed sources (added 2026-07-29)

A third non-GPO source class: official publications an agency *pushes*
to subscribers — GovDelivery/Granicus bulletins and agency-run
listservs. This is the consent-maximal channel (the publisher
affirmatively transmits the content over its own chosen distribution
system) and the primary path for re-opening newsroom sources whose web
channels refuse identified clients (see
`docs/access-alternatives-research-2026-07-29.md`). Governing rules:

- **Subscribe as ourselves, like any citizen.** One dedicated project
  mailbox, held under the public attribution identity (§9) — never a
  personal address — subscribes through each agency's own signup flow.
  The mailbox address is project infrastructure: recorded in `.env`
  (git-ignored) like other credentials, never committed.
- **Registry integration.** Each subscription is its own registry entry
  (`type: email`, adapter named per platform, e.g. `govdelivery`),
  sibling to — never replacing — the blocked web entry, whose
  `unavailable` record stands as accountability data. The five
  onboarding gates apply, adapted: the "probe" is subscribing and
  parsing the first real bulletins end-to-end; the content evaluation
  compares bulletin coverage against the agency's visible newsroom
  output and discloses the gap (per-topic subscriptions rarely equal
  the full newsroom).
- **The raw message is the capture.** The full RFC-5322 message bytes
  are stored content-addressed, exactly like a web capture:
  `content_sha256` over the raw message is the evidentiary hash;
  normalized extracted text drives change detection as usual.
- **DKIM verification is the corroboration layer (§7).** Each message's
  DKIM signature is verified at ingest and the result recorded; the
  selector's DNS public key is archived alongside the capture (keys
  rotate — the key that verified must be preserved, or the signature
  becomes uncheckable later). A verifying signature over stored raw
  bytes is cryptographic evidence that the agency's chosen distributor
  sent exactly this content — this replaces Wayback corroboration,
  which does not apply to email (GovDelivery's bulletin archives are
  login-walled). *Amended 2026-10-01 (operator): DKIM gates ingestion.* A registered
  sender's message is stored only when its DKIM signature verifies **and**
  the signing domain shares the sender's organizational domain (DMARC
  relaxed alignment); anything else is refused, recorded, and left in
  place, never published. A From header is forgeable; a verified, aligned
  signature is the proof the content came from the official sender, and
  that proof is the condition for publishing it. *History:* the junk
  folder was gated first (amended 2026-09-26) — the collector reads the
  provider's junk folder because providers file real bulletins there
  (found that day: registered senders' bulletins sat in Spam, never
  ingested), and it was the first folder held to verify-and-align, while
  the inbox still ingested DKIM-failing mail and marked it `dkim: fail`.
  The 2026-10-01 amendment removes that asymmetry: the inbox is gated
  too, because publishing content the signature cannot vouch for is the
  integrity risk the gate exists to prevent. Both folders apply the one
  rule; the junk folder is still read from the present forward, never
  backfilled.
- **Dating.** The message's `Date` header (and any bulletin-stated
  date) is `claimed_published_at`; receipt time is our observation.
  The §3 dating rule applies unchanged: digests list what the agency
  dates on the digest day; backfill (e.g. a subscription's welcome
  batch) is disclosed under AGENCYPR-EX-01, never passed off as news.
- **Ingest what is offered — the web refusal still stands.** Bulletins
  are often teasers linking to the newsroom page that refuses our
  client. We ingest the bulletin's own content (mode disclosed:
  `email-full` vs `email-teaser`) and never fetch a link whose host
  blocks us — receiving an email is not consent to crawl the site it
  links to. If the agency later opens the web channel, the adapter
  posture is re-evaluated (gate 5).
- **Our mailbox, our budget.** Polling our own mailbox costs government
  servers nothing; §4's request budgets don't apply to it. It is still
  paced (bounded intraday polls — ~15-minute cadence under continuous
  ingestion, amended 2026-07-30), logged in the access narrative, and
  per-message ingest events are recorded like any fetch attempt in the
  daily manifest — absence must remain an assertion.
- **Consent is revocable.** An unsubscribe request, list removal, or
  bounce-out by the agency is honored immediately and recorded in the
  registry notes — the same standing the no-evasion rule gives a 403.
- **Attribution and register are unchanged.** Bulletins are agency
  advocacy: §2's attributed-speech rule applies exactly as it does to
  newsroom releases.

### Multi-media publications (added 2026-08-05)

A growing share of what agencies publish is not text: audio news
bulletins (USDA's radio service and its peers), image feeds (NASA's
image of the day), and video (DVIDS is the dominant federal source).
These are official publications and belong in scope. The class is
admitted here so the work can begin; each medium still passes the §3
onboarding gates like any other source, and nothing below is a
commitment to ingest a specific site.

- **Text first, always.** The ingest question for every media item is
  what *published* text accompanies it: an official transcript, a
  caption or subtitle file, a supplied caption, alt text, a description
  field in the feed. That text is the record. Machine transcription and
  machine description are the fallback rung only (§3, media
  transformation), and what they produce is derived text under §2 —
  marked, never quoted as the agency's words.
- **We link, we do not rehost.** The digest embeds or links media at the
  publisher's own URL. We do not mirror audio or video, and the point of
  ingesting them is inference and summarization, not redistribution. The
  §4 budgets bind media fetches like any other request, and media is
  heavy: a source whose items cost megabytes each is a source that needs
  a stated byte posture in its registry entry before activation.
- **Integrity applies to bytes, not just text.** A media asset we rely
  on is hashed and recorded like extracted document text (§7), so that a
  file replaced at a stable URL is detectable rather than silent. An
  agency swapping an image or re-cutting a video is exactly the kind of
  change the provenance chain exists to catch.
- **Volume is an editorial problem before it is a token problem.** A
  source like DVIDS publishes far more than a daily digest can carry;
  selection must be mechanical and party-blind (§2) and must happen
  *before* any model sees a transcript or a frame (§6 rule 4). A media
  source that can only be filtered by asking a model what matters is a
  source we are not yet ready to ingest.

### Source adapters (amended 2026-07-28)

Real publication interfaces are irregular: feeds without GUIDs, article
pages that block identified clients, script-rendered sites whose content
lives in embedded JSON, report indexes instead of newsrooms. The pipeline
absorbs this irregularity at **one seam**: the `SourceAdapter` abstraction
(`agencies.py`). A registry entry may name an adapter (`adapter:` field;
default `rss`), and the adapter owns exactly six decisions while the
shared loop owns everything else (conditional GETs, robots, budgets,
capture, provenance, storage, disclosure):

0. **Enumeration** (`items`, added 2026-07-31) — how the fetched index
   bytes become the item list, so a source that is not an RSS feed (an
   XML index, a JSON API) reuses every invariant the loop owns. An
   `items()` reading an index bounds itself to
   `config.INDEX_LOOKBACK_DAYS`: a feed is bounded by its publisher, an
   index is not.
0a. **Request parameters** (`request_params`, added 2026-07-31) — the
   query the index URL is fetched with, for sources whose directed
   channel is an API: page size, sort order, and any credential. Keys
   ride here and nowhere else, because §4's redaction operates on
   parameters — a key pasted into a URL string would be logged.
1. **Identity** (`stable_id`) — what makes two sightings the same
   document (feed GUID; else normalized URL).
2. **Fetch posture** (`wants_article`) — full article fetch, or
   feed-metadata-only (e.g. a source whose articles refuse identified
   clients: we ingest what is offered, never force what is refused).
3. **Text extraction** (`extract_text`) — how served bytes become plain
   text (default HTML stripping; specializations may parse content the
   server embeds statically, e.g. JSON-LD `articleBody` — parsing bytes
   we were sent is legitimate; executing scripts or impersonating a
   browser is not).
4. **Fallback** (`fallback_text`) — what to store when no article text is
   available (title + feed description), always disclosed via the stored
   mode.

**Access hierarchy (amended 2026-07-28).** An adapter reaches for access
methods in this order, and records which rung it stands on:

1. **Directed programmatic access** — whatever the agency itself offers
   for machines: a documented API, bulk data, RSS/Atom feeds, sitemaps.
   Using the channel the publisher built for the purpose is both the most
   respectful and the most stable choice.
2. **Basic web access** — plain fetches of the same HTML pages a citizen
   reads, through the robots-enforcing client, only where no directed
   channel exists.
3. Never: browser impersonation, script execution, or any access the
   source refuses to identified clients.

**Transformation ownership.** The adapter owns the shaping of source data
into the pipeline's schema (documents/captures → packages/extracted_texts
and the analysis context). That shaping should be **as smart as the
source data allows, deterministically**: exploit every structure the
source provides — feed fields, embedded structured data (JSON-LD,
microdata), consistent markup, official metadata — before falling back to
generic text stripping. **LLM inference is the secondary tool**, used
only where programmatic transformation genuinely cannot recover the
context (e.g. classifying an unstructured page's document type, or
repairing text order from a hostile layout) — and when used, it is
budgeted, ledgered, versioned like every other prompt surface (§3a), and
its output is marked model-derived in metadata, never laundered into
fields that read as source-provided.

**Media transformation specifically (added 2026-08-05).** The same order
applies with a sharper edge, because the gap between the record and our
rendering of it is widest here. An official transcript or caption file,
where the publisher offers one, always beats speech-to-text; published
alt text or a supplied caption always beats a generated description.
Machine transcription and machine description are the fallback rung,
never the first reach, and a source is probed for the official artifact
before any model is pointed at the media. What they produce is derived
text under §2 — marked, never quoted as the record.

General guidance (see `docs/adding-sources.md` for the how-to): prefer
configuration (registry fields) over code; write an adapter only when
identity, posture, or transformation genuinely differ; ground it in probe
evidence (captured bytes, not assumptions); keep §2/§7 invariants —
attribution, capture-before-extract, honest disclosure of what could not
be extracted. The worked example is the USPS adapter (no GUIDs +
redirect-interstitial links).

### Source onboarding lifecycle (amended 2026-07-26)

Adding a source is an evaluation, not a URL paste. Every source moves
through these gates, each recorded in the registry entry:

1. **Registered** (`planned`): identity, description, best-known URLs,
   tier — added to the registry so the gap is visible.
2. **Probed:** `scripts/check_sources.py` exercises the *whole* ingestion
   chain through our identified client — robots verdict, fetch (captured
   into provenance), format detection with feed autodiscovery, item
   enumeration with field inventory (GUIDs? dates? full text or
   teasers?), and one sample article fetched and text-extracted. Findings
   are stored as structured JSON; failures record exactly what was
   observed (never retried into submission, never evaded).
3. **Content-evaluated:** before activation, someone (human or model)
   reviews the probe findings and answers, in the registry entry's notes:
   *what does this source publish in total, and what fraction will our
   ingestion see?* (e.g. a feed carrying only the latest 10 items of a
   40/day newsroom under-covers it; an index page may expose categories
   the feed omits). Under-coverage is disclosed, not discovered later.
4. **Active:** ingestion wired, appearing in digests, coverage-statement
   accounting includes it.
5. **Re-evaluated:** any persistent fetch failure or site redesign drops
   the source to `unavailable`/re-probe; status changes are worklog
   events.

## 3a. Prompt Governance (amended 2026-07-26)

All LLM prompts are code, versioned, and change through procedure:

- **Inventory** (amended 2026-07-30; source surfaces added 2026-08-03;
  short Day in Review added 2026-09-28).
  Eight prompt surfaces exist: the map/summarization preamble
  (`analyze._PREAMBLE`, versioned by `PROMPT_VERSION`), the plain-speak
  restatement preamble (`analyze._PLAIN_PREAMBLE`,
  `PLAIN_PROMPT_VERSION`), the Day-in-Review compose prompt
  (`compose._PROMPT`, `COMPOSE_PROMPT_VERSION`), the short Day-in-Review
  prompt below (`compose._SHORT_PROMPT`, `SHORT_REVIEW_PROMPT_VERSION`),
  the section quick-read
  prompt (`compose._SECTION_PROMPT`, `SECTION_PROMPT_VERSION`), the
  section discovery-key prompt (`tags._TAG_PROMPT`,
  `TAG_PROMPT_VERSION`, added with §6 rule 12a), the developer-insight
  suggestions prompt (`insight._PROMPT`, `INSIGHT_PROMPT_VERSION`), and
  the source-page surfaces below (`SOURCE_ASSESS_PROMPT_VERSION`,
  `SOURCE_DESC_PROMPT_VERSION`). Each layer versions independently — a
  deliberate design so iterating on one never regenerates the artifacts
  of another.
- **Short Day in Review (added 2026-09-28, operator).** On a publication
  day where no observed document passed a summary rule, the Day in
  Review was absent: the compose prompt works from item summaries, and
  there were none. On 2026-09-27, a Sunday with 225 district-court
  opinions and five agency releases, the digest opened straight into
  section 1, and readers expect the opening paragraph every day.
  The short review fills that gap under these rules:
  - **Trigger.** It is written only when the day observed at least one
    document AND no document for the day passed a summary rule
    (`rules.select_items` is empty). A day where documents qualified
    but no summary was produced is not a quiet day. It is a gap, and it
    keeps today's behaviour: no Day in Review, disclosed as a missing
    layer.
  - **Input.** The day's mechanical counts, district and bankruptcy
    opinion counts by court (no case names), the `fedcal` calendar note
    when there is one, and the titles of items the digest lists under
    its own listing rules (AGENCYPR-SEL-01, VOTES-SEL-01,
    BILLACTIONS-SEL-01). Every one of those items has passed a
    mechanical rule, so §6 r4 holds, and the model sees only the title
    the digest already prints verbatim, never a document's text. This
    is also why the call is not the SQL query §6 r2 forbids: the model
    writes prose from the titles, not just a restatement of counts.
  - **Wording.** The review opens by saying it is short, because few
    publications were observed and none met the digest's summary rules,
    and it gives the calendar reason when there is one. It never
    characterizes the day's publications as minor, routine or
    insignificant, nor the opposite. Volume is a count, and
    significance is not ours to judge (§2). It quotes titles verbatim
    and attributes them to their publishers. One paragraph, about
    60–110 words.
  - **Gate.** The same banned-lexicon check the render applies is run
    on the text **before storage**. A review that fails the check is
    not stored, and the digest renders without a Day in Review, the
    same as before this rule existed. A short review can never block a
    day's publication.
  - **Storage and label.** It is stored in the Day in Review's slot
    (`day_summaries`, marked `kind = 'short'` with its prompt version).
    It renders under the same heading with its own footnote stating
    what it was composed from. It is model output, so it is ledgered
    (`compose:short-review`), and the Inference row attributes it like
    any other layer. If item summaries for the day appear later, the
    ordinary Day in Review replaces it. It is forward-only: no frozen
    day gains one retroactively.
- **Source-page model surfaces (added 2026-08-03, operator-approved
  plan).** Two reader-facing prose layers on the per-source pages, both
  cheap-tier, batched, ledgered, restating the §2 banned list from
  `config.BANNED_TERMS` AND scanned by the same gate regex **before
  storage** — a failed scan stores nothing and the page renders without
  that block; the gates are never loosened for them. Both render
  labeled model-derived with date, model, version, and trigger.
  - **Source assessment** (`SOURCE_ASSESS_PROMPT_VERSION`): a prose
    restatement of OUR measured ingestion relationship — formats seen,
    cadence, delivery quirks, incident history from registry notes,
    what changed since the last assessment. Input is the measured
    stats, the registry entry, and the source's own previous stored
    assessment ONLY — the prior text is our own derived artifact and is
    what "what changed" is measured against; outside knowledge stays
    excluded. It obeys the health-page law:
    it reports our observation of our own ingestion, never an opinion
    about the publisher — no quality judgments of an agency, ever.
    Regenerated when none exists, at 30 days of age, or when the
    source's health label changes.
  - **Source description** (`SOURCE_DESC_PROMPT_VERSION`): what the
    source IS — a short summary (1–2 sentences) and a 250–500 word
    orientation for readers. This is the ONE surface licensed to draw
    on the model's general knowledge of public institutions (a registry
    entry cannot say what the FDA is), and it carries that license's
    price: it is labeled a model-written orientation, never presented
    as official-record content, and it must remain factual and
    opinion-agnostic about the institution it describes. Regenerated
    only when the registry entry changes or the version bumps — never
    on a timer.
- **Media model surfaces (admitted 2026-08-05, not yet built).** The
  multi-media class (§3) will need up to three further surfaces:
  transcription of audio and video that arrives without an official
  transcript, description of images that arrive without published alt text
  or a caption, and summarization over a transcript or sampled frames.
  They are named here so the governance lands before the code rather than
  after it. Each arrives with its own version constant, its own ledger
  rows, the §2 banned list restated in-prompt, the same storage-time gate
  the source-page surfaces use, and the derived-text marking §2 requires.
  Until they exist the Inventory above stays at eight — this bullet is a
  commitment, not a claim.
  *Narration (noted 2026-08-24).* Text-to-speech narration of our own
  prose (`src/fapd/tts.py`, built 2026-08-18) is a model-generated
  output that exists in the code but is **gated off and outside the
  Inventory**: it has no version constant, no ledger rows, and no
  storage-time gate, and production sets no key for it. Only the About
  page's pre-recorded narration is served. It joins the Inventory when
  it meets the conditions the media surfaces above state — versioned,
  ledgered, gated, labeled — and not before.
- **The insight surface is developer-facing, never editorial.** Its
  output appears only in the daily operations report under
  `provenance/runs/` — never in a digest, the site's reader pages, or
  any coverage claim. It is labeled model output (§2) and its input is
  the run's own mechanical metrics, never document content. Because it
  is outside the published digest, the render-time lexicon gate does not
  apply to it; the labeling rule still does.
- **The plain-speak contract specifically** (the most iterated surface):
  input is ONLY the stored summary (never raw text, never outside
  knowledge); output is one sentence ≤ ~35 words; jargon is expanded into
  ordinary words; dates/deadlines preserved; the §2 banned list restated
  inside the prompt AND enforced un-masked by the render-time lexicon
  gate — two independent layers, prompt-side and validator-side.
- **Iteration procedure:** (1) edit the prompt text in code; (2) bump
  that surface's version constant; (3) state the regeneration scope in
  the worklog entry (what re-runs, what it costs — the version keying
  makes this precise); (4) the validation gates are never loosened to
  accommodate a prompt change — if new prose trips the lexicon, the
  prompt is wrong, not the gate; (5) spot-audit a sample of regenerated
  output against §2 before the next digest publishes.
- **Measured-cost discipline:** prompt iterations are cheap by design
  (plain-layer rephrase ≈ 85K tokens/day of data; compose ≈ 30K) —
  this cheapness exists because of the version decoupling and must be
  preserved by it.

### Secondary (later phases)

- **Congress.gov API** (`api.congress.gov`, same api.data.gov key) — bill
  status, actions, cosponsors, votes metadata. **Partly promoted
  2026-07-31:** the `bill` endpoint is active and supplies the
  `BILLACTIONS` collection above; committee meetings, nominations,
  treaties and the beta House roll-call endpoint remain later phases.
- **FederalRegister.gov API** — richer FR metadata (agencies, significance
  flags), no key required.

## 4. Respectful Access Policy

We are guests on public infrastructure. Rules, enforced in code, not by
discipline:

- **Self-imposed budget:** max **1 request/second sustained per host**, an
  **hourly ceiling**, and a daily cap. The client refuses to exceed any of
  them, counting from the fetch log so the limits hold across processes and
  restarts.

  **Amended 2026-07-31 (operator-authorised, on evidence).** The govinfo
  daily cap rises from 2,000 to **6,000 requests/day**, and a ceiling of
  **500 requests/hour** is added. The evidence, recorded because a budget
  change is not made on preference: api.data.gov — the shared GSA service
  govinfo runs on — documents **1,000 requests per hour per key** and
  answers **429** when that is exceeded. In three days of logs we have
  received **no 429 of any kind**, and at 2,000/day we averaged about **83
  requests per hour**, roughly 8% of the allowance. The hourly ceiling is
  half of what the publisher permits and is the limit that actually keeps
  us clear of theirs; the daily figure is bounded by it. The ceiling binds
  every client including the end-of-day finalizer — it is the publisher's
  limit, not ours, and nothing exempts anyone from it.

  **What this amendment does not do.** It does not raise the per-second
  pace, does not weaken any crawl-delay, and does not change the rule that
  the answer to slowness is fewer requests. **Failed attempts still count
  against the budget** — a 503 cost the server a request whatever it
  returned to us. On 2026-07-30, 882 of 4,868 govinfo requests were 503s,
  so roughly a fifth of the day's allowance was spent on the server's own
  unavailability; the response to that is fewer requests, never faster
  retries.

  **Amended 2026-08-10 (operator-authorized, on evidence) — a per-package
  retry ceiling for downloads.** The amendment above established that
  failed govinfo requests count against the budget on purpose and that
  "the response to that is fewer requests, never faster retries" — but
  `sync.py`'s download queue had no mechanism to act on that principle
  across cycles: a package that failed once re-entered the exact same
  `pending`/`failed` query every ~30 minutes, indefinitely, with no
  ceiling. The 2026-07-31 ruling accepted an 18.1% govinfo error rate
  (882/4,868, one-time 503s from on-demand ZIP/MODS generation); daily
  insight reports from 2026-08-04 through 2026-08-09 measured a chronic
  22-26% rate instead — the gap is attributable to packages that are not
  merely slow to generate but persistently stuck, re-attempted forever
  and resurfaced first every cycle by the `date_issued DESC` sort. After
  `config.MAX_PACKAGE_FETCH_ATTEMPTS` (48, ~24 hours of cycles)
  consecutive cycle-level failures, a package is marked
  `fetch_status='exhausted'` — a disclosed gap distinct from `'skipped'`
  (a deliberate non-fetch) — and stops re-entering the download queue; a
  later content revision (`last_modified` advancing) resets the ceiling,
  since a revision is a new problem, not a continuation of the old one.
  This is the same shape as §6 rule 14 (`MAX_ITEM_SUMMARY_ATTEMPTS`) and
  the EOD finalizer's ladder, generalized to the sync layer, which never
  had it. This does not touch the daily cap, the hourly ceiling, the
  per-call attempt count, or per-call backoff — the fix reduces total
  request volume over time by ending a request source that should never
  have been unbounded, in the same direction as the standing rule, not
  against it.

  **Amended 2026-09-18 (operator-authorized, on evidence) — collect a
  document when it is observed, not in bulk at midnight.** The hourly
  govinfo ceiling rises from 500 to **800 requests/hour**, and the
  per-cycle download cap rises from 50 to **350 packages per collection
  per cycle** (`config.GOVINFO_DOWNLOADS_PER_CYCLE`).

  The operator's ruling, which is the reason for the change: a cap of our
  own choosing was costing the digest its completeness, and completeness
  is the point of the project. "If we have the ability to download and
  capture the source then we should do so at the time that it is
  observed, not as a bulk process at midnight."

  The evidence, recorded because a budget change is not made on
  preference:

  - Federal courts publish in an evening burst, not evenly. On
    2026-09-17, 492 USCOURTS packages were first seen between 4 p.m. and
    9 p.m. Eastern, 202 of them within a single hour. The highest demand
    ever seen in one 30-minute cycle in steady-state operation is **346
    packages** (2026-09-12, 02:00 UTC); the next five are 304, 259, 254,
    236 and 225.
  - A package download costs **2.68 requests** measured over 458
    packages, or 2.06 without the retries the publisher's own 503s
    provoke. The old cap of 50 therefore allowed about 100 packages an
    hour against a burst of 202, so a queue survived every evening.
  - The queue was not a budget problem. On 2026-09-17 we spent 2,388 of
    6,000 daily requests and the busiest hour reached 394 of the then
    500 ceiling. **Our own cap, not the publisher's limit, was the
    binding constraint**, and that is the defect this amendment fixes.
  - api.data.gov documents **1,000 requests per hour per key** and
    answers 429 above it. In **110,304 govinfo requests** across the
    project's life we have received **zero 429s of any kind**, including
    one hour that reached 714 requests on 2026-07-31. The new ceiling is
    80% of the documented allowance, leaving 200 requests an hour of
    margin.

  **The principle this settles.** The limit that binds us should be
  derived from the publisher's stated threshold, not from an internal
  number chosen before we had traffic to measure. The per-cycle cap
  stays, because an unbounded queue drain is a request-volume bomb on a
  listing surge, but it is now set above observed demand so that the
  hourly ceiling is what actually governs. A cap that silently truncates
  the record is worse than no cap, because the reader cannot see what it
  removed.

  **What this amendment does not do.** It does not raise the per-second
  pace, which stays at 1 request/second sustained per host. It does not
  weaken any crawl-delay. It does not change the daily cap of 6,000, which
  is not the binding constraint and is not approached. It does not exempt
  anyone from the hourly ceiling, the finalizer included. It does not
  change the rule that failed attempts count against the budget, and it
  does not license faster retries: the answer to a 503 is still fewer
  requests. On the contrary, the 503 retry cost on the USCOURTS `/zip`
  endpoint (297 of 755 calls on 2026-09-18) is recorded separately as an
  operational item and remains the next reduction to make.

  **Amended 2026-10-03 (operator-authorized, on evidence) — a source that
  is not ready does not hold the queue.** The operator's ruling, which is
  the reason for the change: "the reality of having dozens of FedGov
  sites and servers as collection sources means we are likely to see
  outages, just as any server will have some downtime. Let's ensure these
  source outages are not actually holding other collection or digestion
  processes," and "let's rotate through the queue smartly if one source
  is not available when it is tried, allowing for any good and operable
  sources to function."

  The evidence, recorded because a change to how we retry is not made on
  preference:

  - govinfo builds a court opinion's ZIP on demand and answers **503 with
    `Retry-After: 30`** until the file exists. Over the ten days to
    2026-10-03, **2,698 of 6,359** USCOURTS packages got that answer on
    the first request. The second request succeeded **74%** of the time;
    the third, fourth and fifth succeeded **34%, 21% and 14%**. Every
    `Retry-After` in the retained log is 30 seconds.
  - The client slept in place through each of those waits, and the
    download queue is serial. Every package that was not ready therefore
    stopped every package behind it, and every other govinfo collection
    as well, because one worker serves the collections in turn.
  - On 2026-10-02/03 the publisher's file generation failed for about
    twelve hours. First requests still succeeded two times in three, but
    the second request succeeded **13 times in 303**. Each failing
    package held the queue for two minutes, the queue moved at about
    thirty packages an hour, and **1,039 requests** were retries that
    failed again. The backlog met the end of the day; a collector cycle
    still in flight and the finalizer shared one hour and both stopped at
    the hourly ceiling at 04:14 UTC; and **66 packages** filed under
    2026-10-02 arrived after its digest had frozen (750 opinions counted,
    919 on record).

  The rule, in four parts:

  1. **Set aside, continue, come back.** A download is tried once. When
     the server says the file is not ready — a 503 or 429, any other 5xx,
     or no connection — the package is set aside and the queue continues.
     It is revisited after the rest of the queue has been served, **never
     sooner than the server asked**, and the worker waits only when
     nothing else is left to do.
  2. **Three tries per package per cycle, down from five**
     (`config.GOVINFO_DOWNLOAD_TRIES_PER_CYCLE`). A package still not
     ready is tried again next cycle, and a failed cycle still counts
     once toward the 48-cycle ceiling of the 2026-08-10 amendment,
     however many tries it took.
  3. **An unavailable source is left alone.** A second chance is any try
     after a package's first: a revisit, or the first try of a package
     that failed an earlier cycle. When ten second chances in a row are
     turned down (`config.SOURCE_UNAVAILABLE_STREAK`), packages that
     already failed an earlier cycle are no longer tried in this cycle,
     and nothing set aside in this cycle is revisited. The untried stay
     queued, they are not charged a failed cycle they did not have, and
     the least-tried are probed first next time, because the queue is
     now ordered by fewest failed cycles and then newest. A package new
     to the cycle is never skipped for this reason: a new document is
     always asked for once. Its revisits stop with everyone else's
     (amended 2026-10-06, operator: in the outage of 2026-10-03, 141 new
     packages were set aside and none arrived on a later try, and their
     second and third tries tripled the hourly load on the publisher
     while it was down; on the ordinary weekday of 2026-10-05 every one
     of 251 set-aside packages arrived on a later try, a day this
     amendment does not change). On an ordinary day ten
     refusals in a row is about one chance in a million; in the outage
     it is what happened, and the rule turns an outage's cost to the
     publisher from several requests for every stuck package into a
     handful of probes per cycle.
  4. **No worker waits in place longer than 120 seconds on a server's
     say-so** (`config.MAX_RETRY_WAIT_SECONDS`), for any source. A longer
     `Retry-After` is honored by not asking again in that cycle. One
     header could otherwise have parked a worker, or the end-of-day run
     that waits for every host, for a day.

  **And the finalizer's share of the hour.** The reserve that keeps
  collectors to 85% of a daily budget (below, added 2026-07-31) now
  applies to the hourly govinfo ceiling as well: collectors stop at
  **680 of 800**. The ceiling itself is unchanged and still binds the
  finalizer. A collector that rotates can use an hour more fully than
  one that sleeps, and the invariant of this section is that continuous
  polling must never starve the canonical run.

  **What this amendment does not do.** It does not raise the per-second
  pace, the hourly ceiling or the daily cap, and it adds no try that the
  old in-place ladder did not make: it makes fewer. It does not let any
  request be repeated sooner than the server asked. It does not change
  the rule that failed attempts count against the budget. It does not
  change the in-place ladder for listings, summaries and agency
  requests, except to cap the wait as part 4 says. And one limit is
  stated rather than solved: a `Retry-After` longer than the interval
  between cycles is honored for the rest of that cycle but is not yet
  remembered across cycles. None has ever been received.

  **Agency class raised 500 -> 1,500/day (amended 2026-07-31,
  operator-authorised).** The condition set was "as long as we aren't
  violating any bot/server restraints set by source servers", so the
  evidence is what those servers actually declare. **No publisher
  declares a daily request cap** — robots.txt has no such directive, and
  none of our hosts sets the `Request-rate` or `Visit-time` extensions.
  What they declare is **crawl-delay**, which governs spacing, not volume,
  and which we honor exactly and unchanged: gao.gov 420s, fda.gov 30s,
  fema.gov 15s, justice.gov and odni.gov 10s, ftc.gov 5s. At hourly
  polling each host receives about **24 requests a day — one an hour**.

  The raise was made **after** removing the waste it would otherwise have
  funded: the robots cache lived on a client instance while the collector
  built a fresh client every cycle, so a 24-hour TTL never survived one
  poll and roughly half of every cycle re-asked permission already
  granted (F-007). Fixing that first is the §4 principle applied to
  ourselves — fewer requests before more allowance.

  **Agency class raised 1,500 -> 3,000/day (amended 2026-08-06,
  operator-authorised).** Same condition, same evidence discipline,
  re-measured on production rather than assumed. What the publishers
  declare is unchanged: across the 18 hosts whose robots.txt we hold,
  **none declares `Request-rate` and none declares `Visit-time`** — no
  daily cap exists to be near. Eight declare crawl-delay (gao.gov 420s
  down to nasa.gov 1s), which is spacing and is enforced per host by the
  client independently of this number: raising the daily allowance
  cannot make a single host receive requests any faster.

  What we do, measured over the seven days to 2026-08-06: **~42-46
  requests per host per day, about 1.8 an hour** — roughly one request
  every 33 minutes to a federal web server. Refusals over the project's
  whole history: **zero 429 responses from any government host** (all
  178 recorded 429s are web.archive.org, a separate corroboration budget
  with its own cap), and 17 real content refusals across 25 hosts — the
  other 103 4xx responses are robots.txt fetches, which under RFC 9309
  mean *allow*.

  The trigger was arithmetic, not appetite. Production reached 1,287
  agency requests on 2026-08-06 against a collector ceiling of 1,275
  (85% of 1,500; the remainder is the §4 EOD reserve), and refused to
  poll three newly activated sources. At roughly 29 requests per source
  per day, 1,500 supports about 44 sources and the registry had already
  passed that. 3,000 supports about 88, against 27 planned entries still
  waiting — and leaves the per-host rate exactly where it is, because
  budget buys *breadth*, never speed.

  **What this amendment does not do.** It does not touch crawl-delay,
  the per-host pacing clock, the govinfo budget, the hourly govinfo
  ceiling, or the EOD reserve fraction. It does not license article
  fetches a source's posture excludes. And it does not change the
  standing rule that a refusal is honored, never evaded and never
  retried into submission.

  **Finalizer reserve (added 2026-07-31).** Continuous collectors may spend
  only **85%** of a daily budget; the remainder is reserved for the
  end-of-day finalizer. On 2026-07-30 the collectors spent all 2,000
  govinfo requests on historical backlog and the finalizer could not sync
  the day it was finalizing, so that day's digest carries no Congressional
  Record, no bills and no public laws at all. A day already collected is
  published even if its top-up sync cannot run; the gap is disclosed.
- **Concurrency across hosts only — never against one.** Ingestion may poll
  distinct hosts in parallel (added 2026-07-28: one worker per host group,
  each with its own client), because politeness is a promise made to each
  server individually: every host still sees at most 1 request/second, its
  robots.txt crawl-delay, and conditional requests, exactly as if it were
  the only source. Two sources sharing a host always share one worker and
  one client, so their pacing clocks are common. Daily budgets remain
  global across workers (counted from the shared fetch log); the check is
  read-before-request, so concurrency can overshoot a cap by at most the
  worker count — budgets are set with headroom for exactly this reason.
- **Poll, don't hammer (amended 2026-07-30 for continuous ingestion):**
  polling is watermark-delta at bounded intervals — each ask remains "what
  changed since my last watermark," now repeated through the day on
  per-source-class clocks (govinfo ~30 min, agency feeds ~60 min via
  conditional requests, our own mailbox ~15 min) instead of once. **The
  binding invariants do not loosen:** at most 1 request/second per host with
  crawl-delay overriding downward, per-class daily budgets enforced by the
  client, every request logged, identified UA. Frequency is additionally
  governed by **backpressure** *(scope stated precisely, 2026-08-02)*:
  past 70% of the **agency class's** daily budget its host collectors
  double their interval for the rest of the UTC day. The govinfo class
  is governed differently and deliberately: its collectors may spend
  only 85% of the daily budget (the finalizer reserve, below) and every
  govinfo client — finalizer included — obeys the 500/hour publisher
  ceiling. Extending interval-doubling to the govinfo collector is an
  open item, not an assumed behavior. Either way the invariant is the
  same: continuous polling must never starve the canonical run.
- **Date-bound every sync.** A sync with no stored watermark (first run, or a
  reset) must not walk open-ended history: it starts at now minus a small
  fixed lookback window (`INITIAL_SYNC_LOOKBACK_DAYS`, currently 3 days) and
  sets the watermark from there. Older history is only ever acquired as a
  deliberate bulkdata backfill, never as an accidental API crawl.
- **Never re-download unchanged content.** Cache everything fetched, keyed by
  package ID + lastModified. Honor HTTP caching (ETag/If-Modified-Since)
  where offered.
- **Honor server signals:** back off exponentially on 5xx, respect
  `Retry-After` exactly, watch `X-RateLimit-Remaining` and stop early if it
  drops unexpectedly.
- **A request to slow down is obeyed at once, by the whole host, and
  reported (amended 2026-12-20, operator).** A source's own signals are
  its policy, and a new one is news to the operator the moment it
  arrives. The incident: NIH's news-release feed answered 429 once on
  2026-12-15 and again on 2026-12-17, when the client retried in place
  four times within 30 seconds, as this section then allowed for a 429
  that named no `Retry-After`; the host kept its hourly pace, and from
  2026-12-18 every poll was refused with 403. The host's state read clean
  throughout, and the first signal was the nightly error rate two days
  later.
  1. **A 429 is never retried in place,** by any client. Neither is a
     503 that carries `Retry-After` from an agency host: that is the same
     request, to come back later. The request ends there, and so does
     every other request to that host in this cycle. The host's polling
     interval doubles, and nothing goes to it before any `Retry-After`
     has passed. Each further signal doubles the interval again, up to
     24 hours. The host returns to its normal interval one halving at a
     time, each after three clean polls in a row. The hold is enforced by
     the client from its own record, so it binds every process that
     reaches the host, the finalizer and probes included.
  2. **govinfo** follows the same rule for a 429 (none has ever been
     received). Its 503 with `Retry-After` for a file that is not built
     yet is a different signal and keeps the set-aside rule of 2026-10-03.
  3. **A new refusal holds its source.** When a source's feed or index
     URL answers 401, 403 or 451 twice in a row, the source is held: it
     is polled no more than once a day, and never through another path,
     client or identity, until the operator rules on it (`unavailable`,
     or back to normal on a fresh answer). A hold survives restarts.
  4. **Every change in a source's behaviour is reported when it
     happens,** once per change, never once per request: a host's first
     429 or `Retry-After`; a source's first refusal, and its hold; a
     robots.txt whose answer or directives changed; and a host or source
     that returns to normal. Each is an operator notice through the same
     path as the end-of-day notices: slow-downs, refusals and holds as
     alerts, a robots.txt change as a warning. A host that is slowed or
     refusing never reads clean in the collector's state. The nightly
     operations report opens with the window's behaviour changes, ahead
     of its error-rate tables.

  5. **A source that cannot be read is recorded, reported and asked less
     (amended 2026-12-27, operator).** NOAA's news feed failed four polls
     that day with 504s and 500s. Each poll retried five times, every
     hour, and the host's state read clean; only the log said otherwise.
     A failed poll is now any feed or index answer we cannot read that is
     neither a refusal (rule 3) nor a request to slow down (rule 1): a
     server error, no answer, any other error such as a 404, a body that
     is not a feed, or a robots.txt that cannot be read or disallows the
     feed. Our own request budget stopping us is not one.
     - *Asked less:* the first failure keeps the ordinary in-place retries,
       because most are a blip (in the 30 days before, 14 of 24 retried
       polls then succeeded). While a source on the host stays failing,
       every request to that host is made once, with no in-place retry,
       and a host whose every source is failing is polled at twice its
       normal interval. The wait stops there, short of a refusal's, so
       that a feed that returns is read again within about two hours.
     - *Reported:* the first failed poll is recorded as a change in the
       source's behaviour and is an operator notice, as a warning, once
       per outage; so is the return. A host whose every source is
       failing never reads clean in the collector's state, and one failing
       source among several is named there without marking the others.
     - A normal answer clears the record at once. Nothing is held: a
       failing server has not refused us.

  **What this amendment does not do.** It raises no budget, ceiling or
  pace. It does not change the backoff for other 5xx answers (rule 5,
  a week later, does, and only to ask less), the
  govinfo set-aside, crawl-delay, or the rule that a refusal is honored,
  never evaded and never retried into submission. A robots.txt that
  answers 4xx still allows what it allowed under RFC 9309; what is new
  is that a robots.txt answer that *changes* is reported.
- **Bulk data for bulk needs.** Any backfill of more than a few days of
  history uses the bulkdata endpoints (built for this), run off-peak
  (overnight US Eastern), throttled.
- **Identify ourselves:** descriptive `User-Agent` with contact email.
- **Log every request, twice.** Accountability has two layers, both with the
  API key redacted:
  1. `data/fetch_log.db` — the canonical, queryable record of every outbound
     request to a publisher (URL, UTC timestamp, status, bytes, elapsed ms,
     attempt, error), written by the HTTP client itself so no fetch of
     official material can bypass it. Two outbound classes live elsewhere
     by design (noted 2026-08-24): inference calls are ledgered in
     `data/llm_ledger.db` (§6 r7, every call including failures), and the
     text-to-speech path (`tts.py`) is gated off in production and ledgered
     nowhere — it stays off until it is (§3a).
  2. `data/logs/access-YYYY-MM-DD.log` — a human-readable narrative at DEBUG
     level (every request, pacing sleeps, retries and why, watermark moves,
     per-package outcomes), regardless of console verbosity.
  `scripts/audit.py` reports our footprint from layer 1 at any time:
  requests/day vs. budget, status mix, bytes, retries, recent errors.

## 5. Architecture Concept

Four stages, each writing durable artifacts so any stage can be re-run
without touching upstream:

```
[1 FETCH]  scheduled sync → govinfo collections delta → download new/changed
           packages → store raw (XML preferred; PDF where graphics require)
           + metadata + fetch log
                │
[2 EXTRACT] parse raw XML → normalized records (speaker, chamber, bill ids,
           agency, doc type, dates, full text) → local store (SQLite to
           start). Graphics flagged in the source (FR <GPH>) are inventoried
           per document and extracted as individual image assets.
                │
[3 ANALYZE] mechanical aggregation first (counts, stages, cross-references);
           LLM summarization second, constrained by §2 rules, always with
           citations back to package/granule IDs. Selected items' graphics
           get a vision pass (see §6) so visual content informs the summary.
                │
[4 REPORT]  daily digest (Markdown): headline activity, per-chamber summary,
           new rules/laws, tracked-item updates, coverage statement.
           Digests embed relevant source graphics (stored under
           digests/assets/, cited like text) rather than only linking out.
           A static HTML site (site/, built by scripts/build_site.py) is a
           derived, zero-LLM presentation layer over the canonical
           Markdown — regenerable at any time, suitable for local viewing
           and GitHub Pages.
```

- **Continuous operation and the two-artifact model (amended
  2026-07-30):** ingestion runs continuously — a single supervisor
  process (`src/fapd/collect.py`) with per-source-class workers on their
  own clocks (a 420-second crawl-delay host simply lives on its own
  clock without delaying anyone), journaling arrivals into
  `item_journal` with observation timestamps. Presentation splits into
  two artifacts: a **live `/today` page** — derived-only, never
  committed, updating through the day, carrying a mandatory disclosure
  block ("preliminary; items may be re-dated, re-summarized, or
  excluded by end-of-day editorial gates; the dated digest is the
  record") — and the **canonical dated digest**, produced by the
  end-of-day finalizer run (`run_pipeline.py`), frozen by its
  validation gates, and committed as the §7 integrity record. Intraday
  state never bypasses a gate: whatever `/today` showed, the canonical
  digest is what the validation gates passed.

  **Amended 2026-08-02 — what the live page may do.** `/today` is not
  raw arrivals: it applies the *mechanical* editorial layer, and must,
  because a live page that ignores the §3 dating rule lists archive
  backfill as today's news (observed 2026-07-31, 721 items). The
  license and its limits: the live page MAY apply any zero-LLM,
  deterministic rule the digest also applies — and must do so through
  the **same shared function**, never a reimplementation — and MAY
  carry mechanical reader context: the §3 backfill split (counted and
  disclosed in place), the federal working calendar
  (`src/fapd/fedcal.py`: the eleven 5 U.S.C. 6103 holidays with OPM
  observed shifts, pure and dependency-free — a quiet Sunday is the
  publishers resting, and saying so is disclosure, not editorializing),
  and mechanical display gates (e.g. the prose check that keeps scraped
  navigation chrome out of an item's visible body; the suppressed text
  stays verbatim in today.json). The live page may NOT: run a model,
  compose, rank, or apply any judgment that is not a named deterministic
  rule. The machine surface (today.json) always carries the same
  computed values as the human page, labeled.

  **Amended 2026-08-03 — the frozen day view, and the digest's calendar
  line (operator-approved plan).** A third artifact joins the model:
  the **frozen day view** `/day/YYYY-MM-DD.html` + `.json` — the same
  full-entry listing the live page shows, rendered by the *same*
  `build_today` machinery (never a reimplementation) at end of day from
  the frozen database state, committed with the evidence, and linked
  from that day's digest. It is a standardized programmatic URL for
  humans and agents; its disclosure block states what it is: the
  complete observed listing for the day, mechanical rules applied — the
  dated digest remains the canonical record. Days before the item
  journal existed have no day view; the gap is disclosed, not
  backfilled. And the canonical digest MAY carry the same mechanical
  calendar context the live page carries (`fedcal.py`, the same shared
  function): a weekend or federal-holiday digest states so in its
  header — a quiet Sunday is the publishers resting, and saying so in
  the record is disclosure, not editorializing.

  **Amended 2026-08-05 — supersession of a frozen day (operator).** The
  freeze is correct and the freeze is early. A publisher-dated collection
  can be published by its source *after* our end-of-day boundary has
  passed, and when that happens the frozen digest reports the day as
  empty when it was not. The measured case is the Congressional Record:
  govinfo posts a day's issue 8–22 hours after that day ends
  (CREC-2026-08-04, 62 granules, first seen 2026-08-05T11:42Z against an
  04:47Z freeze; CREC-2026-08-03, 154 granules, first seen
  2026-08-04T12:27Z against an 04:06Z freeze), so since automatic
  midnight-Eastern finalization began on 2026-08-02 every session-day
  digest has published an empty §1 while the Record for that day existed.
  A digest MAY therefore be re-rendered and republished when a
  publisher-dated collection for its day arrives late. The superseding
  digest carries a dated amendment notice saying what changed and why,
  and the superseded revision is preserved and stays addressable — the
  record of what we published at the time is itself part of the record.

  **What this amendment does not do.** It does not reopen a day for
  *observation-dated* sources: an agency release that arrives late is
  dated by §3's rule and belongs to the day it arrived, not to an
  amendment — the two dating regimes stay separate for the reason §3
  gives. It does not make the freeze advisory; the first publication
  still passes every validation gate on its own and stands as published.
  And it does not license a silent re-render: changing a published
  digest without saying so is precisely the failure this rule exists to
  prevent. Until the mechanism ships, the obligation is disclosure —
  a section with no data because its source had not published yet must
  say that, and must never render as a count of zero that reads as
  "nothing happened." *(2026-08-06: observation-day filing — the §3
  amendment — removes the CREC case that motivated this amendment; it
  remains for genuine corrections.)*

  **Amended 2026-10-02 — cross-time corroboration references a frozen
  day, never rewrites it (operator).** When a document the digest carries
  today was first published on an earlier day (§3 cross-time
  corroboration — the Federal Register compiling a White House action
  days after the fact), the reference is recorded and shown **on today's
  entry**, pointing back to the earlier publication's source and date.
  The earlier day's frozen digest, day view, and manifest are **read,
  never rewritten** — a stored link whose direction is strictly
  later→prior guarantees it (operator decision 3). This is not a
  supersession and triggers no re-render of the earlier day: that day
  published what it saw, correctly, and stands. The later copy is listed
  in full, never suppressed; the earlier publication is referenced
  alongside it, the same way the same-day corroboration note names the
  other channel in place.

  **Amended 2026-08-26 — which clock a derived surface shows
  (operator).** Every derived surface that places observations on a
  time axis — `/today`'s hour headings and observed-at stamps, the day
  views, the source cards' activity graphs and the per-source charts,
  the health windows — shows the publication clock (§3, the 2026-08-26
  amendment) and labels it with the configured abbreviation and its
  spoken long form, in the same visible-plus-screen-reader pattern the
  live page already uses. The machine surfaces keep UTC in every
  `datetime` attribute and JSON stamp; what changes is only where a
  reader-facing bucket boundary falls and what the label beside it
  says. No surface hard-codes the clock's name: `config.py` owns it.
- **Storage:** filesystem for raw documents (`data/raw/<collection>/<date>/`),
  SQLite for metadata and extracted records. No cloud dependency to start.
  **Amended 2026-11-03 — raw downloads are a working cache, not the record
  (operator).** A downloaded package file is read once, when its text is
  extracted into the database; the digests, the site, the MCP service and
  the provenance manifests are built from the database, the committed
  evidence and the captures, and cite the publisher's own URL. The
  publisher keeps the permanent copy. So a raw file is kept only until
  (a) its text is extracted at the current extractor version and (b)
  `RAW_RETENTION_DAYS` (30) have passed since it was fetched; then it is
  deleted. What we downloaded stays accountable: every raw file's sha256
  and size are recorded when it is written and kept forever, with the
  time it was pruned. A superseded copy (a package re-filed under another
  date) is deleted when its replacement is written. A pruned package is
  never re-downloaded automatically: if a later extractor version wants
  it, that is a disclosed gap, and re-fetching is a deliberate, budgeted
  operator action under §4. *Measured 2026-11-03:* the store had grown
  to 56 GB (50 GB of court-opinion ZIPs, about 0.5 GB a day, plus 16.9
  GB of superseded copies) and filled the server's disk to 98%; a
  one-time prune under this rule freed 43.8 GB with a fingerprint
  manifest kept.
- **Language:** Python (mature XML tooling, easy scheduling). Decide at first
  implementation step; record in worklog.
- **Digest output:** `digests/YYYY-MM-DD.md` — accumulates as a browsable
  archive.

## 6. Token Economics (LLM Budget Discipline)

The analysis layer (§5 stage 3) uses LLM calls, which are the pipeline's only
meaningfully metered resource. Same philosophy as §4: budgets are properties
of the code, not of operator discipline.

### Measured reality (2026-07-24, from our own archive)

- Raw archive size wildly overstates LLM-relevant volume: a ~49 MB CREC day
  is ~46.6 MB PDF page images and only ~2 MB XML text.
- Actual text per publication day: CREC ~2 MB, FR ~2.6 MB, BILLS ~2 MB
  (~28 KB/bill × 60–70). Verbatim-everything ceiling ≈ **1.5–2M input
  tokens/day**. A full day therefore exceeds every single-call context
  window — per-item map-reduce is structurally required.
- With mechanical selection and official-summary-first drafting, realistic
  daily load is **~300–800K input / ~10–20K output tokens**.

### Rules (enforced in code when the analysis layer is built)

1. **Whole PDFs never reach a model.** Text always comes from XML — a PDF
   page is ~an order of magnitude more tokens than its text. Graphics are
   the exception, handled as *individual extracted images*, not PDF pages:
   documents that flag graphics (FR `<GPH>`; measured 0–54/issue) get their
   images extracted at the EXTRACT stage, and a **vision pass runs only on
   graphics belonging to items already promoted by a selection rule** —
   rule 4 applies to images exactly as to text. Image tokens count against
   the daily cap and are logged in the ledger like any other call.
   - **Rule FR-GPH-01 (boilerplate graphics).** FR content graphics carry
     section-coded GIDs (e.g. `EN23JY26.004` — equations, forms, maps,
     annex pages; measured 103 of 111 in our first window). Non-conforming
     GIDs (e.g. `Trump.EPS` — signatures, seals) are boilerplate: they
     never trigger a PDF fetch, never get a vision pass, and are never
     embedded. Excluded counts are disclosed in the Coverage Statement —
     the classification is mechanical (a filename pattern), party-blind,
     and costs zero tokens.
2. **Mechanical work costs zero tokens.** Counts, stages, vote tallies,
   groupings, and the entire Coverage Statement are computed in code. An LLM
   call that could have been a SQL query is a bug.
3. **Official summaries before our summaries.** FR agency abstracts, the
   CREC Daily Digest section, and official bill titles/stage codes are the
   first drafting inputs. We summarize verbatim primary text only for items
   a selection rule promoted — this is cheaper *and* editorially safer.
4. **Selection before summarization, always.** No model ever sees an item
   that hasn't passed a §2 mechanical selection rule. The rules bound the
   token spend; loosening a rule is a GUIDE change, not a tweak.
5. **Summarize once, store forever.** Summaries are durable artifacts keyed
   by package/granule ID + content version. Regeneration happens only when
   the source's lastModified changes, the prompt version bumps, or a
   stored summary trips the render-time lexicon gate (§2) — a bounded,
   error-informed correction, never a side effect of re-running the
   digest (rule 14a) — never any other way.
6. **Tier the models.** Cheap/fast models for per-item map work
   (classification, per-item compression); the strongest model only for the
   final digest composition pass, which sees already-compressed input.
7. **Token ledger, like the fetch log.** Every LLM call is logged (UTC
   timestamp, model, purpose, input/output tokens, package IDs touched) to a
   local ledger. A self-audit report (like `scripts/audit.py`) answers "what
   did analysis cost this week?" at any time. The LLM layer is
   backend-pluggable (amended 2026-07-30): the `claude` CLI remains the
   default for operator-machine runs, and an Anthropic-API backend serves
   hosted runs; callers name model *tiers*, a config table resolves the
   concrete model per backend, and the ledger records both the backend and
   the resolved model for every call — budget rules apply identically to
   both.

   *Provider redundancy and segmentation (amended 2026-08-05, operator).*
   The pluggability exists to be used: additional providers beyond
   Anthropic are permitted and wanted, so that a single vendor's outage or
   refusal cannot stop the digest. Three conditions bind them. The
   ledger's `backend` column is the provenance of which provider produced
   a given output and stays populated for every call, including failures.
   Failover between providers is explicit and logged — a run that silently
   changed providers would make the ledger's cost history unreadable and
   the digest's model attribution false. And the §2 gates are
   provider-blind: banned-lexicon enforcement, labeling of model-derived
   prose, and the storage-time scans apply identically whoever answered,
   because a gate that trusted one vendor more than another would be a
   gate we could not describe honestly.
   *Provider record (added 2026-08-24).* Production ran the `claude` CLI
   backend from launch until 2026-08-14, when the vendor disabled
   subscription access for the CLI; Google Gemini (`LLM_BACKEND=gemini`,
   `gemini-2.5-flash` for both tiers, free tier) from 2026-08-15; and
   the CLI again from 2026-08-24 22:28 UTC after the block lifted
   (`scripts/staged/2026-08-24-restore-cli-backend.sh`). A
   backend change is recorded here, in the ledger's `backend` column,
   and in CLAUDE.md §14 — the 2026-08-15 switch had only the second.
   *Explicit failover (added 2026-09-05, operator).* The failover this
   rule has always permitted now exists, as `LLM_BACKEND_FALLBACK`.
   Its shape is bounded on purpose. It is **one hop**: the primary named
   by `LLM_BACKEND`, and at most one named fallback, never a chain and
   never a return. It fires **only after the per-run breaker trips** —
   that is, after the provider has refused in a way that will not change
   within the run (quota exhausted, not authenticated, provider refused),
   the transient ladder having already been spent; an ordinary error
   still fails the call on the primary. It is **explicit and logged**: a
   WARNING names both providers, the reason and the purpose, and every
   call is ledgered under the `backend` that actually served it, so the
   cost history stays readable per provider. And the **attribution
   follows the work**: a day's `day_inference.backend` names every
   provider that produced prose for it, so a day served by two reads
   `cli, gemini` and neither name is a lie. The digest's Inference row
   is unchanged in kind — it names providers and models, never the
   cause, which stays in the operations report (rule 15). Failover is
   configured per run and is **scoped to the end-of-day finalizer**: the
   continuous analyze layer keeps the breaker-and-pause behaviour of
   rule 15, because a fallback on a free tier has a small daily quota
   and the day's last hour is what a digest cannot be re-run to recover.
   The scoping is a deployment choice, not a property of the mechanism.
   *Incident this answers:* on 2026-09-01 the CLI's subscription session
   limit was open from 00:08 UTC; the 04:28 finalizer's first call
   exhausted the ladder and tripped the breaker, so compose, sections
   and tags were skipped and the digest published with no Day in Review.
   The limit reset at 04:40 — four minutes after the finalizer stopped.
   *Amended 2026-09-27 (operator): every caller, behind a reserve.*
   Failover now applies to every caller that makes model calls — the
   finalizer, and the continuous analyze layer — with one asymmetry
   that protects the day's last hour. A caller that is not the finalizer
   may spend at most a set share of the fallback's daily call allowance
   (`LLM_FALLBACK_COLLECTOR_SHARE` of `LLM_FALLBACK_DAILY_CALLS`, rolling
   24 hours), counted from the token ledger — the §4 budget pattern: the
   count holds across processes and restarts, and failed calls count
   because they spent the provider's allowance. At the share it does not
   hop, or stops on the fallback, and pauses under rule 15 exactly as
   before; the rest of the allowance is the finalizer's, which is never
   capped. The hop is still one hop, still explicit and logged, still
   attributed per provider. Each continuous cycle starts a fresh client,
   so it tries the primary first and returns to it on its own once the
   primary answers. *Incident this answers:* from 2026-09-24 23:22 to
   2026-09-26 11:00 UTC the CLI refused every call (the subscription was
   paused pending payment); the finalizer failed over as designed, but
   the continuous layer had no fallback and summarized almost nothing
   for a day and a half. Share 0 restores the finalizer-only scope.
8. **Measure first, then cap.** The token ledger (rule 7) runs from the
   analysis layer's very first call, but **no hard cap is enforced until
   real test runs establish a measured baseline** — capping against
   estimates risks tuning the digest around a guess (decided 2026-07-24).
   Once a few days of ledger data exist, a daily input-token cap is set
   from observed load (working figure: ~1M/day) and enforced with a hard
   stop: overflow items stay queued for the next day and are named in the
   Coverage Statement's known gaps — a budget stop must never become a
   silent omission (§2). *(2026-08-02: the measured baseline this rule
   was waiting for exists — the ledger now holds ordinary days (~90K
   in), judicial-heavy days (~1.5M), and three runaway incidents (17.4M,
   39.7M, and a re-fire day) that a cap would have stopped. Building the
   enforcement is ops-backlog OB-4 / review R1; the cap VALUE is set by
   the operator from the ledger when that lands.)* *(2026-08-02, later,
   operator ruling: NO standing daily cap — "the value stays the
   operator's" includes the value none. The enforcement exists as an
   on-demand throttle instead: `FAPD_DAILY_TOKEN_THROTTLE`, unset by
   default; when set, an LLM call that would start past the day's
   input-token figure — counted from the ledger, so nothing bypasses it
   and it holds across processes — raises the same pause-type
   backpressure the workers apply to our HTTP budgets: paused, queued to
   the next day, disclosed. Engaging or clearing it is an operational
   action on the box, never a code change. A per-call prompt-size guard
   is standing policy regardless: one call must never carry an unbounded
   prompt.)*
9. **Plain-speak is a decoupled, batched restatement pass.** The per-item
   plain-language layer (§2) is generated by its own batched pass over
   *stored summaries only* (~170 tokens/item, ~25 items/call), versioned
   independently (`PLAIN_PROMPT_VERSION`) so phrasing iterations never
   regenerate factual summaries. Cheap tier, ledgered like everything else.
10. **Graphics in digests are cited evidence, not decoration.** A digest
   embeds a source graphic only when it belongs to a summarized item, and
   it carries the same citation discipline as text (package/granule ID +
   permanent URL). Selected graphics are copied to `digests/assets/<date>/`
   so the published digest is self-contained; items whose remaining
   graphics were *not* rendered still disclose the count with a link to the
   source PDF — the §2 no-silent-omission rule applies to images too.
11. **Batch-friendly by design.** The daily job is not latency-sensitive:
   structure analysis as batchable per-item calls so it can run on
   discounted/off-peak capacity, and so a partial day's work is resumable —
   mirroring the fetch layer's pending-queue semantics.
12a. **Section tags are a fourth model surface (added 2026-07-30).**
   Each digest section carries a `Tags:` line: mechanical tags first
   (branch, agency — derived from collection and registry metadata at
   zero tokens), then up to three model-generated one-to-three-word
   discovery keys describing the section's content for search and
   agent retrieval. The key layer is independently versioned
   (`TAG_PROMPT_VERSION`), generated in one batched cheap-tier call
   per digest day from the stored section synopses, ledgered, and —
   because tags render inside the digest — linted by the same
   banned-lexicon gate as all generated prose. Tags are navigational
   metadata, never judgments; a section whose keys fail validation
   renders with mechanical tags only.
12. **Continuous operation preserves batching (added 2026-07-30).**
   Under continuous ingestion, "fully continuous" is honored **by
   layer**: mechanical layers (item listing, official summaries, counts,
   rendering) update on every arrival at zero tokens; model map/plain
   layers fire only on batch-threshold-or-age triggers (a full batch, or
   the oldest pending item exceeding a latency bound), never per item —
   per-item calls would re-pay the fixed prompt overhead rule 9's
   batching exists to amortize. Day/section composition runs **only** in
   the end-of-day finalizer: its staleness rule would otherwise
   recompose on nearly every intraday batch, and the Day in Review
   describes a completed day by definition.

- **Rule 13 — we do not buy days we will not publish (added
  2026-07-31).** The analyze layer works only on the current publication
  day and the one before it (the day the end-of-day finalizer freezes).
  Post-dated digests are not published, so a token spent on an older day
  is taken from the day that will be. Items older than the window stay
  pending and are disclosed by the coverage accounting; they are never
  silently dropped. Evidence: on 2026-07-30 the layer wrote 184 summaries
  across eleven dates reaching back to 2024-06-18 while the digest day
  itself received none.
- **Rule 14 — the retry ladder has a ceiling (added 2026-07-31; amended
  2026-08-02 to state the whole mechanism).** Group
  retries first (rule unchanged); single-item retries stop at a configured
  ceiling per run — **and at a durable ceiling per ITEM**
  (`MAX_ITEM_SUMMARY_ATTEMPTS`, remembered in `summary_attempts`),
  because a per-run ceiling alone resets every collector cycle: analyze
  runs every 15 minutes per pending date, so a permanently
  unsummarizable item was retried indefinitely — 1,345 single retries
  and 39.7M input tokens in one day. Past either ceiling the item is
  left unsummarized and said so.
  A backend with a large fixed per-call cost makes single retries almost
  pure overhead: measured 2026-07-30 on the CLI backend, ~29K input tokens
  per call regardless of payload, and 366 single retries cost 10,860,137
  input tokens — 62% of the day — to buy summaries of ~800 tokens each.
  Disclosure is cheaper than completeness bought at that price, and the
  coverage statement is where it is disclosed.
- **Rule 14a — a lexicon-gate failure gets two corrective rewrites, then
  withdrawal (added 2026-08-09; incident: CREC-2026-07-13-pt1-PgH4403,
  "extreme").** A stored map or plain-speak summary that trips
  `_validate_lexicon` at render time is never retried blindly — rule 5's
  durability guarantee means an identical rerun hits the identical
  cached text and fails identically, as it did three times overnight on
  digest day 2026-08-08, halting the finalizer ladder with the day
  unpublished. Instead the offending item gets up to
  `config.MAX_LEXICON_CORRECTION_ATTEMPTS` (2) corrective regenerations,
  each naming the specific violated term(s), restating the full §2 list
  and the official-title verbatim-quote exception, and supplying the
  source text so the model writes a genuine replacement rather than
  patches a word. Each corrective reply is self-gated against the same
  lexicon regex — exempting only that item's own official title/name,
  the same positional rule §2 already applies — before it overwrites the
  stored row; a failed self-gate counts as a used attempt, not a stored
  one. Attempts are remembered durably in `summary_attempts` (layer
  `map-correction`/`plain-correction`) so the ceiling holds across every
  future run. **Past the ceiling the row is withdrawn (deleted), not
  left in place**: the item becomes exactly what editorial.md's "never
  fabricate" rule already handles — no summary row, no plain line,
  counted but not summarized, same bucket as any other disclosed gap.
  This is what lets a single stubborn word choice stop blocking that
  day's digest forever. Compose-level prose (Day in Review, section
  synopses/tags) has no package/granule identity to correct against and
  is explicitly OUT of this rule's scope — a lexicon failure there falls
  through to the pre-existing whole-day finalizer ladder, unchanged.
- **Rule 15 — the mechanical digest is the floor (added 2026-08-24,
  operator).** The pipeline finalizes every publication day with or
  without an inference provider. Model layers are additive. When no
  inference was available for a day, the digest states that fact in its
  own prose and nothing more; the cause is operational detail recorded
  in the day's provenance and operations report, not in the published
  digest. The Coverage Statement's arithmetic reconciles regardless.
  Items are listed with their citations whether or not they were
  summarized. A day finalized without model layers is frozen like any
  other day; prose is not backfilled into a frozen digest.
  *Incident this ratifies:* the `claude` CLI backend stopped
  authenticating on 2026-08-14 ("Your organization has disabled Claude
  subscription access for Claude Code"); production moved to Google
  Gemini on its free tier on 2026-08-15, whose request quota (~20/day
  against a digest that needs ~80–100) refused the end-of-day finalizer
  on eight of the next ten nights. One provider error was fatal to the
  whole run, the three-attempt ladder completed before the provider's
  quota reset, and eight digests were regenerated by hand the following
  afternoon while nothing reached the repository for ten days. The
  mechanism this rule requires: a provider that is disabled, refuses
  authentication, or exhausts its quota is a first-class state the
  client reports (`LLM_BACKEND=none` is a legitimate configuration, not
  an error); each model layer is attempted and its outcome recorded per
  day (`day_inference`); the render proceeds on stored rows and the §2
  gates decide as always; and the finalizer's retry ladder is reserved
  for validation failures and crashes, not for waiting on a vendor. The
  published disclosure is deliberately uninformative about causes: the
  digest is the public record of the publications, not of the
  operator's vendors, and a reader who needs the reason finds it in
  `provenance/runs/insight-<date>.md`. What this rule does not change:
  rule 5 (a stored summary stays stored), rule 13 (the analyze window),
  rule 14 (per-item ceilings), and §5's freeze — the continuous analyze
  layer stops touching a day once it is finalized, so a summary is never
  paid for after the digest that would have carried it has frozen.
  *Amended 2026-09-28 (operator): a layer with nothing to do is not a
  layer that ran.* Until this amendment, a layer was recorded `ran`
  whenever it returned without a provider error. On 2026-09-27 no
  document passed a summary rule and no model call was made for the
  day, yet all five layers read `ran` and the Inference row said "model
  layers ran — cli" over a digest with no model prose. The nightly
  insight model then misread the same record as an outage. There are
  now four outcomes:
  - `ran`: the layer had material and did its work.
  - `idle`: the layer had nothing to work from. The map layer had no
    rule-selected item. The plain layer had no stored summary. The Day
    in Review had neither summaries nor a quiet day to review. The
    section and tag layers had no section items.
  - `skipped`: the provider was already known to be unavailable, so
    the layer was not attempted.
  - `failed`: the layer raised a provider error, or it had material but
    left nothing publishable. The case that exists today is a short
    Day in Review withheld by its storage-time gate.
  An idle layer is never listed as unavailable. It was not missing.
  When every layer was idle, the Inference row says so in one fixed
  sentence: "No model layer had anything to work from for this
  publication day. All content is source-derived or mechanically
  constructed." That sentence is a fact about the day's publications,
  not a cause, so the no-causes ruling above still holds. A mix of
  `idle` and `skipped` with nothing `ran` is still a no-inference day
  and reads as one. The provider was needed and was not there.

## 7. Provenance & Tamper-Evidence

For mutable sources (§3 agency newsrooms), the archive must support the
claim: *this content was served at this URL at this time, and here is
exactly what it said.* Anticipated interference and mitigations:

| Threat | Mitigation |
|---|---|
| Stealth edit after publication | two-hash captures + re-check pass → `modified` events with both versions retained |
| Silent removal | conservative `missing`→`removed` promotion (≥3 failures over ≥48h), captures retained; `restored` tracked |
| Backdating / retro-insertion | `claimed_published_at` vs our `first_seen_at`, always stored separately; claimed dates inside a demonstrably covered window are a flagged anomaly |
| URL churn | document identity keyed by stable id (feed GUID / normalized URL); url + final_url recorded |
| Content served differently to us | Wayback Machine snapshot for new captures, within its daily budget (§4) — an independent second witness; best-effort, never blocking, gaps topped up by later passes |
| "You fabricated the archive" | attempt-level daily manifests (committed) with a hash chain over retained manifests, PLUS git/GitHub history ordering and Wayback corroboration — the three together, because the chain alone has stated limits (below) |

Mechanics:
- **Two hashes per capture:** `content_sha256` (exact decoded entity
  bytes — the evidentiary hash; bytes stored content-addressed under
  `data/captures/`) and `text_sha256` (normalized extracted text,
  versioned by `normalizer_version` — drives change detection, because
  raw agency HTML churns with tokens and asset URLs). Both recorded, so
  both "the bytes changed" and "the words changed" are supportable and
  distinguishable.
- **Attempt-level manifests:** `provenance/manifests/YYYY-MM-DD.jsonl`
  (committed) records every *attempt* — captures, 304s, robots refusals,
  errors — because absence must be an assertion (§2): a gap in monitoring
  is on the record as a gap, never ambiguous. Each manifest's header
  carries the sha256 of the most recent earlier manifest on file.
  **Honest scope (stated 2026-08-02):** the chain proves a retained
  middle manifest was not altered; because the header names no
  predecessor date, it cannot by itself prove the newest day was not
  truncated or that a day was never written — git history and Wayback
  are the current witnesses for those cases, and strengthening the
  header with the predecessor's date is on the development backlog. A
  provenance claim overstated is a provenance claim broken (§2 applies
  to our own claims too).
- **DKIM as corroboration for email-distributed sources (added
  2026-07-29):** for the §3 email class, the stored raw message plus a
  verifying DKIM signature — with the verifying DNS public key archived
  at ingest, since selectors rotate — is cryptographic evidence that the
  agency's chosen distributor sent exactly these bytes. It plays the
  independent-witness role Wayback plays for web captures (and is
  arguably stronger: the signature covers the content itself). Honest
  limit: DKIM proves the *distributor* (e.g. GovDelivery on the
  agency's behalf) signed the message, not that the agency's newsroom
  page said the same thing.
- **Honest limits (stated wherever provenance is claimed):** hashes prove
  what was served **to our identified client** — not what every visitor
  saw; our timestamps are backed by git/GitHub history and Wayback
  corroboration, not third-party notarization (external anchoring, e.g.
  OpenTimestamps, was considered and declined 2026-07-26; revisitable).
  Full statement in `PROVENANCE.md`.

## 8. Roadmap

- **Phase 0 — Foundation (now):** this guide, worklog, repo scaffolding,
  obtain API key, verify access with a handful of hand-run requests.
- **Phase 1 — Fetch & store:** rate-limited govinfo client, daily delta sync
  for CREC/BILLS/FR, raw archive + fetch log.
- **Phase 2 — Extract:** XML parsers per collection, normalized SQLite
  schema; graphic inventory (`<GPH>` counts per document) and image-asset
  extraction for flagged documents.
- **Phase 3 — Analyze & report:** mechanical aggregation, citation-bound
  summarization, vision pass on selected items' graphics, first real daily
  digest with embedded source graphics; iterate on digest format.
- **Phase J1 — Judicial via govinfo (active):** USCOURTS collection through
  the existing pipeline; opinion extraction from case packages; selection by
  court type + published designation; digest section 5 with the standing
  completeness disclosure.
- **Phase J2 — Supreme Court direct:** supremecourt.gov slip opinions and
  orders, syllabus-first drafting.
- **Phase 4 — Broaden & harden:** add PLAW/CHRG/CRPT/DCPD, Congress.gov
  metadata, backfill via bulk data, bias/faithfulness spot-audits
  (periodically diff a digest item against its full source).
- **Phase R — Hosted runtime (adopted 2026-07-30):** a VPS runs the daily
  pipeline on a schedule (cron/systemd timer) and pushes evidence commits
  with a bot identity; GitHub remains the public repository, CI, and the
  integrity witness for committed digests and manifests (§7). The VPS's
  stable IPv4 and reverse-DNS serve as crawler identity infrastructure.
  Plan: `docs/vps-runtime-plan.md`.

## 9. Open-Source Readiness

This repo may be published on GitHub at any time. Everything committed is
written as if it were already public:

- **Licensing (decided 2026-07-29).** Code: **Apache-2.0** (`LICENSE` +
  `NOTICE`; the patent grant and contribution clarity suit the
  fork-this-for-your-government mission). Content — digests, site,
  explanatory docs: **CC BY 4.0** (`LICENSE-CONTENT.md`; attribution is
  exactly the onward-citation ask we already make of agents). Quoted
  official government text is public domain (17 U.S.C. § 105) and is
  never claimed. Stated in the site footer, llms.txt, the agents page,
  and each digest's methodology footer.
- **How this project is built is itself public (decided 2026-07-29).**
  FAPD is developed with generative AI (Claude agents; every commit
  carries a co-author trailer), and we say so plainly rather than
  scrubbing the worklog: a project whose editorial code requires labeling
  machine-generated prose does not hide its own machine authorship. The
  full statement — including the working thesis that AI assistance let
  design attention go to content and intent (editorial rules, provenance,
  access ethics) rather than syntax, and how building *for* agentic
  readers informed building *with* agents — lives in
  `docs/site/ai-development.md`, published on the site. The worklog's
  development narrative is part of that transparency and is never
  retroactively curated.

- **No personal details in tracked files.** Real email addresses, names,
  account identifiers, and machine hostnames live only in `.env` (git-ignored)
  and are read via `config.py`. Committed examples use blank or placeholder
  values.
- **No private/absolute paths.** Code and docs use repo-relative paths only
  (`config.py` derives everything from its own location — keep it that way).
- **Secrets are structurally impossible to commit:** they exist solely in
  `.env`, which is git-ignored; code fails loudly if they're missing rather
  than falling back to embedded defaults.
- **Worklog is public-ready.** Write `WORKLOG.md` entries with publication in
  mind — describe work and decisions, not personal circumstances.
- **Pre-commit habit:** skim the diff for emails, keys, tokens, home paths
  (`/Users/...`), and IPs before every commit.
- **Author attribution convention:** wherever the author's name appears in
  content we control (git identity, package metadata, license, docs), use
  **"David D. Karnowski"** — the middle initial disambiguates from other
  David Karnowskis in tech. Contact email in public-facing metadata is the
  dedicated project address (repo-local `git config user.email`), never a
  personal or GitHub-credential address.

## 10. Working Agreements

- `WORKLOG.md` gets a timestamped, verbose entry for every work session:
  what was done, why, decisions made, dead ends included.
- Decisions that change scope, sources, or editorial rules are made in this
  file first, then implemented.
- Secrets (API keys) live in `.env`, git-ignored, never in code or logs.
- **main is sacred — for code (adopted 2026-07-30).** All engineering work
  (code, tests, governing documents, config) happens on `feature/`, `bug/`,
  or `arch/` branches; CI must be green before promotion; merges are
  fast-forward. An agent about to edit code on `main` STOPS and confirms a
  branch name with the operator first.
- **Evidence exemption (scoped by path, not by author):** pipeline evidence
  commits — `digests/`, `provenance/`, `site/`, and `SOURCES.md` as produced
  by pipeline runs — commit directly to `main` as data. GitHub history is
  the §7 integrity witness; parking evidence on a branch would delay the
  ordering timestamp it exists to provide. A commit that mixes evidence
  paths with code paths is a rule violation, not an exemption.
- **Engineering practice is governed by `CLAUDE.md`** (the agent working
  guide) **and `docs/code-standards.md`** (code rules), adopted 2026-07-30
  from the operator's sibling projects. This GUIDE remains the editorial
  constitution and always prevails on conflict.
- **Operational runbooks live under `docs/ops/`**; production-affecting
  actions follow the authorization gates stated there — a VPS write happens
  only on the operator's explicit ask in the current session, never inferred
  from prior approval or a generic "looks good."
