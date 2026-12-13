# static-mcp — a read-only MCP server over a directory of static files.
# Stdlib only; no dependencies to install.
#
# Run with the site mounted read-only at /srv/site and the manifest
# directory mounted read-only at /etc/static-mcp. The container binds
# 0.0.0.0:8080 because a reverse proxy on the same internal network is
# the only expected client; the CLI's own default stays 127.0.0.1.
# Base: the newest Python release that meets the package's requirements
# (stdlib only, >=3.12; the suite passes on 3.12 and 3.14), pinned to an
# exact patch release AND its sha256 content hash, so a rebuild is reproducible
# and a refresh is a visible one-line change. Re-pin at each sweep.
# History: a floating 3.12-slim tag once let a cached base with older
# bundled libraries outlive their fixes (sweep 2026-10-30), and a tag pin
# alone left this image three Debian zlib fixes behind (2026-11-13). The
# upgrade below installs the distribution's security fixes published
# after the base image was built, and the floors fail the build if a cached
# layer kept an older package (2026-12-13: the image built 2026-11-13 was
# still running then, without glibc deb13u6, OpenSSL 3.5.10, zstd deb13u1 or
# shadow deb13u1). Raise a floor when a sweep finds a newer fix; never lower
# one.
FROM python:3.14.11-slim-trixie@sha256:03d49e06b761277805c529646a538515c22d7b1e2240fc62b704b0e027a2ae2e
RUN apt-get update && apt-get upgrade -y \
    && rm -rf /var/lib/apt/lists/* \
    && need() { v="$(dpkg-query -W -f='${Version}' "$1")" \
         && dpkg --compare-versions "$v" ge "$2" \
         && echo "ok $1 $v (>= $2)" \
         || { echo "$1 ${v:-is not installed} is below $2" >&2; exit 1; }; } \
    && need libc6 2.41-12+deb13u6 \
    && need libssl3t64 3.5.10-1~deb13u1 \
    && need libzstd1 1.5.7+dfsg-1+deb13u1 \
    && need passwd 1:4.17.4-2+deb13u1 \
    && need zlib1g 1:1.3.dfsg+really1.3.1-1+deb13u1
RUN useradd --system --uid 10001 --no-create-home --shell /usr/sbin/nologin staticmcp
COPY src/ /opt/static-mcp/src/
ENV PYTHONPATH=/opt/static-mcp/src \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1
USER 10001:10001
EXPOSE 8080
HEALTHCHECK --interval=30s --timeout=3s --retries=3 --start-period=5s \
  CMD ["python", "-c", "import urllib.request,sys; sys.exit(0 if urllib.request.urlopen('http://127.0.0.1:8080/healthz', timeout=2).status == 200 else 1)"]
ENTRYPOINT ["python", "-m", "static_mcp", "serve", "--root", "/srv/site", "--host", "0.0.0.0", "--port", "8080"]
CMD ["--manifest", "/etc/static-mcp/manifest.json"]
