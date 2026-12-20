"""Sources registry tests: schema validation, coverage stats, and the
registry↔SOURCES.md sync guard (regenerate the doc whenever the registry
changes)."""

from pathlib import Path

import pytest
import yaml

from fapd import sources

PROJECT_ROOT = Path(__file__).resolve().parents[1]


def make_entry(**overrides) -> dict:
    entry = {
        "id": "test-source",
        "name": "Test Source",
        "branch": "legislative",
        "parent_org": "U.S. Congress",
        "description": "A test source.",
        "type": "govinfo-collection",
        "tier": 1,
        "urls": {"collection": "https://www.govinfo.gov/app/collection/TEST"},
        "method": "govinfo collections API delta sync",
        "status": "active",
        "added": "2026-07-26",
        # Non-empty because active entries require a gate-3 note (2026-07-30).
        "notes": "Coverage: complete test fixture.",
    }
    entry.update(overrides)
    return entry


# ------------------------------------------------------------ real registry --


def test_registry_loads_and_validates():
    entries = sources.load_registry()
    assert len(entries) >= 80

    ids = [e["id"] for e in entries]
    assert len(ids) == len(set(ids)), "ids must be unique"

    for entry in entries:
        for field in sources.REQUIRED_FIELDS:
            assert field in entry, f"{entry['id']} missing {field}"
        assert entry["branch"] in sources.BRANCHES
        assert entry["status"] in sources.STATUSES
        assert entry["type"] in sources.TYPES
        assert entry["tier"] in sources.TIERS
        assert set(entry["urls"]) <= set(sources.URL_KEYS)


