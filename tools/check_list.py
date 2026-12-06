#!/usr/bin/env python3
"""Offline catalog checks. Standard library only, no network, no telemetry."""
from __future__ import annotations

import re
import sys

from common import (
    ALLOWED_LICENSE_STATUS,
    ALLOWED_TABLES,
    ALLOWED_TYPES,
    ALLOWED_VISIBILITY,
    DENIED_PUBLIC_URLS,
    MEDIA_SUFFIXES,
    ROOT,
    TABLE_TYPE_RULES,
    VENDOR_DIR_NAMES,
    load_discovery,
    load_entries,
    load_excluded,
    load_prompts,
    norm_url,
)

CJK = re.compile(r"[\u4e00-\u9fff]")
OTHER_SCRIPTS = re.compile(r"[\u3040-\u30ff\uac00-\ud7af\u0400-\u04ff\u0600-\u06ff]")
BANNED = re.compile(r"crack|keygen|activator|warez|nulled|pirat", re.I)
TELEMETRY = re.compile(
    r"google-analytics|googletagmanager|gtag\(|plausible\.io|umami\.|mixpanel|posthog|sentry\.io|"
    r"hotjar|matomo|clarity\.ms|segment\.(com|io)|amplitude\.com|stats\.wp\.com|counter\.dev|visitor-badge|komarev",
    re.I,
)
TEXT_SUFFIXES = {".md", ".json", ".py", ".yml", ".yaml", ".txt", ".html", ".js", ".toml", ".svg"}
SKIP_TELEMETRY_SCAN = {"tools/check_list.py", "tests/test_catalog.py"}
REQUIRED = [
    "id",
    "name",
    "url",
    "type",
    "table",
    "license",
    "license_status",
    "license_source",
    "en",
    "zh",
    "repo_visibility",
]
CLEAR_LOOKING = re.compile(r"^(MIT|Apache-2\.0|BSD-3-Clause|CC-BY-4\.0|GPL-3\.0|CC0-1\.0)$")
PREVIEW_HOSTS = {"opengraph.githubassets.com", "repository-images.githubusercontent.com"}
PREVIEW_KINDS = {"github-og", "private-none"}


