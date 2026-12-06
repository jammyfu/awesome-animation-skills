#!/usr/bin/env python3
"""Network checks: listed public GitHub repos exist, stay public, and licenses match.

Unknown licenses must remain unknown: GitHub SPDX NONE is expected, not treated as clear.
Private-flagged rows are not fetched as public sources.
Standard library only. Sends no telemetry.
"""
from __future__ import annotations

import json
import os
import re
import socket
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor

from common import load_entries, load_excluded, load_locale, norm_url

UA = "Mozilla/5.0 (compatible; awesome-animation-skills-linkcheck)"
GH = re.compile(r"^https://github\.com/([^/]+/[^/]+)/?$")
TIMEOUT = -1


def fetch_once(url: str) -> int:
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Range": "bytes=0-1023"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status
    except urllib.error.HTTPError as e:
        return e.code
    except (TimeoutError, socket.timeout):
        return TIMEOUT
    except urllib.error.URLError as e:
        return TIMEOUT if isinstance(e.reason, (TimeoutError, socket.timeout)) else 0
    except Exception:
        return 0


def fetch(url: str) -> int:
    code = fetch_once(url)
    for _ in range(2):
        if code in (0, TIMEOUT, 429) or code >= 500:
            time.sleep(2)
            code = fetch_once(url)
        else:
            break
    return code


def github_repo(full: str) -> dict:
    last_exc: Exception | None = None
    for attempt in range(4):
        req = urllib.request.Request(
            f"https://api.github.com/repos/{full}",
            headers={"User-Agent": UA, "Accept": "application/vnd.github+json"},
        )
        tok = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
        if tok:
            req.add_header("Authorization", f"Bearer {tok}")
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.loads(r.read())
        except urllib.error.HTTPError as exc:
            last_exc = exc
            if exc.code in (429, 500, 502, 503, 504) and attempt < 3:
                time.sleep(2 ** attempt)
                continue
            raise
        except (TimeoutError, socket.timeout, urllib.error.URLError) as exc:
            last_exc = exc
            if attempt < 3:
                time.sleep(2 ** attempt)
                continue
            raise
    raise last_exc  # pragma: no cover


def expected_unknown_visible() -> None:
    """Guardrail used by tests: unknown status copy must not say clear."""
    for lang in ("en", "zh"):
        label = load_locale(lang)["ui"]["status_unknown"].lower()
        if "clear" in label or "已核 spdx" in label:
            raise AssertionError("unknown status label must not look clear")


def main() -> int:
    expected_unknown_visible()
    data = load_entries()
    errors, warnings = [], []
    targets = set()
    for e in data["entries"]:
        if e.get("repo_visibility") == "private":
            continue
        targets.add(e["url"])
        targets.add(e["license_source"])
        preview_url = (e.get("preview") or {}).get("url")
        if preview_url:
            targets.add(preview_url)
    excluded_urls = set()
    for item in load_excluded()["entries"]:
        if item["id"] in {"punchbox-video-studio"}:
            continue
        if item["url"].startswith("https://github.com/jammyfu/"):
            continue
        excluded_urls.add(item["url"])
        targets.add(item["url"])
    with ThreadPoolExecutor(8) as ex:
        results = dict(zip(sorted(targets), ex.map(fetch, sorted(targets))))
    for url, code in results.items():
        if code in (403, 429):
            warnings.append(f"{code} (bot-blocked?) {url}")
        elif code == TIMEOUT:
            warnings.append(f"timeout {url}")
        elif code == 0 or code >= 400:
            if url in excluded_urls and code == 404:
                warnings.append(f"excluded dead url {code} {url}")
            else:
                errors.append(f"{code or 'unreachable'} {url}")
    for e in data["entries"]:
        if e.get("repo_visibility") == "private":
            warnings.append(f"{e['id']}: skipped public reachability (repo_visibility=private)")
            continue
        m = GH.match(e["url"])
        if not m:
            continue
        try:
            repo = github_repo(m.group(1))
        except Exception as exc:  # noqa: BLE001
            errors.append(f"{e['id']}: GitHub API failed: {exc}")
            continue
        if repo.get("private"):
            errors.append(f"{e['id']}: repository is private but not labeled repo_visibility=private")
        if repo.get("archived"):
            warnings.append(f"{e['id']}: repository is archived")
        spdx = (repo.get("license") or {}).get("spdx_id") or "NONE"
        status = e.get("license_status")
        listed = e.get("license_spdx")
        if status == "unknown":
            if spdx not in {"NONE", "NOASSERTION", None}:
                errors.append(f"{e['id']}: GitHub now reports SPDX {spdx}; license_status=unknown is stale")
            if status == "clear":
                errors.append(f"{e['id']}: unknown cannot be clear")
            continue
        if status == "restrictive" and spdx in {"NOASSERTION", "NONE"}:
            continue
        if spdx == "NONE":
            errors.append(f"{e['id']}: GitHub reports no license, but license_status={status}")
        elif spdx != "NOASSERTION" and listed and spdx != listed:
            errors.append(f"{e['id']}: GitHub license {spdx} != listed SPDX {listed}")
        elif spdx != "NOASSERTION" and not listed and spdx not in (e.get("license") or ""):
            errors.append(f"{e['id']}: GitHub license {spdx} != listed {e['license']}")
        if status == "clear" and spdx in {"NONE", None}:
            errors.append(f"{e['id']}: cannot treat missing GitHub license as clear")
    for w in warnings:
        print("WARN:", w)
    for er in errors:
        print("ERROR:", er)
    print(f"Checked {len(results)} URLs; {len(errors)} errors, {len(warnings)} warnings.")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
