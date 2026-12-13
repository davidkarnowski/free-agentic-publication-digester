"""Every image FAPD builds starts from a base pinned by hash, and every tool the
backend installs outside uv.lock is pinned to an exact version (operator's
package rule; LeanOnMe dependency review, 2026-11-13).

A tag can be rebuilt under the same name, and a bare `pip install uv` takes
whatever is newest on the day of the build; either one changes what runs
without a commit saying so.
"""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCKERFILES = [
    ROOT / "deploy/vps/Dockerfile.backend",
    ROOT / "deploy/vps/web-image/Dockerfile",
    ROOT / "packages/static-mcp/Dockerfile",
]
HASH = re.compile(r"^FROM \S+:\S+@sha256:[0-9a-f]{64}\b", re.MULTILINE)


def test_every_base_image_is_pinned_by_hash():
    for path in DOCKERFILES:
        text = path.read_text(encoding="utf-8")
        froms = re.findall(r"^FROM .*$", text, re.MULTILINE)
        assert froms, path
        assert len(HASH.findall(text)) == len(froms), f"{path}: {froms}"


def test_backend_tools_outside_the_lockfile_are_pinned_exactly():
    text = (ROOT / "deploy/vps/Dockerfile.backend").read_text(encoding="utf-8")
    assert re.search(r"pip install --no-cache-dir uv==\d+\.\d+\.\d+\b", text)
    assert re.search(r"@anthropic-ai/claude-code@\d+\.\d+\.\d+\b", text)
    assert not re.search(r"pip install[^\n]*\buv\s*(\\|$|&)", text, re.MULTILINE)


# Debian package floors (2026-12-13). `apt-get upgrade` sits in a cached layer,
# so a code-only rebuild keeps whatever packages that layer installed; the
# 2026-12-10 backend image still ran the packages of 2026-11-18. A floor makes
# a stale layer fail the build. Raise these with each sweep, never lower them.
DEBIAN_FLOORS = {
    "deploy/vps/Dockerfile.backend": [
        "need libbrotli1 1.1.0-2+deb13u1",
        "need libc6 2.41-12+deb13u6",
        "need libssl3t64 3.5.10-1~deb13u1",
        "need openssl 3.5.10-1~deb13u1",
        "need libkrb5-3 1.21.3-5+deb13u2",
        "need libzstd1 1.5.7+dfsg-1+deb13u1",
        "need passwd 1:4.17.4-2+deb13u1",
    ],
    "packages/static-mcp/Dockerfile": [
        "need libc6 2.41-12+deb13u6",
        "need libssl3t64 3.5.10-1~deb13u1",
        "need libzstd1 1.5.7+dfsg-1+deb13u1",
        "need passwd 1:4.17.4-2+deb13u1",
        "need zlib1g 1:1.3.dfsg+really1.3.1-1+deb13u1",
    ],
}


def test_debian_images_check_package_floors_after_the_upgrade():
    for rel, floors in DEBIAN_FLOORS.items():
        text = (ROOT / rel).read_text(encoding="utf-8")
        upgrade = text.index("apt-get upgrade -y")
        for floor in floors:
            assert floor in text, f"{rel}: missing `{floor}`"
            assert text.index(floor) > upgrade, f"{rel}: `{floor}` runs before the upgrade"
        # A floor that fails must fail the build, not print and carry on.
        assert "exit 1" in text[upgrade:]


def test_backend_node_floor_is_the_december_security_release():
    text = (ROOT / "deploy/vps/Dockerfile.backend").read_text(encoding="utf-8")
    assert "setup_26.x" in text
    assert "a!==26 || b<15" in text and "26.15.0 or later" in text