def test_registry_seeds_expected_active_sources():
    entries = sources.load_registry()
    active = {e["id"] for e in entries if e["status"] == "active"}
    assert active == {"govinfo-crec", "govinfo-bills", "govinfo-fr", "govinfo-uscourts", "govinfo-plaw", "gao-reports", "fda-press",
        "sec-newsroom", "ftc-newsroom", "nasa-newsroom", "federal-reserve-news",
        "labor-newsroom", "va-newsroom", "defense-newsroom",
        # activated 2026-07-28 after documentation-led re-probes:
        "justice-newsroom", "nist-news", "uscourts-news", "cisa-advisories",
        "noaa-news",
        # email channel, activated 2026-07-30 on gate-3 evidence (parsed,
        # DKIM-verified bulletins from the 2026-07-29 window):
        "usattorneys-email", "treasury-email", "justice-email",
        "agriculture-email", "fsis-email", "uscis-email", "usps-oig-email",
        # activated 2026-07-30 (second wave) on first live-delivery evidence:
        "va-email", "irs-email", "fdic-email", "dea-email",
        # activated 2026-07-31 (third wave), same evidence gate:
        "cms-email", "fda-email", "federal-reserve-email", "ssa-email",
        # activated 2026-07-31 from the probe sweep (feed live and current):
        "usps-newsroom",
        # activated 2026-07-31 after the stale-URL recovery: ODNI moved off
        # Joomla and off dni.gov entirely; its WordPress press-release
        # category feed on odni.gov probes feed-ok with guids and full text:
        "odni-news",
        # activated 2026-07-31 with the xml-index adapter: the first
        # non-feed web source, and the first VOTES-collection source;
        # unavailable 2026-11-08 to 2026-11-13 (the vote menu refused the
        # client), active again on a fresh probe:
        "senate-xml",
        # activated 2026-07-31 with the api adapter: Congress.gov's bill
        # endpoint, the first BILLACTIONS-collection source:
        "congress-gov-api",
        # activated 2026-07-31 with the html-index adapter, from the 33
        # captured listing pages of the 07-31 probe sweep. Four, not
        # thirty-three: each was read off its captured bytes and verified
        # to yield real releases carrying the publisher's own dates, and
        # the class request budget makes cadence the operator's call:
        "dhs-newsroom", "fema-news", "cftc-press", "eeoc-newsroom",
        # activated 2026-08-06: the White House's own presidential-action
        # feeds. Registered the day the operator noticed an executive order
        # live on whitehouse.gov and absent from our digest — it reaches us
        # otherwise only through the Federal Register, measured at a
        # five-day lag. robots.txt permits everything and advertises a
        # sitemap; both feeds probed feed-ok with 30/30 dates and guids.
        # TWO entries, not one: each feed caps at 30 items, so proclamations
        # crowd orders out of the parent — 24 of the EO feed's 30 are absent
        # from it. Overlapping items share a link URL and merge under the
        # standing corroboration rule.
        "whitehouse-presidential-actions", "whitehouse-executive-orders",
        # activated 2026-08-06 from the planned-source feed sweep: the feed
        # was found by mining NIH's own captured page (autodiscovery misses
        # it — NIH links RSS from the body, not <head>), and was blocked
        # until the same day by its Drupal date format, which fell to
        # LISTED and would have published a seven-week window as today.
        # Unavailable since 2026-12-20: the feed answered 429 on 12-15 and
        # 12-17, then 403 on every poll from 2026-12-18 (not in this set).
        # activated 2026-09-28 (operator) on first live-delivery evidence:
        # registered 2026-09-26, each delivered its first DKIM-verified
        # bulletin (1 bulletin -> 1 item) on the first weekday after:
        "aphis-email", "loc-email", "tigta-email", "usda-ars-email",
        # activated 2026-09-28 (operator) from a live probe the same day: the
        # July blocker (the agency class held 500 requests a day) is gone at
        # 3,000, and each listing yielded publisher-dated releases through the
        # unchanged html-index adapter. Three carry an index_item_path hint
        # (energy, OFAC, USCIS); the White House carries the new
        # index_exclude_path, so its proclamations stay PRESACT's alone:
        "whitehouse-briefing-room", "ice-newsroom", "ustr-press",
        "fec-newsroom", "irs-newsroom", "fdic-news", "gsa-newsroom",
        "ncua-news", "cdc-newsroom", "nsf-news", "energy-newsroom",
        "ofac-recent-actions", "uscis-newsroom",
        # and the FAA's bulletins: 81 DKIM-verified items since 2026-08-05,
        # the only working channel while faa-newsroom refuses us:
        "faa-email",
        # activated 2026-10-01 (operator) on observed delivery over the
        # late-September email changeover: agency bulletins arriving to the
        # project mailbox from senders not yet registered, approved for
        # ingestion. SelectUSA carries two sender addresses on one entry;
        # nhtsa-email gains its Traffic Safety Marketing list and activates:
        "nrcs-email", "medicare-email", "phmsa-email", "fmcsa-email",
        "nhi-email", "dot-intergov-email", "usaid-email", "selectusa-email",
        "nih-orwh-email", "nih-fogarty-email", "nhtsa-email",
        # activated 2026-10-01 (operator) from the same backlog review, public
        # news/press channels only (the training/resource lists stayed out):
        "childrens-bureau-email", "otip-email",
        # activated 2026-10-05 (operator) after a re-verification through
        # the identified probe client: three registered publishers whose
        # listing pages state almost no per-entry dates, now read through
        # the feeds they document (every item dated), OCC's separate
        # bulletin series, FMC's press feed, and State's travel advisories
        # through their own adapter (a snapshot feed whose guid survives
        # a re-issue, and whose advisory pages answer FAPD 403):
        "occ-news", "occ-bulletins", "cfpb-newsroom", "nlrb-newsroom",
        "fmc-press", "state-travel-advisories",
        # activated 2026-10-06 (operator ruling: SAPs are attributed
        # official statements under GUIDE §2): OMB's dated SAP listing
        # through a listing subclass that files them as document type SAP
        # and reads the measure each title names:
        "omb-saps"}


# ------------------------------------------------------------ coverage_stats --


def test_coverage_stats_counts():
    entries = [
        make_entry(id="a", branch="legislative", status="active", tier=1),
        make_entry(id="b", branch="legislative", status="planned", tier=2),
        make_entry(id="c", branch="legislative", status="planned", tier=2),
        make_entry(id="d", branch="judicial", status="unavailable", tier=3),
    ]
    assert sources.coverage_stats(entries) == {
        "branch": {
            "legislative": {"active": 1, "planned": 2},
            "judicial": {"unavailable": 1},
        },
        "tier": {
            1: {"active": 1},
            2: {"planned": 2},
            3: {"unavailable": 1},
        },
    }


