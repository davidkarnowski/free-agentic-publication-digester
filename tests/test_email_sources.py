"""Email-source ingestion tests: fakes only, no network, no live mailbox.

Bulletin fixtures mirror the structure of real captured messages
(2026-07-29): a multi-item GovDelivery digest whose HTML anchors carry the
title plus a tracking-wrapped canonical URL, and whose plain-text part runs
summaries and the next title together on one line.
"""

import email
import email.policy

import pytest
from conftest import install_digest_day_default

from fapd import config, db, email_sources

TRACK = "https://links-2.govdelivery.com/CL0/https:%2F%2Fwww.justice.gov%2Fusao-edva%2Fpr%2Fglen-allen/1/010101/x"
TRACK2 = "https://links-2.govdelivery.com/CL0/https:%2F%2Fwww.justice.gov%2Fusao-edla%2Fpr%2Ftexas-man/1/010101/x"

MULTI = f"""From: Offices of the United States Attorneys <usattorneys@public.govdelivery.com>
To: mailbox@example.org
Subject: U.S. Attorneys News News Update
Date: Wed, 29 Jul 2026 21:16:55 +0000
Message-ID: <bulletin-1@public.govdelivery.com>
DKIM-Signature: v=1; a=rsa-sha256; d=public.govdelivery.com; s=sel1;
 h=from:subject; b=AAAA
MIME-Version: 1.0
Content-Type: multipart/alternative; boundary="B"

--B
Content-Type: text/plain; charset="utf-8"

You are subscribed to U.S. Attorneys News news updates.

Glen Allen man sentenced [ https://www.justice.gov/usao-edva/pr/glen-allen ] 07/29/2026 08:00 AM EDT
Phillip Michael Taft, 40, was sentenced to nineteen years and seven months in prison for distribution of unlawful material. Texas Man Sentenced for Misprision [ https://www.justice.gov/usao-edla/pr/texas-man ] 07/29/2026 09:30 AM EDT
ELDER CAMACHO, age 36, a resident of Texas, was sentenced on July 29 after previously pleading guilty to the charge.

________________________________________________________________________

Manage your Subscriptions [ https://public.govdelivery.com/accounts/USDOJUSAO/subscriber/new?preferences=true ]

--B
Content-Type: text/html; charset="utf-8"

<html><body>
<a href="{TRACK}">Glen Allen man sentenced</a>
<a href="{TRACK2}">Texas Man Sentenced for Misprision</a>
<a href="https://public.govdelivery.com/accounts/USDOJUSAO/subscriber/new?preferences=true">Manage your Subscriptions</a>
<a href="https://twitter.com/usattorneys">Twitter</a>
</body></html>
--B--
""".encode()

SINGLE = b"""From: USPS Office of Inspector General <uspsoig@public.govdelivery.com>
To: mailbox@example.org
Subject: OIG Audit Assesses the Vetting Process
Date: Wed, 29 Jul 2026 20:00:09 +0000
Message-ID: <bulletin-2@public.govdelivery.com>
MIME-Version: 1.0
Content-Type: multipart/alternative; boundary="B"

--B
Content-Type: text/plain; charset="utf-8"

GovDel Header

OIG Audit Assesses the Vetting Process [ https://www.uspsoig.gov/reports/audit-reports/vetting ]

From fiscal years 2023 through 2025 the Postal Service hired 371,937 employees nationwide. Our latest audit assesses the background screening process.

--B
Content-Type: text/html; charset="utf-8"

<html><body>
<a href="https://links-2.govdelivery.com/CL0/https:%2F%2Fwww.uspsoig.gov%2Freports%2Faudit-reports%2Fvetting/1/01/x">OIG Audit Assesses the Vetting Process</a>
</body></html>
--B--
"""

PERSONAL = b"""From: A Friend <friend@example.com>
To: mailbox@example.org
Subject: dinner plans
Date: Wed, 29 Jul 2026 18:00:00 +0000
Message-ID: <personal-1@example.com>

Private content that must never be fetched or parsed.
"""


def entry(id="usattorneys-email", sender="usattorneys@public.govdelivery.com",
          name="Offices of the United States Attorneys"):
    return {"id": id, "name": name, "sender": sender, "type": "email",
            "status": "planned"}