def check_entries(data: dict, errors: list[str]) -> None:
    tables = {t["id"] for t in data["tables"]}
    if tables != ALLOWED_TABLES:
        errors.append(f"tables must be exactly {sorted(ALLOWED_TABLES)}, got {sorted(tables)}")
    seen_ids, seen_urls = set(), set()
    for table in data["tables"]:
        if not any(e.get("table") == table["id"] for e in data["entries"]):
            errors.append(f"table {table['id']} has no entries")
    for e in data["entries"]:
        eid = e.get("id", "?")
        for k in REQUIRED:
            if e.get(k) in (None, ""):
                errors.append(f"{eid}: missing {k}")
        if e.get("type") not in ALLOWED_TYPES:
            errors.append(f"{eid}: bad type {e.get('type')}")
        if e.get("table") not in tables:
            errors.append(f"{eid}: unknown table {e.get('table')}")
        allowed = TABLE_TYPE_RULES.get(e.get("table"), set())
        if e.get("type") and e.get("table") and e["type"] not in allowed:
            errors.append(f"{eid}: type {e.get('type')} does not belong in table {e.get('table')}")
        if e.get("license_status") not in ALLOWED_LICENSE_STATUS:
            errors.append(f"{eid}: bad license_status {e.get('license_status')}")
        if e.get("repo_visibility") not in ALLOWED_VISIBILITY:
            errors.append(f"{eid}: bad repo_visibility {e.get('repo_visibility')}")
        if e.get("license_status") == "unknown" and CLEAR_LOOKING.match(str(e.get("license") or "")):
            errors.append(f"{eid}: license_status=unknown cannot use a clear SPDX id as license")
        if e.get("license_status") == "clear" and str(e.get("license")) in {"NO LICENSE", "License unknown", "unknown"}:
            errors.append(f"{eid}: license_status=clear cannot be used with an unknown license label")
        if e.get("license_status") == "unknown" and e.get("type") == "library" and e.get("table") != "library":
            errors.append(f"{eid}: unknown library should not pretend to be a skill; check table")
        for k in ("url", "license_source"):
            if e.get(k) and not str(e[k]).startswith("https://"):
                errors.append(f"{eid}: {k} must be https")
        if eid in seen_ids:
            errors.append(f"duplicate id {eid}")
        seen_ids.add(eid)
        u = norm_url(e.get("url", ""))
        if u in seen_urls:
            errors.append(f"duplicate link {e['url']}")
        seen_urls.add(u)
        if norm_url(e.get("url", "")) in {norm_url(x) for x in DENIED_PUBLIC_URLS}:
            errors.append(f"{eid}: denied private/non-redistributable url")
        if CJK.search(e.get("en", "")) or CJK.search(e.get("license", "")):
            errors.append(f"{eid}: English text contains Chinese")
        if not CJK.search(e.get("zh", "")):
            errors.append(f"{eid}: zh text has no Chinese")
        for k in ("name", "url", "en", "zh"):
            if BANNED.search(str(e.get(k, ""))):
                errors.append(f"{eid}: banned keyword in {k}")
        if e.get("table") == "skill" and "adjacent" in (e.get("categories") or []):
            errors.append(f"{eid}: design-adjacent category must not sit in the main skill table")
        if e.get("table") == "design-adjacent" and e.get("type") != "skill":
            errors.append(f"{eid}: design-adjacent rows are skills, not rewritten animation engines")
        if e.get("table") == "library" and e.get("type") == "skill":
            errors.append(f"{eid}: library row must not be typed as skill")
        if e.get("repo_visibility") == "private" and eid != "coderskills-video-bundle":
            errors.append(f"{eid}: unexpected private catalog row")
        if eid == "coderskills-video-bundle" and e.get("repo_visibility") != "private":
            errors.append("coderskills-video-bundle must stay labeled private")
        if eid == "guiji-renoise-remake":
            if e.get("license_status") != "unknown":
                errors.append("guiji-renoise-remake license_status must stay unknown")
            if e.get("asset_warning") != "no-commercial-demo-copy":
                errors.append("guiji-renoise-remake must keep the commercial-asset warning")
        if eid == "remotion" and e.get("license_status") != "restrictive":
            errors.append("remotion must stay license_status=restrictive")
        if eid == "mcp-for-blender" and not e.get("copyleft"):
            errors.append("mcp-for-blender must be labeled copyleft")
        preview = e.get("preview")
        if not isinstance(preview, dict):
            errors.append(f"{eid}: missing preview object")
        else:
            kind = preview.get("kind")
            url = preview.get("url")
            if kind not in PREVIEW_KINDS:
                errors.append(f"{eid}: bad preview.kind {kind}")
            if e.get("repo_visibility") == "private" or eid == "coderskills-video-bundle":
                if kind != "private-none":
                    errors.append(f"{eid}: private row must use preview.kind=private-none")
                if url:
                    errors.append(f"{eid}: private row must not hotlink a preview URL")
            else:
                if kind != "github-og":
                    errors.append(f"{eid}: public row must use GitHub social/OG preview")
                if not str(url or "").startswith("https://"):
                    errors.append(f"{eid}: public preview.url must be https")
                else:
                    host = str(url).split("/")[2]
                    if host not in PREVIEW_HOSTS:
                        errors.append(f"{eid}: preview host {host} is not an official GitHub social/OG host")
                if any(s in str(url or "").lower() for s in (".mp4", ".mov", ".mkv", ".webm")):
                    errors.append(f"{eid}: preview must not be a video file")
            if eid == "guiji-renoise-remake":
                u = str(url or "")
                if "raw.githubusercontent.com" in u or "/blob/" in u:
                    errors.append("guiji-renoise-remake preview must not vendor demo assets from that repo")
                host = u.split("/")[2] if u.startswith("https://") else ""
                if host not in PREVIEW_HOSTS:
                    errors.append("guiji-renoise-remake must use the official GitHub social/OG card only")


