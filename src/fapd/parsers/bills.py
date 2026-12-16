"""Parser for BILLS (Congressional Bills) packages — GUIDE §5 stage 2 (EXTRACT).

Each BILLS package is a single bill-text XML document (root element varies:
``<bill>``, ``<resolution>``, ``<amendment-doc>``, ...) carrying a dublinCore
metadata block and the full legislative text. Bills are whole-package
documents, so :func:`parse` yields exactly one record with ``granule_id: ""``.

Some bill texts are published with no bill XML at all (measured 2026-12-16:
11 of 4,127, mostly engrossed and received versions of very long bills).
For those the collector stores the package ZIP instead, which holds the
same text as ``html/<package>.htm`` (the printed bill inside one ``<pre>``)
and the publisher's ``mods.xml`` description. :func:`parse` reads that pair
and yields the same record shape, with ``metadata["source_format"]`` set to
``"html"`` so the difference is on the record.

Extraction is verbatim: element text is concatenated and whitespace-normalized,
never summarized. Bills are pure text (measured across our archive), so both
graphics counters are 0.
"""

from __future__ import annotations

import html
import re
import xml.etree.ElementTree as ET
import zipfile
from collections.abc import Iterator
from pathlib import Path

_DC_TITLE = ".//dublinCore/{http://purl.org/dc/elements/1.1/}title"

# Bill types, longest first: a regex alternation tries branches in order, so
# "hr" before "hres" would truncate "hres1449ih" into type "hr" + number-less
# garbage. Sorting by length descending makes the longest candidate win.
_BILL_TYPES = sorted(
    ("hr", "s", "hres", "sres", "hjres", "sjres", "hconres", "sconres"),
    key=len,
    reverse=True,
)

# BILLS-{congress}{type}{number}{version}, e.g. BILLS-119hjres105ih.
_PACKAGE_ID_RE = re.compile(
    r"^BILLS-(?P<congress>\d+)(?P<bill_type>" + "|".join(_BILL_TYPES) + r")"
    r"(?P<number>\d+)(?P<version>[a-z]+)$"
)

# Subtrees whose text is publication boilerplate, not bill text.
_SKIP_TEXT_TAGS = {"metadata", "dublinCore"}

# The ZIP form. The bill text sits inside the one <pre> of the HTML member,
# under a banner of bracketed publication lines ("[Congressional Bills 119th
# Congress]", ...) and sometimes a literal "<DOC>" marker: boilerplate, like
# the dublinCore block of the XML form.
_PRE_RE = re.compile(r"<pre[^>]*>(.*?)</pre>", re.DOTALL | re.IGNORECASE)
_BANNER_LINE_RE = re.compile(r"^\[[^\]]*\]$")
_MODS_NS = "{http://www.loc.gov/mods/v3}"


def parse_package_id(package_id: str) -> dict | None:
    """Split a BILLS package id into its components.

    Returns ``{"congress": int, "bill_type": str, "bill_number": int,
    "version": str}``, or None if the id does not match the BILLS pattern.
    """
    m = _PACKAGE_ID_RE.match(package_id or "")
    if m is None:
        return None
    return {
        "congress": int(m.group("congress")),
        "bill_type": m.group("bill_type"),
        "bill_number": int(m.group("number")),
        "version": m.group("version"),
    }


def _normalize(text: str) -> str:
    return " ".join(text.split())


def _collect_text(elem: ET.Element, parts: list[str]) -> None:
    """Depth-first text collection, skipping the metadata/dublinCore subtree."""
    if elem.tag in _SKIP_TEXT_TAGS:
        return
    if elem.text:
        parts.append(elem.text)
    for child in elem:
        _collect_text(child, parts)
        if child.tail:
            parts.append(child.tail)


def _element_text(elem: ET.Element | None) -> str | None:
    if elem is None:
        return None
    text = _normalize("".join(elem.itertext()))
    return text or None


def _html_bill_text(markup: str) -> str:
    """The bill text of an HTML member: the <pre> body, entities decoded,
    the publication banner and "<DOC>" marker dropped. Verbatim otherwise."""
    m = _PRE_RE.search(markup)
    body = html.unescape(m.group(1) if m else markup)
    lines = body.splitlines()
    start = 0
    for start, line in enumerate(lines):
        stripped = line.strip()
        if stripped and not _BANNER_LINE_RE.match(stripped) and stripped != "<DOC>":
            break
    else:
        return ""
    return _normalize(" ".join(lines[start:]))