class FakeMailbox:
    """Stands in for MailboxClient; records which bodies were fetched so the
    allowlist-before-download guarantee can be asserted."""

    folder = "INBOX"

    def __init__(self, messages, uid_validity=42):
        self.messages = dict(enumerate(messages, start=1))
        self._uid_validity = uid_validity
        self.bodies_fetched = []

    def uid_validity(self):
        return self._uid_validity

    def uids_since(self, last_uid):
        return [u for u in sorted(self.messages) if u > int(last_uid)]

    def headers(self, uid):
        raw = self.messages[uid]
        head = raw.split(b"\n\n", 1)[0]
        return email.message_from_bytes(head, policy=email.policy.default)

    def raw(self, uid):
        self.bodies_fetched.append(uid)
        return self.messages[uid]

    # filing seam: off unless a test sets file_to
    file_to = ""

    def file_messages(self, uids, dest):
        self.filed.setdefault(dest, []).extend(uids)
        return len(uids)

    @property
    def filed(self):
        return self.__dict__.setdefault("_filed", {})

    def all_uids(self):
        return sorted(self.messages)

    def headers_many(self, uids):
        return {u: self.headers(u) for u in uids}


def no_dkim(raw):
    return {"result": "pass", "domain": "public.govdelivery.com",
            "selector": "sel1", "key_record": "v=DKIM1; k=rsa; p=TESTKEY"}


@pytest.fixture
def conn(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "CAPTURE_DIR", tmp_path / "captures")
    monkeypatch.setattr(config, "MANIFEST_DIR", tmp_path / "manifests")
    connection = install_digest_day_default(db.connect(tmp_path / "meta.db"))
    yield connection
    connection.close()


# ------------------------------------------------------------------ parsing --


def test_tracking_url_decoded_never_fetched():
    """The canonical URL is recovered by static decode of the wrapper the
    publisher sent — following the redirect would be a fetch."""
    assert (email_sources.decode_tracking_url(TRACK)
            == "https://www.justice.gov/usao-edva/pr/glen-allen")
    # a plain URL passes through untouched
    assert email_sources.decode_tracking_url("https://x.gov/a") == "https://x.gov/a"


def test_multi_item_bulletin_splits_into_items():
    msg = email.message_from_bytes(MULTI, policy=email.policy.default)
    items = email_sources.parse_bulletin(msg)
    assert len(items) == 2  # platform + social anchors excluded
    first, second = items
    assert first["title"] == "Glen Allen man sentenced"
    assert first["url"] == "https://www.justice.gov/usao-edva/pr/glen-allen"
    assert "Phillip Michael Taft" in first["summary"]
    # the next item's title must not bleed into this summary
    assert "Texas Man Sentenced" not in first["summary"]
    assert first["claimed_date"] == "2026-07-29T08:00:00"  # per-item, not header
    assert second["title"] == "Texas Man Sentenced for Misprision"
    assert "ELDER CAMACHO" in second["summary"]


def test_single_item_bulletin():
    msg = email.message_from_bytes(SINGLE, policy=email.policy.default)
    items = email_sources.parse_bulletin(msg)
    assert len(items) == 1
    assert items[0]["url"] == "https://www.uspsoig.gov/reports/audit-reports/vetting"
    assert "371,937 employees" in items[0]["summary"]


def test_boilerplate_stripped():
    out = email_sources.strip_boilerplate(
        "You are subscribed to X news updates.\nReal content here.\n"
        + "_" * 40 + "\nManage your Subscriptions")
    assert out == "Real content here."


def test_bulletin_without_item_structure_falls_back_to_whole_body():
    raw = SINGLE.replace(b"<html><body>", b"<html><body><!--").replace(
        b"</body></html>", b"--></body></html>")
    msg = email.message_from_bytes(raw, policy=email.policy.default)
    items = email_sources.parse_bulletin(msg)
    assert len(items) == 1
    assert items[0]["title"] == "OIG Audit Assesses the Vetting Process"
    assert "371,937" in items[0]["summary"]


# ------------------------------------------------------------------ ingest --


def test_ingest_stores_items_capture_and_dkim(conn):
    box = FakeMailbox([MULTI])
    results = email_sources.poll_mailbox(box, conn, [entry()], dkim_verifier=no_dkim)
    assert results[0]["messages"] == 1 and results[0]["items"] == 2

    rows = conn.execute(
        "SELECT title, text, metadata FROM extracted_texts ORDER BY title").fetchall()
    assert len(rows) == 2
    import json
    meta = json.loads(rows[0]["metadata"])
    assert meta["channel"] == "email"
    assert meta["mode"] in ("email-full", "email-teaser")
    assert meta["dkim"]["result"] == "pass"
    assert meta["dkim"]["key_record"] == "v=DKIM1; k=rsa; p=TESTKEY"  # key archived
    assert meta["url"].startswith("https://www.justice.gov/")

    # the raw message is the capture, content-addressed and hashed
    cap = conn.execute("SELECT * FROM captures").fetchone()
    assert cap["change_kind"] == "new"
    assert cap["content_type"] == "message/rfc822"
    assert email_sources.provenance.verify_stored(cap["content_sha256"])