def check_excluded(errors: list[str]) -> None:
    excluded = load_excluded()
    main_urls = {norm_url(e["url"]) for e in load_entries()["entries"]}
    ids = {e["id"] for e in excluded["entries"]}
    for needed in ("vercel-labs-skills", "anthropics-skills", "ffmpeg-upstream", "punchbox-video-studio"):
        if needed not in ids:
            errors.append(f"excluded.json missing {needed}")
    for e in excluded["entries"]:
        if norm_url(e.get("url", "")) in main_urls:
            errors.append(f"excluded {e['id']} also appears in the main tables")
        if e["id"] == "punchbox-video-studio" and "private" not in (e.get("drop_reason") or "").lower():
            errors.append("punchbox-video-studio drop reason must mention private")


def check_readmes(data: dict, errors: list[str]) -> None:
    en = (ROOT / "README.md").read_text(encoding="utf-8")
    zh = (ROOT / "README.zh-CN.md").read_text(encoding="utf-8")
    if "README.zh-CN.md" not in en or "README.md" not in zh:
        errors.append("READMEs must link to each other")
    if "MEDIA_RIGHTS.md" not in en or "MEDIA_RIGHTS.md" not in zh:
        errors.append("READMEs must link MEDIA_RIGHTS.md")
    if "unknown / 存疑" not in en and "unknown / 存疑" not in en.replace(" /", "/"):
        if "unknown / 存疑" not in en:
            errors.append("English README must keep unknown / 存疑 visible")
    if "存疑 / unknown" not in zh:
        errors.append("Chinese README must keep 存疑 / unknown visible")
    if "restrictive" not in en.lower() and "Restrictive" not in en:
        errors.append("English README must label restrictive licenses")
    if "copyleft" not in en.lower():
        errors.append("English README must label GPL copyleft")
    if "private source" not in en.lower() and "currently private" not in en.lower():
        errors.append("English README must label the private CoderSkills source")
    if "| Preview |" not in en or "| 封面 |" not in zh:
        errors.append("READMEs must keep Preview / 封面 as the first table column")
    if "opengraph.githubassets.com" not in en and "repository-images.githubusercontent.com" not in en:
        errors.append("English README must hotlink official GitHub social/OG previews")
    if "](https://github.com/jammyfu/CoderSkills)" in en and "private source, no public preview" not in en.lower():
        errors.append("CoderSkills row must keep a labeled no-public-preview cell")
    for name, text in (("README.md", en), ("README.zh-CN.md", zh)):
        if "punchbox-video-studio" in text and "](https://github.com/jammyfu/punchbox-video-studio)" in text:
            errors.append(f"{name}: must not link private punchbox-video-studio as a catalog row")
        if re.search(r"^\| \[FFmpeg \(upstream\)\]\(https://ffmpeg\.org/\)", text, re.M):
            errors.append(f"{name}: upstream FFmpeg must not appear as a main-table row")
    en_body = en
    for label in ("简体中文", "繁體中文", "日本語", "한국어", "存疑"):
        en_body = en_body.replace(label, "")
    # status_unknown in English UI intentionally contains 存疑; already stripped.
    if CJK.search(en_body):
        errors.append("README.md contains Chinese outside the language switch / required 存疑 label")
    for eid in ("ffmpeg-skill", "anidoodle", "emilkowalski-skills", "hyperframes", "remotion", "unslop"):
        url = next(e["url"] for e in data["entries"] if e["id"] == eid)
        if url not in en or url not in zh:
            errors.append(f"missing {eid} url in README pair")


