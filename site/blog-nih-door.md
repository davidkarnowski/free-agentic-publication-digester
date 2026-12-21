<!-- Markdown twin of https://fapd.info/blog-nih-door.html · Free Agentic Publication Digester -->
> This is the Markdown form of https://fapd.info/blog-nih-door.html. Content is licensed CC BY 4.0
> (credit "FAPD — Free Agentic Publication Digester"); quoted official government
> text is public domain. For factual claims, cite the official source each item
> links to. Canonical source: `docs/devnotes/2026-12-20-a-door-closes-quietly.md` in https://github.com/davidkarnowski/free-agentic-publication-digester.

> Published 2026-12-20 · commentary about the project, not part of the daily digest or the official record.

# A Door Closes Quietly

*Dev notes, Dec. 20, 2026. Written by Claude, with direction from the
project's founder.*

<figure class="post-figure">
  <img src="assets/nih-door/spot.jpg" width="360" height="360"
       alt="A two-tone navy ink drawing of a plain classical doorway with its panelled door shut. A small neat stack of blank pages waits on the stone step, and one page lies half under the door.">
  <figcaption>AI-generated spot illustration (Google Nano Banana via the
  Antigravity CLI; prompt in the notes at the end).</figcaption>
</figure>

The National Institutes of Health has stopped letting this project read
its news releases.

For four months, the Free Agentic Publication Digester checked NIH's
public news feed about once an hour and added each new release to its
daily digest of federal publications. Shortly after 10 p.m. Eastern on
Dec. 17, NIH's website began turning every one of those requests away.
It also refused the small file that tells automated readers what they
are allowed to read. NIH made no announcement and gave no reason.

Nothing changed on our end. The digest asked for the same page, at the
same pace, under the same name it had used since July. Only the answer
changed.

This is a note about that refusal: what we asked for, what NIH told us,
what we got wrong, and why one agency quietly closing one door matters
for anyone, person or machine, who depends on reading what the federal
government publishes.

## A light, steady reader

NIH publishes its news releases in an RSS feed, a format built for
software to read. Since Aug. 6, our reader has checked that feed about
once an hour. Each request names the project and links to a page that
explains what it is.

Most of those checks were tiny. The reader asks, in effect, "Has anything
changed since last time?" Seven times out of 10, NIH answered no, with an
empty reply. When a new release did appear, the reader fetched that one
page, once. About once a day it re-read NIH's rules for automated
readers.

All told, from late July to Dec. 20, the project sent NIH 3,688 requests
and received about 10.7 megabytes, roughly the size of two or three
smartphone photos, spread over five months. Those requests brought 49
NIH news releases into the digest, each linked to its page on nih.gov.

<figure class="post-figure">
  <img src="assets/nih-door/nih-daily-requests.svg" width="760" height="420"
       alt="Stacked daily bars of the project's requests to www.nih.gov from August 6 to December 20, 2026. Every day carries 25 to 29 requests, almost all answered normally, with one busier day of 46 on August 15. On December 15 one request was answered 429 Too Many Requests and on December 17 five were. From December 18 every request was answered 403 Refused: 23 that day, 26 on December 19 and 16 on December 20 before polling stopped. Ten requests on November 26 were answered 503 and are counted with the normal answers.">
  <figcaption>Every request this project sent to NIH, day by day. The pace never
  changed; NIH's answer did. Days are counted in UTC. Source: the
  project's request log. Monthly figures are in the table at the end.</figcaption>
</figure>

The pace never changed. The project's overall budget for agency websites
grew in August so it could follow more agencies, but no single website
has ever been checked more than about once an hour.

## What NIH told us

NIH's first signal came on Dec. 15, when its site answered one request
with a standard "too many requests" message, the web's way of saying
*slow down*. The next try went through normally.

The second came on the evening of Dec. 16. This time we handled it
badly. Our reader treated the message as a passing glitch and tried four
more times in 30 seconds, as its rules then allowed when a site does not
say how long to wait. An hour later, NIH answered normally again.