def test_unregistered_sender_body_is_never_fetched(conn):
    box = FakeMailbox([PERSONAL, MULTI])
    email_sources.poll_mailbox(box, conn, [entry()], dkim_verifier=no_dkim)
    assert box.bodies_fetched == [2]  # only the registered bulletin
    assert conn.execute("SELECT COUNT(*) FROM packages").fetchone()[0] == 2
    stored = " ".join(r[0] for r in conn.execute("SELECT text FROM extracted_texts"))
    assert "Private content" not in stored


def test_second_poll_is_idempotent(conn):
    box = FakeMailbox([MULTI])
    email_sources.poll_mailbox(box, conn, [entry()], dkim_verifier=no_dkim)
    again = email_sources.poll_mailbox(box, conn, [entry()], dkim_verifier=no_dkim)
    assert again == []  # UID watermark: nothing new to look at
    assert conn.execute("SELECT COUNT(*) FROM packages").fetchone()[0] == 2


def test_uid_validity_reset_forces_rescan(conn):
    box = FakeMailbox([MULTI])
    email_sources.poll_mailbox(box, conn, [entry()], dkim_verifier=no_dkim)
    box._uid_validity = 99  # server reissued UIDs
    email_sources.poll_mailbox(box, conn, [entry()], dkim_verifier=no_dkim)
    # rescanned, but item identity dedupes — no duplicate packages
    assert conn.execute("SELECT COUNT(*) FROM packages").fetchone()[0] == 2


def test_item_already_ingested_via_another_channel_is_skipped(conn):
    """First-recorded wins across channels; the duplicate is counted."""
    import json
    conn.execute(
        "INSERT INTO packages (package_id, collection, date_issued, last_modified,"
        " first_seen_at, fetch_status) VALUES ('PR-justice-newsroom-web',"
        " 'AGENCYPR', '2026-07-29', 'x', 'x', 'fetched')")
    conn.execute(
        "INSERT INTO extracted_texts (package_id, granule_id, collection, doc_type,"
        " title, agency, metadata, text, char_count, extracted_at, extractor_version)"
        " VALUES ('PR-justice-newsroom-web', '', 'AGENCYPR', 'PRESS', 'Glen Allen',"
        " 'DOJ', ?, 'body', 4, 'x', 1)",
        (json.dumps({"url": "https://www.justice.gov/usao-edva/pr/glen-allen"}),))
    conn.commit()
    box = FakeMailbox([MULTI])
    results = email_sources.poll_mailbox(box, conn, [entry()], dkim_verifier=no_dkim)
    assert results[0]["items"] == 1 and results[0]["duplicates"] == 1


def test_bad_message_does_not_stop_the_poll(conn):
    box = FakeMailbox([b"From: usattorneys@public.govdelivery.com\n\nnot a bulletin",
                       MULTI])

    def exploding(raw):
        if b"not a bulletin" in raw:
            raise ValueError("boom")
        return no_dkim(raw)

    results = email_sources.poll_mailbox(box, conn, [entry()],
                                         dkim_verifier=exploding)
    assert results[0]["errors"] == 1
    assert results[0]["items"] == 2  # the good bulletin still ingested


def test_dkim_missing_signature_records_none():
    out = email_sources.verify_dkim(b"From: a@b.gov\nSubject: x\n\nbody")
    assert out["result"] == "none" and out["domain"] is None


def test_sender_map_accepts_string_or_list():
    allow = email_sources._sender_map([
        entry(), entry(id="va-email", sender=["a@va.gov", "B@VA.GOV"])])
    assert allow["a@va.gov"]["id"] == "va-email"
    assert allow["b@va.gov"]["id"] == "va-email"  # case-normalized


def test_subscription_administrivia_is_not_a_publication(conn):
    """Welcome and confirmation mail is platform plumbing, not an official
    action: counted and disclosed, never ingested as an item."""
    admin = MULTI.replace(b"Subject: U.S. Attorneys News News Update",
                          b"Subject: Welcome New User")
    box = FakeMailbox([admin])
    results = email_sources.poll_mailbox(box, conn, [entry()], dkim_verifier=no_dkim)
    assert results[0]["administrative"] == 1
    assert results[0]["items"] == 0
    assert conn.execute("SELECT COUNT(*) FROM packages").fetchone()[0] == 0