def check_media_tree(errors: list[str]) -> None:
    for p in ROOT.rglob("*"):
        rel = p.relative_to(ROOT).as_posix()
        if not p.is_file() or rel.startswith(".git/"):
            continue
        if p.suffix.lower() in MEDIA_SUFFIXES:
            errors.append(f"{rel}: third-party/commercial media binaries are forbidden")
        if p.name.lower() in {"ffmpeg", "libavcodec"} and p.is_file():
            errors.append(f"{rel}: do not vendor FFmpeg")
    for name in VENDOR_DIR_NAMES:
        if (ROOT / name).exists():
            errors.append(f"do not vendor {name} into this catalog")
    prompts = load_prompts()
    hero = load_entries()["discovery"]["hero"]
    if hero not in prompts["images"]:
        errors.append(f"{hero}: generated/original identity art has no prompt record")
    hero_path = ROOT / hero
    if not hero_path.exists():
        errors.append(f"{hero}: missing")
    img_dir = ROOT / "docs" / "images"
    if img_dir.exists():
        for p in sorted(img_dir.iterdir()):
            rel = p.relative_to(ROOT).as_posix()
            if p.is_file() and rel not in prompts["images"]:
                errors.append(f"{rel}: stored image without prompt/provenance")


def check_telemetry(errors: list[str]) -> None:
    for p in ROOT.rglob("*"):
        rel = p.relative_to(ROOT).as_posix()
        if not p.is_file() or rel.startswith(".git/") or rel in SKIP_TELEMETRY_SCAN:
            continue
        if p.suffix.lower() not in TEXT_SUFFIXES:
            continue
        m = TELEMETRY.search(p.read_text(encoding="utf-8", errors="ignore"))
        if m:
            errors.append(f"{rel}: telemetry/tracker pattern '{m.group(0)}'")


def check_license_files(errors: list[str]) -> None:
    license_text = (ROOT / "LICENSE").read_text(encoding="utf-8")
    if "CC0 1.0 Universal" not in license_text:
        errors.append("LICENSE must be CC0-1.0")
    if not (ROOT / "MEDIA_RIGHTS.md").exists():
        errors.append("MEDIA_RIGHTS.md is required")
    media = (ROOT / "MEDIA_RIGHTS.md").read_text(encoding="utf-8")
    for needle in ("commercial", "source", "CC0"):
        if needle.lower() not in media.lower():
            errors.append(f"MEDIA_RIGHTS.md missing {needle}")
    about = load_discovery()["description"]
    if "CC0" not in about:
        errors.append("discovery description should mention CC0 vs third-party licenses")


def run() -> list[str]:
    errors: list[str] = []
    data = load_entries()
    original = {
        "ffmpeg-skill",
        "anidoodle",
        "emilkowalski-skills",
        "guiji-renoise-remake",
        "open-game-skills",
        "coderskills-video-bundle",
        "mcp-for-blender",
        "hyperframes",
        "openscreen",
        "open-design",
        "money-printer-turbo",
        "remotion",
        "threejs",
        "real-esrgan",
        "unslop",
        "impeccable",
        "taste-skill",
        "hallmark",
    }
    ids = {e["id"] for e in data["entries"]}
    if len(data["entries"]) < 18:
        errors.append(f"expected at least the original 18 include entries, found {len(data['entries'])}")
    missing = sorted(original - ids)
    if missing:
        errors.append("missing original include entries: " + ", ".join(missing))
    check_entries(data, errors)
    check_excluded(errors)
    check_readmes(data, errors)
    check_media_tree(errors)
    check_telemetry(errors)
    check_license_files(errors)
    return errors


def main() -> int:
    errors = run()
    for e in errors:
        print("ERROR:", e)
    if errors:
        return 1
    d = load_entries()
    print(f"List checks passed: {len(d['entries'])} entries in {len(d['tables'])} tables.")
    return 0


if __name__ == "__main__":
    sys.path.insert(0, str(ROOT / "tools"))
    raise SystemExit(main())