def test_coverage_stats_per_tier_on_real_registry():
    """Every registered source lands in exactly one tier bucket."""
    entries = sources.load_registry()
    by_tier = sources.coverage_stats(entries)["tier"]
    assert set(by_tier) <= set(sources.TIERS)
    assert sum(sum(by.values()) for by in by_tier.values()) == len(entries)
    # Tier 1 carries the active govinfo collections seeded at project start.
    # govinfo 5 + 7 S2 pilots + DOJ (07-28) + treasury/justice/USDA email
    # (07-30) + VA email (07-30 second wave) + SSA email (07-31 third wave)
    # + senate-xml roll-call votes (07-31, first xml-index source)
    # + congress-gov-api bill actions (07-31, first api source)
    # + dhs-newsroom (07-31, first tier-1 html-index source)
    # + the two whitehouse.gov presidential-action feeds (08-06)
    # + energy, FEC, GSA and the White House news listing (09-28, html-index
    #   activations from the same-day live probe)
    # + nlrb-newsroom (10-05, on its documented press-release feed)
    # + omb-saps (10-06, Statements of Administration Policy)
    # - senate-xml (11-08, the vote menu refuses the client: now unavailable)
    # + senate-xml (11-13, a fresh probe answered: active again)
    assert by_tier[1].get("active", 0) == 29


def test_coverage_stats_empty():
    assert sources.coverage_stats([]) == {"branch": {}, "tier": {}}


# ---------------------------------------------------------------- render_doc --


def test_render_doc_deterministic():
    entries = sources.load_registry()
    assert sources.render_doc(entries) == sources.render_doc(entries)


def test_sources_md_in_sync_with_registry():
    """The committed SOURCES.md must be exactly what the registry renders.

    If this fails, run: uv run python scripts/sources_doc.py
    """
    committed = (PROJECT_ROOT / "SOURCES.md").read_text(encoding="utf-8")
    assert committed == sources.render_doc(sources.load_registry())


# ---------------------------------------------------------------- validation --


def test_missing_field_raises_with_entry_id(tmp_path):
    entry = make_entry(id="broken-entry")
    del entry["method"]
    path = tmp_path / "registry.yaml"
    path.write_text(yaml.safe_dump([entry]), encoding="utf-8")
    with pytest.raises(ValueError, match="broken-entry.*method"):
        sources.load_registry(path)


def test_bad_status_raises(tmp_path):
    path = tmp_path / "registry.yaml"
    path.write_text(yaml.safe_dump([make_entry(status="someday")]), encoding="utf-8")
    with pytest.raises(ValueError, match="test-source.*status"):
        sources.load_registry(path)


def test_duplicate_id_raises(tmp_path):
    path = tmp_path / "registry.yaml"
    path.write_text(yaml.safe_dump([make_entry(), make_entry()]), encoding="utf-8")
    with pytest.raises(ValueError, match="duplicate id"):
        sources.load_registry(path)


@pytest.mark.parametrize("bad_tier", [0, 4, "1", None, True])
def test_bad_tier_raises(tmp_path, bad_tier):
    path = tmp_path / "registry.yaml"
    path.write_text(yaml.safe_dump([make_entry(tier=bad_tier)]), encoding="utf-8")
    with pytest.raises(ValueError, match="test-source.*tier"):
        sources.load_registry(path)


def test_aggregator_type_validates(tmp_path):
    entry = make_entry(
        id="test-aggregator",
        type="aggregator",
        urls={"home": "https://www.oversight.gov/"},
        status="planned",
    )
    path = tmp_path / "registry.yaml"
    path.write_text(yaml.safe_dump([entry]), encoding="utf-8")
    assert sources.load_registry(path)[0]["type"] == "aggregator"


# ------------------------------------- validation hardening (2026-07-30) ----


def load_one(tmp_path, *entries):
    path = tmp_path / "registry.yaml"
    path.write_text(yaml.safe_dump(list(entries)), encoding="utf-8")
    return sources.load_registry(path)


def email_entry(**overrides) -> dict:
    entry = make_entry(
        id="test-email",
        type="email",
        status="planned",
        urls={"home": "https://www.example.gov/"},
        sender="press@example.gov",
    )
    entry.update(overrides)
    return entry


def test_active_requires_nonempty_notes(tmp_path):
    with pytest.raises(ValueError, match="test-source.*notes"):
        load_one(tmp_path, make_entry(notes=""))
    # planned may still carry empty notes (gap is visible, gate 3 not claimed)
    assert load_one(tmp_path, make_entry(status="planned", notes=""))


def test_unknown_web_adapter_rejected(tmp_path):
    with pytest.raises(ValueError, match="rss-feed-onlt"):
        load_one(tmp_path, make_entry(type="rss", adapter="rss-feed-onlt"))
    assert load_one(tmp_path, make_entry(type="rss", adapter="rss-feed-only"))