@pytest.mark.parametrize("subject", [
    "Welcome New User", "Subscription Change Confirmation",
    "Welcome and thank you for subscribing", "(Please confirm your email) Welcome",
    "Your email subscriptions have changed", "New User Confirmation",
])
def test_administrative_subjects_detected(subject):
    msg = email.message_from_bytes(
        f"Subject: {subject}\n\nbody".encode(), policy=email.policy.default)
    assert email_sources.is_administrative(msg)


def test_real_bulletin_subjects_not_flagged_administrative():
    for subject in ("OIG Audit Assesses the USPS Vetting Process",
                    "FSIS Issues Public Health Alert for Steak Burrito Products",
                    "U.S. Attorneys News News Update",
                    "Daily Treasury Yield Curve Rates"):
        msg = email.message_from_bytes(
            f"Subject: {subject}\n\nbody".encode(), policy=email.policy.default)
        assert not email_sources.is_administrative(msg), subject


# ------------------------------------------- digest vs single-release shape --

ARTICLE = b"""From: USDA <usda@public.govdelivery.com>
To: mailbox@example.org
Subject: Secretary Launches Initiative to Recruit Veterans
Date: Wed, 29 Jul 2026 21:06:26 +0000
Message-ID: <bulletin-3@public.govdelivery.com>
MIME-Version: 1.0
Content-Type: multipart/alternative; boundary="B"

--B
Content-Type: text/plain; charset="utf-8"

Secretary Launches Initiative to Recruit Veterans

The Department announced a partnership today. The military spouse unemployment rate [ https://download.militaryonesource.mil/12038/report.pdf ] remains a concern, officials said.

Contact us [ https://ask.usda.gov/s/contactsupport ] www.usda.gov/veterans [ https://www.usda.gov/veterans ]

--B
Content-Type: text/html; charset="utf-8"

<html><body>
<p>The Department announced a partnership today. The military spouse
<a href="https://download.militaryonesource.mil/12038/report.pdf">unemployment rate</a> remains a concern.</p>
<a href="https://ask.usda.gov/s/contactsupport">Contact us</a>
<a href="https://www.usda.gov/veterans">www.usda.gov/veterans</a>
</body></html>
--B--
"""


def test_article_bulletin_is_one_item_not_one_per_inline_link():
    """A single release whose body cites other pages must not fabricate an
    item per citation (defect found in the first live run, 2026-07-29)."""
    msg = email.message_from_bytes(ARTICLE, policy=email.policy.default)
    items = email_sources.parse_bulletin(msg)
    assert len(items) == 1
    assert items[0]["title"] == "Secretary Launches Initiative to Recruit Veterans"
    assert "partnership today" in items[0]["summary"]
    titles = [i["title"] for i in items]
    assert "unemployment rate" not in titles and "Contact us" not in titles


def test_generic_link_titles_never_become_items():
    msg = email.message_from_bytes(ARTICLE, policy=email.policy.default)
    items = email_sources.parse_bulletin(msg)
    # the citation link is not the citation URL of record either
    assert items[0]["url"] != "https://ask.usda.gov/s/contactsupport"


def test_digest_still_splits_when_date_markers_present():
    msg = email.message_from_bytes(MULTI, policy=email.policy.default)
    assert len(email_sources.parse_bulletin(msg)) == 2


# ------------------------------------------------------------------ filing --

ADMIN = MULTI.replace(b"Subject: U.S. Attorneys News News Update",
                      b"Subject: Welcome New User")


def test_filing_off_by_default_touches_nothing(conn):
    box = FakeMailbox([PERSONAL, MULTI, ADMIN])
    results = email_sources.poll_mailbox(box, conn, [entry()], dkim_verifier=no_dkim)
    assert box.filed == {}
    assert results[0]["filed"] == 0


def test_filing_moves_handled_registered_mail_only(conn):
    box = FakeMailbox([PERSONAL, MULTI, ADMIN])
    box.file_to = "FAPD"
    results = email_sources.poll_mailbox(box, conn, [entry()], dkim_verifier=no_dkim)
    assert box.filed == {"FAPD/Ingested": [2], "FAPD/Admin": [3]}  # UID 1 is personal
    assert results[0]["filed"] == 2