def _mods_facts(zf: zipfile.ZipFile, names: list[str]) -> dict:
    """Title, citation and version from the package's mods.xml. A missing
    or unreadable description costs the metadata, never the bill text."""
    name = next((n for n in names if n.rsplit("/", 1)[-1] == "mods.xml"), None)
    if name is None:
        return {}
    try:
        root = ET.fromstring(zf.read(name))
    except ET.ParseError:
        return {}
    title = None
    for info in root.findall(f"{_MODS_NS}titleInfo"):
        if info.get("type") is None:
            title = _element_text(info.find(f"{_MODS_NS}title"))
            break
    citation = None
    for ident in root.findall(f"{_MODS_NS}identifier"):
        if ident.get("type") == "preferred citation":
            citation = _element_text(ident)
            break
    version = _element_text(root.find(f".//{_MODS_NS}billVersion"))
    return {"title": title, "citation": citation, "version": version}


def _parse_zip(raw_path: Path, package: dict) -> Iterator[dict]:
    """One record from a package ZIP that carries the bill as HTML."""
    with zipfile.ZipFile(raw_path) as zf:
        names = zf.namelist()
        member = next(
            (n for n in sorted(names) if "/html/" in f"/{n}" and n.lower().endswith(".htm")),
            None,
        )
        if member is None:
            raise ValueError(f"{raw_path.name}: no HTML bill text in the package ZIP")
        text = _html_bill_text(zf.read(member).decode("utf-8", errors="replace"))
        facts = _mods_facts(zf, names)
    if not text:
        raise ValueError(f"{raw_path.name}: the HTML bill text is empty")

    ids = parse_package_id(package.get("package_id", "")) or parse_package_id(raw_path.stem)
    version = (ids["version"] if ids else None) or facts.get("version")
    bill_type = ids["bill_type"] if ids else None
    chamber = None
    if bill_type:
        chamber = "House" if bill_type.startswith("h") else "Senate"

    yield {
        "granule_id": "",
        # No stage attribute exists in this form; the version code is the
        # documented fallback and is what the listing rules also accept.
        "doc_type": version,
        "title": facts.get("title"),
        "agency": None,
        "metadata": {
            "congress": ids["congress"] if ids else None,
            "bill_type": bill_type,
            "bill_number": ids["bill_number"] if ids else None,
            "bill_version": version,
            "chamber": chamber,
            "stage": None,
            "legis_num": facts.get("citation"),
            "sponsors": [],
            "source_format": "html",
        },
        "text": text,
        "graphics_substantive": 0,
        "graphics_boilerplate": 0,
    }


def parse(raw_path: Path, package: dict) -> Iterator[dict]:
    """Yield exactly one normalized record for a bill-text XML file, or
    for a package ZIP when the publisher offered no bill XML.

    ``package`` is the stored package row: a dict with at least
    ``package_id``, ``collection``, and ``date_issued``.
    """
    if zipfile.is_zipfile(raw_path):
        yield from _parse_zip(raw_path, package)
        return
    root = ET.parse(raw_path).getroot()

    ids = parse_package_id(package.get("package_id", "")) or parse_package_id(raw_path.stem)

    # Stage attribute name tracks the root element (bill-stage,
    # resolution-stage, amend-stage, ...) — match the suffix, not the tag.
    stage = next((v for k, v in root.attrib.items() if k.endswith("-stage")), None)

    # doc_type: the human-readable stage when present, else the version code
    # from the package id (e.g. BILLS-119hr8888enr -> "enr").
    doc_type = stage or (ids["version"] if ids else None)

    title = _element_text(root.find(_DC_TITLE)) or _element_text(root.find(".//official-title"))

    sponsors: list[str] = []
    for elem in root.iter():
        if elem.tag in ("sponsor", "cosponsor"):
            name = _element_text(elem)
            if name and name not in sponsors:
                sponsors.append(name)

    bill_type = ids["bill_type"] if ids else None
    chamber = None
    if bill_type:
        chamber = "House" if bill_type.startswith("h") else "Senate"

    metadata = {
        "congress": ids["congress"] if ids else None,
        "bill_type": bill_type,
        "bill_number": ids["bill_number"] if ids else None,
        "bill_version": ids["version"] if ids else None,
        "chamber": chamber,
        "stage": stage,
        "legis_num": _element_text(root.find(".//legis-num")),
        "sponsors": sponsors,
    }

    parts: list[str] = []
    _collect_text(root, parts)

    yield {
        "granule_id": "",
        "doc_type": doc_type,
        "title": title,
        "agency": None,
        "metadata": metadata,
        "text": _normalize(" ".join(parts)),
        "graphics_substantive": 0,
        "graphics_boilerplate": 0,
    }