@pytest.mark.parametrize("field", ["index_item_path", "index_exclude_path"])
def test_index_path_hints_are_html_index_path_prefixes(tmp_path, field):
    assert load_one(tmp_path, make_entry(type="html-index", adapter="html-index",
                                         **{field: "/news/"}))
    with pytest.raises(ValueError, match=f"{field}.*only valid"):
        load_one(tmp_path, make_entry(type="rss", **{field: "/news/"}))
    with pytest.raises(ValueError, match=f"{field}.*path prefix"):
        load_one(tmp_path, make_entry(type="html-index", adapter="html-index",
                                      **{field: "news/"}))


def test_email_adapter_scoped_to_platforms(tmp_path):
    assert load_one(tmp_path, email_entry(adapter="govdelivery"))
    assert load_one(tmp_path, email_entry())  # platform unknown: adapter absent
    with pytest.raises(ValueError, match="adapter 'rss'"):
        load_one(tmp_path, email_entry(adapter="rss"))
    # web entries may not claim an email platform
    with pytest.raises(ValueError, match="adapter 'govdelivery'"):
        load_one(tmp_path, make_entry(type="rss", adapter="govdelivery"))


def test_email_requires_sender(tmp_path):
    entry = email_entry()
    del entry["sender"]
    with pytest.raises(ValueError, match="test-email.*sender"):
        load_one(tmp_path, entry)


def test_sender_must_look_like_an_address(tmp_path):
    with pytest.raises(ValueError, match="not an email address"):
        load_one(tmp_path, email_entry(sender="not-an-address"))


def test_sender_list_accepted(tmp_path):
    entry = email_entry(sender=["a@example.gov", "b@example.gov"])
    assert load_one(tmp_path, entry)[0]["sender"] == ["a@example.gov", "b@example.gov"]


def test_duplicate_sender_across_entries_rejected(tmp_path):
    # The allowlist maps address -> source; a duplicate would silently
    # attribute one source's bulletins to another (last-wins in _sender_map).
    a = email_entry(id="email-a")
    b = email_entry(id="email-b", sender="Press@Example.gov")  # case-insensitive
    with pytest.raises(ValueError, match="email-b.*already registered.*email-a"):
        load_one(tmp_path, a, b)


def test_sender_forbidden_on_non_email_types(tmp_path):
    with pytest.raises(ValueError, match="only valid on type 'email'"):
        load_one(tmp_path, make_entry(sender="press@example.gov"))


def test_web_adapters_match_agencies_registry():
    # sources.py must not import agencies (HTTP deps), so the two constants
    # are pinned equal here instead.
    from fapd import agencies

    assert set(sources.WEB_ADAPTERS) == set(agencies.ADAPTERS)


def test_senate_source_records_its_refusal_and_its_return():
    """The card says the source is back and that votes were missed while it
    was not; the refusal itself stays on the record in the notes."""
    entry = next(e for e in sources.load_registry() if e["id"] == "senate-xml")
    assert entry["status"] == "active"
    assert entry["change_note"].startswith("2026-11-13: returned to active")
    assert "fresh probe through the identified client" in entry["change_note"]
    assert "not listed in section 7" in entry["change_note"]
    assert "2026-11-08: moved from active to unavailable" in entry["notes"]
    assert "HTTP 403" in entry["notes"]


def test_nih_source_records_its_slowdown_and_refusal():
    """NIH asked us to slow down (429) before it refused (403); the card
    says both, says we did not slow down at once, and names the re-probe."""
    entry = next(e for e in sources.load_registry() if e["id"] == "nih-news")
    assert entry["status"] == "unavailable"
    note = entry["change_note"]
    assert note.startswith("2026-12-20: moved from active to unavailable")
    assert "HTTP 429" in note and "HTTP 403" in note
    assert "never evaded" in note
    assert "re-probed once through the identified client" in note


def test_change_note_must_be_dated():
    entry = next(e for e in sources.load_registry() if e["id"] == "senate-xml")
    with pytest.raises(ValueError, match="change_note"):
        sources._validate({**entry, "change_note": "undated"}, set(), {})


def test_change_note_renders_unfolded_on_the_card():
    from fapd import publish

    entry = next(e for e in sources.load_registry() if e["id"] == "senate-xml")
    card = publish._source_card(entry)
    assert "Status change:" in card
    assert card.index("Status change:") < card.index("<details")
    other = next(e for e in sources.load_registry() if not e.get("change_note"))
    assert "Status change:" not in publish._source_card(other)