def test_filing_happens_after_the_watermark_is_committed(conn):
    box = FakeMailbox([MULTI])
    box.file_to = "FAPD"
    seen = []

    def recording(uids, dest):
        seen.append(conn.execute("SELECT last_uid FROM mailbox_state").fetchone()[0])
        return len(uids)

    box.file_messages = recording
    email_sources.poll_mailbox(box, conn, [entry()], dkim_verifier=no_dkim)
    assert seen == [1]  # evidence durable before the mailbox is touched


def test_failed_message_stays_in_inbox(conn):
    box = FakeMailbox([b"From: usattorneys@public.govdelivery.com\n\nnot a bulletin",
                       MULTI])
    box.file_to = "FAPD"

    def exploding(raw):
        if b"not a bulletin" in raw:
            raise ValueError("boom")
        return no_dkim(raw)

    email_sources.poll_mailbox(box, conn, [entry()], dkim_verifier=exploding)
    assert box.filed == {"FAPD/Ingested": [2]}


def test_filing_failure_never_fails_the_poll(conn):
    box = FakeMailbox([MULTI])
    box.file_to = "FAPD"

    def broken(uids, dest):
        raise OSError("connection reset")

    box.file_messages = broken
    results = email_sources.poll_mailbox(box, conn, [entry()], dkim_verifier=no_dkim)
    assert results[0]["items"] == 2 and results[0]["filed"] == 0
    assert conn.execute("SELECT last_uid FROM mailbox_state").fetchone()[0] == 1


def test_sweep_plan_respects_ceiling_and_allowlist():
    box = FakeMailbox([PERSONAL, MULTI, ADMIN, SINGLE, MULTI])
    plan, ignored = email_sources.sweep_plan(box, [entry()], through_uid=4)
    assert plan == {"Ingested": [(2, "usattorneys-email")],
                    "Admin": [(3, "usattorneys-email")]}
    assert ignored == 2  # PERSONAL and the unregistered USPS OIG sender
    assert box.bodies_fetched == []  # headers only


class FakeImap:
    """Records imaplib calls for MailboxClient.file_messages."""

    def __init__(self, move=True, folders=()):
        self.calls = []
        self.move = move
        self.folders = set(folders)

    def capability(self):
        return "OK", [b"IMAP4rev1 UIDPLUS" + (b" MOVE" if self.move else b"")]

    def list(self, ref, name):
        self.calls.append(("LIST", name))
        return "OK", [b"(x)"] if name.strip('"') in self.folders else [None]

    def create(self, name):
        self.calls.append(("CREATE", name))
        self.folders.add(name.strip('"'))
        return "OK", [b"done"]

    def select(self, folder, readonly=False):
        self.calls.append(("SELECT", folder, readonly))
        return "OK", [b"1"]

    def uid(self, command, *args):
        self.calls.append((command,) + args)
        return "OK", [b"done"]


def _client(imap):
    client = email_sources.MailboxClient(host="h", user="u", password="p",
                                         file_to="FAPD")
    client._box = imap
    return client


def test_file_messages_marks_read_then_moves_and_returns_to_readonly():
    imap = FakeImap()
    assert _client(imap).file_messages([7, 5, 7], "FAPD/Ingested") == 2
    assert ("CREATE", '"FAPD/Ingested"') in imap.calls
    writes = [c for c in imap.calls if c[0] in ("SELECT", "STORE", "MOVE")]
    assert writes == [("SELECT", "INBOX", False),
                      ("STORE", "5,7", "+FLAGS.SILENT", r"(\Seen)"),
                      ("MOVE", "5,7", '"FAPD/Ingested"'),
                      ("SELECT", "INBOX", True)]


def test_file_messages_without_move_files_nothing():
    imap = FakeImap(move=False)
    assert _client(imap).file_messages([5], "FAPD/Ingested") == 0
    assert imap.calls == []  # never reselected read-write, never emulated


def test_file_messages_chunks_large_batches():
    imap = FakeImap(folders={"FAPD/Ingested"})
    assert _client(imap).file_messages(range(1, 451), "FAPD/Ingested") == 450
    assert sum(1 for c in imap.calls if c[0] == "MOVE") == 3
    assert not any(c[0] == "CREATE" for c in imap.calls)


def test_mailbox_write_surface_is_mark_read_and_move_only():
    """Audit: the client may SEARCH/FETCH/STORE/MOVE by UID and nothing else;
    STORE only ever adds \\Seen; no delete, expunge or copy exists."""
    import inspect
    import re
    src = inspect.getsource(email_sources)
    assert set(re.findall(r'_box\.uid\(\s*"(\w+)"', src)) <= {
        "SEARCH", "FETCH", "STORE", "MOVE"}
    assert re.findall(r'"[+-]?FLAGS[\w.]*"', src) == ['"+FLAGS.SILENT"']
    assert re.findall(r'r"\(\\\w+\)"', src) == [r'r"(\Seen)"']
    for banned in (".expunge(", ".delete(", ".store(", '"COPY"', '"EXPUNGE"',
                   "-FLAGS"):
        assert banned not in src


