"""Shared helpers. Standard library only, no network, no telemetry."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "entries.json"
EXCLUDED = ROOT / "data" / "excluded.json"
DISCOVERY = ROOT / "data" / "discovery.json"
PROMPTS = ROOT / "data" / "image-prompts.json"
LOCALES = ROOT / "data" / "locales"

ALLOWED_TYPES = {"skill", "mcp", "app", "tool", "library", "model"}
ALLOWED_TABLES = {"skill", "mcp", "app-tool", "library", "model", "design-adjacent"}
ALLOWED_LICENSE_STATUS = {"clear", "unknown", "restrictive", "api-only"}
ALLOWED_VISIBILITY = {"public", "private"}
TABLE_TYPE_RULES = {
    "skill": {"skill"},
    "mcp": {"mcp"},
    "app-tool": {"app", "tool"},
    "library": {"library"},
    "model": {"model"},
    "design-adjacent": {"skill"},
}
DENIED_PUBLIC_URLS = {
    "https://github.com/jammyfu/punchbox-video-studio",
}
MEDIA_SUFFIXES = {".mp4", ".mov", ".mkv", ".avi", ".webm", ".m4v", ".gif"}
VENDOR_DIR_NAMES = {"three.js", "threejs", "ffmpeg", "remotion", "node_modules"}


def load_entries() -> dict:
    return json.loads(DATA.read_text(encoding="utf-8"))


def load_excluded() -> dict:
    return json.loads(EXCLUDED.read_text(encoding="utf-8"))


def load_discovery() -> dict:
    return json.loads(DISCOVERY.read_text(encoding="utf-8"))


def load_prompts() -> dict:
    return json.loads(PROMPTS.read_text(encoding="utf-8"))


def load_locale(lang: str) -> dict:
    return json.loads((LOCALES / f"{lang}.json").read_text(encoding="utf-8"))


def included_entries(data: dict | None = None) -> list[dict]:
    data = data or load_entries()
    return list(data["entries"])


def entries_for_table(table_id: str, data: dict | None = None) -> list[dict]:
    rows = [e for e in included_entries(data) if e["table"] == table_id]

    def sort_key(e: dict) -> tuple:
        private = e.get("repo_visibility") != "public"
        stars = e.get("stars_observed")
        missing = stars is None or private
        return (missing, -(stars or 0), e["id"])

    return sorted(rows, key=sort_key)


def norm_url(url: str) -> str:
    u = url.lower().split("#")[0].rstrip("/")
    return u.replace("://www.", "://")