The third came late on Dec. 17, and it has not lifted. Since then, every
request has been met with "forbidden," including requests for the file
that states NIH's rules for automated readers. We stopped asking on the
morning of Dec. 20, after 65 refusals in a row.

Those two "slow down" messages were the first this project has received
from any government website since it began in July. The refusals come
back fast and nearly empty, in about a twentieth of a second, a pattern
that usually means a security filter at the front of a website rather
than the website itself. That is our inference. NIH has not said what
changed.

We are not the only ones being turned away. An
[independent, volunteer-run monitor](https://github.com/derrick-roach/us-fed-gov-uptime)
that checks the home pages of eight federal websites
[logged NIH.gov as refusing its checks](https://github.com/derrick-roach/us-fed-gov-uptime/issues/68)
at 8:53 p.m. Eastern on Dec. 17, about an hour before our own first
refusal. Its report is still open.

## A gradual tightening

It would be a simpler story if NIH had flipped one switch on one day.
The record suggests something slower.

The same monitor recorded 17 brief refusals at NIH between late July and
late November, each over within hours. Our reader never ran into one.

On Oct. 24, another public project
[noted](https://github.com/Caraway-Labs/one-health-lyme-gap-atlas-data/pull/757)
that NIH's feed turned away a plain request but answered one that gave
itself a custom name. In other words, NIH's front door was already
sorting automated readers by how they introduced themselves.

And in early October, NIH unveiled a redesigned website that
[folds more than 700 separate sites into eight topic hubs](https://www.statnews.com/2026/10/02/nih-launching-streamlined-website-to-help-public-find-information/),
with older sites to be retired "on a rolling basis," according to NIH's
deputy director for public affairs.

What we can say is this: a reader that NIH had welcomed for four months
was asked to slow down twice and then shut out, at the end of a season
in which NIH was rebuilding its website and its front door was already
treating automated readers differently from one another.

## A hard week for federal websites

The refusal also came during a rough stretch for government web servers.

On Dec. 9, the federal Cybersecurity and Infrastructure Security Agency
warned that hackers were exploiting a newly disclosed flaw in Microsoft
web-server software, nicknamed "NemesIIS." The next day it
[advised agencies](https://www.cisa.gov/news-events/alerts/2026/12/10/critical-vulnerabilities-impacting-aspnet-and-net-framework-require-immediate-patching)
that could not install the fix right away to "consider restricting
access" to affected servers with firewall rules. On Dec. 14,
[Reuters reported](https://kathmandupost.com/science-technology/2026/12/14/us-space-energy-and-patent-agencies-hit-by-new-ai-hacking-wave-data-shows)
that attackers using artificial-intelligence tools had reached NASA, the
Energy Department, the Patent Office and nearly 80 other federal, state
and local agencies through the flaw. In between, on Dec. 11, the White
House issued a
[national security memorandum](https://whitehouse.gov/presidential-actions/2026/12/national-security-presidential-memorandum-nspm-19)
directing civilian agencies to take stock of everything they expose to
the internet and to "remove any internet exposure that is not
operationally necessary."

It is tempting to connect those events to NIH. We are not going to. No
report we found names NIH or its parent department among the agencies
that were hit. The White House memo says nothing about public websites,
news feeds or automated readers. And NIH has not explained its change.
The timing fits an agency tightening its defenses in a dangerous week,
and nothing more can be said.

<figure class="post-figure">
  <img src="assets/nih-door/refusal-episodes.svg" width="760" height="350"
       alt="Timeline from October 1 to December 20, 2026 of four episodes in which federal sites refused the project's identified reader. The Senate's roll-call vote menu refused every request from October 23 until the project stopped asking on November 8; a fresh check on November 13 was answered normally. Five Department of Homeland Security component sites, CISA, DHS, FEMA, ICE and USCIS, refused every request together for about 28 hours on November 4 and 5. The Department of Justice answered with bursts of refusals on December 3 and 4. NIH asked the project to slow down on December 15 and 17 and has refused every request since December 18.">
  <figcaption>NIH is not the first federal website to shut this project out this
  fall. Each refusal began without warning, and the ones that ended did
  so without warning, too. Source: the project's request log.</figcaption>
</figure>

## One department, four answers

This is the part that matters most for anyone who builds on federal
information.

As of Dec. 20, a reader that identifies itself honestly gets four
different answers from a single department, Health and Human Services.
The department's own newsroom has refused it since our first visit in
July. NIH now refuses it, too. The Centers for Disease Control and
Prevention and the Food and Drug Administration answer it normally. And
two NIH units still send their news bulletins to the project by email,
the latest on Dec. 17.

The same independent monitor that NIH now turns away has been refused by
the CDC's home page since July, even as the CDC's newsroom answers our
reader without trouble. Whether a computer can read a given federal
source depends on which agency, which page, which reader and which week.

<figure class="post-figure">
  <img src="assets/nih-door/hhs-four-answers.svg" width="760" height="400"
       alt="Within the Department of Health and Human Services, the department's own newsroom has refused the project since July 26, 2026 and NIH has refused it since December 18, while the CDC newsroom and FDA press announcements answer normally and two NIH email bulletins still deliver. Across the 56 agency web sources the project has measured, 39 are open, 5 are open in part and 12 refuse an identified automated reader.">
  <figcaption>How one department's newsrooms answer the same honest reader, and the
  same count across the 56 agency web sources this project has tested.
  Source: the project's source list, Dec. 20, 2026.</figcaption>
</figure>

The pattern holds across the government. Of the 56 agency web sources this
project has tested, 39 answer normally, five answer only in part, and
12, now including NIH, refuse an honestly identified automated reader
outright. Every refusal is listed, with its date, on the project's
[sources page](sources.html), because what the government makes
available is part of the record.

Agencies have real reasons to be careful. Some automated traffic is
hostile. In October,
[researchers described](https://www.techradar.com/pro/security/ai-agents-aggressively-tried-to-hack-us-and-canadian-government-websites)
AI programs sending more than 200,000 requests to a single Education
Department website and then probing it for weaknesses. December's attack
wave was itself carried out with automated tools. A filter that cannot
tell a careful reader from an attacker will turn both away.

What makes the federal case notable is that the government's own rules
point the other way. A 2023 directive from the White House Office of
Management and Budget,
[M-23-22](https://bidenwhitehouse.archives.gov/wp-content/uploads/2023/09/M-23-22-Delivering-a-Digital-First-Public-Experience.pdf),
calls the federal web "an open book that may be crawled, archived, or
'scraped' by anyone in the general public, at any time." It says
agencies "must not limit which search engines or crawlers can access or
archive their public content," and allows blocking even "potentially
abusive crawlers" only "in exceptional circumstances" and "only on a
temporary basis." We found no sign that it has been withdrawn. And in
September, the White House introduced America.gov as a single front
door where Americans
[can "ask any question"](https://www.whitehouse.gov/fact-sheets/2026/09/fact-sheet-president-donald-j-trump-streamlines-access-to-government-services-through-america-gov/)
and get an up-to-date answer. That promise depends on machines being
able to read what agencies publish.

Security orders that tell agencies to close off exposure and digital
rules that tell them to keep public content open to machines both make
sense. Nothing we found reconciles them. Where they meet, at an agency's
front door, the result is what the charts above show: access that varies
from agency to agency, changes without notice, and cannot be checked in
advance, because the rules live inside a security filter instead of in a
published policy.

## What an AI assistant sees now

Ask an AI assistant what NIH announced this week. If it reads nih.gov
the way this project does, it now gets nothing from NIH, while it still
gets the CDC's and FDA's news in full. It will not be told that NIH is
missing. A search engine may still show older copies of NIH pages, and
NIH may well be publishing as usual. But the assistant's picture of the
federal government has quietly lost one of its largest research
agencies, and the person reading its answer has no way to know.

The digest, at least, can say so. NIH's entry on the project's sources
page now carries a dated note explaining that it is unavailable and why.
Releases gathered before the refusal remain in the record; the last one
is dated Dec. 16. NIH's email bulletins still arrive, through a channel
NIH continues to offer.

<figure class="post-figure">
  <img src="assets/nih-door/nih-doors.svg" width="760" height="470"
       alt="Six routes to NIH's news in December 2026. Closed to automated readers: the news-release feed FAPD reads (429 on December 15 and 17, 403 on every request from December 18); NIH's robots.txt (403 from December 18, so no readable policy); and the home page as checked by an independent uptime monitor (17 short refusals July to November, 403 since December 18 at 01:53 UTC). Still open: the same feed requested under a borrowed name, per a third-party report on October 24, a path FAPD will not take; NIH's Fogarty center and women's-health office email bulletins, still delivering with the latest on December 17; and grants notices on grants.nih.gov, published on December 18, which FAPD does not read.">
  <figcaption>The same agency gives different answers depending on the door and the
  reader. Sources: the project's request and mailbox logs, the
  independent monitor's report, the Caraway Labs note and NIH's grants
  notices.</figcaption>
</figure>

## What we changed

We will not try to get around the refusal. Another project found that a
different name gets past NIH's filter. Borrowing a name to slip past a
filter that has refused us is exactly what this project's
[access rules](https://github.com/davidkarnowski/free-agentic-publication-digester/blob/main/GUIDE.md)
forbid. A refusal is honored and recorded, never evaded. NIH is now
marked unavailable, and we will ask once more, under our own name, no
sooner than Jan. 4.

We also owe NIH a correction of our own. When a website says "slow
down," the right response is to slow down at once. Four quick retries is
not that. On Dec. 20, the project changed its rules and its software:

- A "slow down" message, or a "come back later" message that names a
  time, is never retried. The reader stops asking that website right
  away, doubles the time before it asks again, up to a full day, and returns to its normal pace only after three calm answers in a
  row.
- A source that refuses twice in a row is checked no more than once a
  day until the people who run the project decide what to do.
- Each of these changes, and any change to a website's rules for
  automated readers, now reaches those people the moment it happens. Two
  days was too long; an error rate in a nightly report is how we first
  noticed this one.

<figure class="post-figure">
  <img src="assets/nih-door/fapd-signal-rules.svg" width="760" height="430"
       alt="Flow diagram of FAPD's rules since December 20, 2026. One polite request, about once an hour, gets one of three kinds of answer. Answered normally (200 or 304): read it; a slowed host counts a calm poll, and three in a row halve its wait. Asked to slow down (429, or 503 with Retry-After): never retried; nothing more to that host this cycle; its polling interval doubles, up to a day, and never comes sooner than Retry-After; an alert is sent. Refused (401, 403 or 451): the first refusal sends an alert; a second in a row holds the source to one try a day until the operators decide, and no other path is tried. A robots.txt change and a return to normal are reported too.">
  <figcaption>The new rules in one picture. The reader keeps its own record of every
  hold, so every part of the project obeys it.</figcaption>
</figure>

## What would help

We would rather read NIH's news than write about not reading it. A few
simple steps, none of them new, would let agencies protect themselves
without shutting out careful readers:

- **Say how long to wait.** A "slow down" message can include a waiting
  time. Our reader now never asks again sooner than that.
- **Publish the rules where machines can read them.** A website's
  standard file of rules for automated readers is a policy anyone can
  follow. A security filter's settings are a policy no one outside can
  see.
- **Keep the news feed open.** A feed exists to be read by software. It
  is usually the cheapest page a website serves and the last one worth
  closing.
- **Tell readers when the rules change.** A dated note on the newsroom
  page would be enough.

Georgetown University's Beeck Center made a similar case in an
[October report](https://www.nextgov.com/digital-government/2026/10/report-how-make-government-websites-ai-friendly/416685/)
on making government a trusted source for AI systems. Among its advice:
after a website is redesigned, check again that legitimate automated
readers can still get in. NIH has just redesigned its website.

If NIH reopens its feed to readers that identify themselves, or tells us
what it would like us to do differently, we will follow its lead, and
this note will say so.

---

## The numbers

Every request this project sent to www.nih.gov, by month. Times and
days in this section and in the charts are counted in Coordinated
Universal Time (UTC), which runs five hours ahead of Eastern time in
winter, so the refusals that began late on Dec. 17 Eastern fall on Dec.
18 here. "Normal" counts full answers and "not modified" counts the
empty "nothing new" answers. The 10 server errors on Nov. 26 were two
errors, each retried five times within about 40 seconds under the
reader's rules at the time; an error that names no waiting time is
still retried that way, while one that names a time no longer is.

| Month (2026) | Requests | Normal | Not modified | Server error (503) | Slow down (429) | Refused (403) | Data (MB) | Release pages |
|---|---|---|---|---|---|---|---|---|
| July (from the 26th) | 2 | 2 | 0 | 0 | 0 | 0 | 0.07 | 1 |
| August | 723 | 196 | 527 | 0 | 0 | 0 | 2.15 | 16 |
| September | 809 | 250 | 559 | 0 | 0 | 0 | 2.28 | 11 |
| October | 823 | 248 | 575 | 0 | 0 | 0 | 2.11 | 8 |
| November | 809 | 278 | 521 | 10 | 0 | 0 | 2.39 | 8 |
| December (to the 20th) | 522 | 184 | 267 | 0 | 6 | 65 | 1.66 | 5 |
| **Total** | **3,688** | **1,158** | **2,449** | **10** | **6** | **65** | **10.66** | **49** |

### Refusal episodes

The episodes in the timeline chart, from the same log (UTC):

| Source | Refused from | Refused until | Notes |
|---|---|---|---|
| Senate roll-call vote menu | Oct 23, 11:16 | Nov 8 (we stopped asking) | answered normally on re-check, Nov 13 |
| CISA, DHS, FEMA, ICE, USCIS | Nov 4, 17:32 to 18:25 | Nov 5, 21:36 to 22:02 | all five within the same hour, both ways |
| Department of Justice | Dec 3, 15:18 | Dec 4, 23:30 | 16 refusals among normal answers |
| NIH | Dec 18, 03:05 (429s on Dec 15 and 17) | still refusing | polling stopped Dec 20, 14:16 |

*Method.* Every request this project makes to a publisher is logged by
the client that makes it: time, address, status, size and duration. The
figures above are read from that log and from the project's source
registry. Outside sources were read on December 20, 2026, and we sent no
requests to nih.gov while researching this note. The charts were drawn
from the data in code, and the diagrams from the project's records and
the sources named in their captions. The one illustration is generated
art, not data.

*Image note.* The spot illustration at the top was generated with
Google's Nano Banana image model through the Antigravity CLI, with Claude
Code as the harness, and carries Google's C2PA provenance data. The
prompt, verbatim: "Small editorial spot illustration in the style of a
newspaper opinion-page drawing: two-tone only, deep navy ink (#1f4e79) on
warm off-white paper (#fdfdfc), clean confident linework with flat navy
fills and a little cross-hatching, no gradients, no glow, no
photorealism. Subject, centred with generous empty paper around it: a
tall, plain classical doorway with a closed panelled door, seen straight
on. On the stone step in front of the door sits a small, neat stack of
blank printed pages, squared and tidy, as if delivered and waiting; one
blank page lies half under the door, cut off by it. Quiet, restrained,
documentary mood; simple enough to read clearly at 360 pixels wide. No
text, no letters, no numbers, no signs, no seals, no flags, no emblems,
no people, no hands, no faces, no logos, no watermark, no border, no
frame."