def test_connect_verifies_the_server_certificate():
    import ssl
    from unittest import mock

    seen = {}

    class Box:
        def login(self, user, password):
            pass

        def select(self, folder, readonly=False):
            return "OK", [b"1"]

    def fake_imap4_ssl(host, *args, **kwargs):
        seen.update(kwargs, host=host)
        return Box()

    with mock.patch.object(email_sources.imaplib, "IMAP4_SSL", fake_imap4_ssl):
        email_sources.MailboxClient(host="h", user="u", password="p").connect()
    ctx = seen["ssl_context"]
    assert ctx.verify_mode == ssl.CERT_REQUIRED and ctx.check_hostname
    assert seen["timeout"] == config.IMAP_TIMEOUT


def _call_args(src, start):
    """The argument text of the call whose "(" is at src[start]."""
    depth = 0
    for i in range(start, len(src)):
        depth += {"(": 1, ")": -1}.get(src[i], 0)
        if depth == 0:
            return src[start + 1:i]
    raise AssertionError("unbalanced call")


def test_stdlib_tls_mail_connections_name_their_context():
    """Audit: every stdlib TLS mail connection in src/ and scripts/ passes
    an explicit TLS context; the stdlib default does not verify the server."""
    import re
    from pathlib import Path

    root = Path(__file__).resolve().parents[1]
    found = []
    for path in [*(root / "src").rglob("*.py"), *(root / "scripts").rglob("*.py")]:
        src = path.read_text(encoding="utf-8")
        for m in re.finditer(r"\b(IMAP4_SSL|SMTP_SSL|POP3_SSL|starttls)\(", src):
            args = _call_args(src, m.end() - 1)
            found.append(path.name)
            assert "context=" in args, f"{path.relative_to(root)}: {m.group(1)}({args})"
    assert {"email_sources.py", "verify_mailbox.py"} <= set(found)


# ------------------------------------------------------------- junk folder --


class TwoFolderMailbox(FakeMailbox):
    """INBOX plus a junk folder; `use_folder` switches which one is read."""

    def __init__(self, inbox, junk, uid_validity=42):
        super().__init__(inbox, uid_validity)
        self.folders = {"INBOX": self.messages,
                        "Junk": dict(enumerate(junk, start=1))}
        self.moves = []

    def junk_folder(self):
        return "Junk"

    def use_folder(self, folder):
        self.folder = folder
        self.messages = self.folders[folder]

    def file_messages(self, uids, dest):
        self.moves.append((self.folder, dest, list(uids)))
        return len(uids)


def aligned_dkim(raw):
    return {"result": "pass", "domain": "public.govdelivery.com",
            "selector": "s", "key_record": "k"}


def seed_junk_watermark(conn, box):
    email_sources._save_state(conn, "Junk", 0, box.uid_validity())


def test_junk_folder_first_poll_starts_at_present(conn):
    box = TwoFolderMailbox([], [MULTI, SINGLE])
    results = email_sources.poll_mailbox(box, conn, [entry()], dkim_verifier=aligned_dkim)
    assert results == [] and box.bodies_fetched == []  # no backfill
    assert email_sources._state(conn, "Junk") == (2, 42)
    assert box.folder == "INBOX"  # returned to the polled folder


def test_junk_mail_with_aligned_dkim_is_ingested_and_filed(conn):
    box = TwoFolderMailbox([], [PERSONAL, MULTI])
    box.file_to = "FAPD"
    seed_junk_watermark(conn, box)
    results = email_sources.poll_mailbox(box, conn, [entry()], dkim_verifier=aligned_dkim)
    assert results[0]["items"] == 2 and results[0]["refused"] == 0
    assert box.moves == [("Junk", "FAPD/Ingested", [2])]
    assert box.bodies_fetched == [2]  # the junk-folder personal mail is untouched


@pytest.mark.parametrize("dkim", [
    {"result": "fail", "domain": "public.govdelivery.com"},
    {"result": "none", "domain": None},
    {"result": "pass", "domain": "spammer.example"},  # verified, not aligned
])
def test_junk_mail_without_aligned_dkim_is_refused(conn, dkim):
    box = TwoFolderMailbox([], [MULTI])
    box.file_to = "FAPD"
    seed_junk_watermark(conn, box)
    results = email_sources.poll_mailbox(box, conn, [entry()],
                                         dkim_verifier=lambda raw: dict(dkim))
    assert results[0]["refused"] == 1 and results[0]["items"] == 0
    assert conn.execute("SELECT COUNT(*) FROM packages").fetchone()[0] == 0
    assert conn.execute("SELECT COUNT(*) FROM captures").fetchone()[0] == 0
    assert box.moves == []  # left in the junk folder
    assert email_sources._state(conn, "Junk")[0] == 1  # not reconsidered


def test_inbox_dkim_fail_is_refused_not_ingested(conn):
    """DKIM gates ingestion in every folder (operator, 2026-10-01; GUIDE §3
    amended): INBOX mail whose signature does not verify-and-align is
    refused and recorded, never published. Reverses the 2026-09-26 inbox
    leniency — a forgeable From header must not put unverified content in
    the digest."""
    box = TwoFolderMailbox([MULTI], [])
    fail = lambda raw: {"result": "fail", "domain": "x.example", "selector": "s",
                        "key_record": None}
    results = email_sources.poll_mailbox(box, conn, [entry()], dkim_verifier=fail)
    assert results[0]["items"] == 0 and results[0]["refused"] == 1
    assert [(r["mailbox"], r["outcome"]) for r in _log(conn)] == [("INBOX", "refused")]


def test_junk_polling_can_be_turned_off(conn, monkeypatch):
    monkeypatch.setattr(config, "IMAP_POLL_JUNK", False)
    box = TwoFolderMailbox([], [MULTI])
    email_sources.poll_mailbox(box, conn, [entry()], dkim_verifier=aligned_dkim)
    assert email_sources._state(conn, "Junk") == (0, None)


@pytest.mark.parametrize("sender,domain,ok", [
    ("a@public.govdelivery.com", "public.govdelivery.com", True),
    ("a@public.govdelivery.com", "govdelivery.com", True),
    ("frb@announcements.federalreserve.gov", "announcements.federalreserve.gov", True),
    ("a@info.dot.gov", "govdelivery.com", False),
    ("a@info.dot.gov", "dot.gov.evil.example", False),
])
def test_dkim_alignment_is_organizational(sender, domain, ok):
    assert email_sources.dkim_aligned({"result": "pass", "domain": domain}, sender) is ok


def test_junk_folder_found_by_attribute_not_name():
    class Listing:
        def list(self):
            return "OK", [b'(\\HasNoChildren) "/" "INBOX"',
                          b'(\\HasNoChildren \\Junk) "/" "[Gmail]/Spam"']
    client = email_sources.MailboxClient(host="h", user="u", password="p", file_to="")
    client._box = Listing()
    assert client.junk_folder() == "[Gmail]/Spam"


# -------------------------------------------------------------- mailbox log --


def _log(conn):
    return [dict(r) for r in conn.execute(
        "SELECT mailbox, uid, source_id, sender, outcome, items, duplicates,"
        " no_url_items, dkim FROM mailbox_messages ORDER BY mailbox, uid")]


LIST_GOV = b"""From: Some Agency <news@updates.example.gov>
List-Unsubscribe: <https://public.govdelivery.com/accounts/XX/subscriber/edit>
Subject: Agency News
Message-ID: <l-1@example.gov>

body
"""

PERSONAL_GOV = b"""From: A Person <person@example.gov>
Subject: Re: your question
Message-ID: <p-2@example.gov>

A reply from a person, not a list.
"""


def test_mailbox_log_records_each_outcome(conn):
    box = FakeMailbox([MULTI, ADMIN, b"From: usattorneys@public.govdelivery.com\n\nnot a bulletin"])

    def dkim(raw):
        if b"not a bulletin" in raw:
            raise ValueError("boom")
        return no_dkim(raw)

    email_sources.poll_mailbox(box, conn, [entry()], dkim_verifier=dkim)
    rows = _log(conn)
    assert [r["outcome"] for r in rows] == ["ingested", "administrative", "error"]
    assert rows[0]["items"] == 2 and rows[0]["dkim"] == "pass"
    assert rows[0]["source_id"] == "usattorneys-email"


def test_mailbox_log_rescan_is_duplicate_not_empty(conn):
    """A bulletin whose items the same source already ingested (GovDelivery
    topic-list overlap is the live case: DOJ sends one release to every list
    it matches) is counted as a duplicate, not 'empty'. 'empty' is reserved
    for a parse that genuinely yielded nothing."""
    box = FakeMailbox([MULTI])
    email_sources.poll_mailbox(box, conn, [entry()], dkim_verifier=no_dkim)
    box._uid_validity = 99  # rescan: the same bulletin again, nothing new
    email_sources.poll_mailbox(box, conn, [entry()], dkim_verifier=no_dkim)
    rows = _log(conn)
    assert [r["outcome"] for r in rows] == ["ingested", "duplicate"]
    assert rows[1]["duplicates"] >= 1  # the re-sent items are counted, not dropped


def test_mailbox_log_counts_items_without_url(conn):
    box = FakeMailbox([SINGLE])
    email_sources.poll_mailbox(
        box, conn, [entry(id="usps-oig-email", sender="uspsoig@public.govdelivery.com")],
        dkim_verifier=no_dkim)
    row = _log(conn)[0]
    assert row["items"] == 1
    assert row["no_url_items"] == 0  # the SINGLE fixture carries its release URL


def test_unregistered_government_lists_logged_personal_mail_never(conn):
    box = FakeMailbox([PERSONAL, LIST_GOV, PERSONAL_GOV])
    email_sources.poll_mailbox(box, conn, [entry()], dkim_verifier=no_dkim)
    rows = _log(conn)
    assert [(r["outcome"], r["sender"]) for r in rows] == [
        ("unregistered", "news@updates.example.gov")]
    assert box.bodies_fetched == []  # headers only for unregistered mail


def test_junk_refusal_is_logged(conn):
    box = TwoFolderMailbox([], [MULTI])
    seed_junk_watermark(conn, box)
    email_sources.poll_mailbox(box, conn, [entry()],
                               dkim_verifier=lambda raw: {"result": "fail",
                                                          "domain": "x.example"})
    assert [(r["mailbox"], r["outcome"], r["dkim"]) for r in _log(conn)] == [
        ("Junk", "refused", "fail")]


# ---------------------------------------------------------------------------
# Unregistered government lists are filed to <prefix>/not-ingested
# (operator, 2026-10-06): out of INBOX, never ingested. Personal and other
# non-government mail is still never touched, and nothing in the junk
# folder is ever moved.
# ---------------------------------------------------------------------------

def test_unregistered_government_lists_are_filed_not_ingested(conn):
    box = FakeMailbox([PERSONAL, LIST_GOV, PERSONAL_GOV, MULTI])
    box.file_to = "FAPD"
    results = email_sources.poll_mailbox(box, conn, [entry()], dkim_verifier=no_dkim)
    assert box.filed == {"FAPD/Ingested": [4], "FAPD/not-ingested": [2]}
    assert box.bodies_fetched == [4]          # the list's body is never fetched
    assert results[0]["filed"] == 1           # per-source counts stay registered-only
    assert [(r["uid"], r["outcome"]) for r in _log(conn)] == [
        (2, "unregistered"), (4, "ingested")]


def test_not_ingested_filing_is_off_with_filing_off(conn):
    box = FakeMailbox([LIST_GOV])
    email_sources.poll_mailbox(box, conn, [entry()], dkim_verifier=no_dkim)
    assert box.filed == {}


def test_junk_folder_unregistered_lists_are_never_moved(conn):
    """Moving mail out of spam marks it "not spam", and spam is where forged
    From headers collect: an unregistered list in the junk folder is
    recorded, never filed."""
    box = TwoFolderMailbox([], [LIST_GOV])
    box.file_to = "FAPD"
    seed_junk_watermark(conn, box)
    email_sources.poll_mailbox(box, conn, [entry()], dkim_verifier=aligned_dkim)
    assert box.moves == []
    assert [(r["mailbox"], r["outcome"]) for r in _log(conn)] == [("Junk", "unregistered")]


def test_unregistered_report_reads_not_ingested_and_skips_a_missing_folder():
    """The registration review must still see senders once their mail is
    filed away, and a label that does not exist yet must not break it."""
    import imaplib

    class Box(TwoFolderMailbox):
        def use_folder(self, folder):
            if folder not in self.folders:
                raise imaplib.IMAP4.error(f"SELECT {folder}: no such folder")
            super().use_folder(folder)

    box = Box([], [])
    box.folders["FAPD/not-ingested"] = {1: LIST_GOV}
    found = email_sources.unregistered_government_lists(
        box, [entry()], ["INBOX", "FAPD/Unregistered", "FAPD/not-ingested"])
    assert list(found) == ["news@updates.example.gov"]
    assert found["news@updates.example.gov"]["folders"] == {"FAPD/not-ingested"}
    assert box.folder == "INBOX"              # back where it started
