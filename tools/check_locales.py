#!/usr/bin/env python3
"""Require complete localizations and reject silent source-text drift."""
from __future__ import annotations

import hashlib
import json
import re
import sys

from common import ROOT, load_entries, load_locale
from render_readme import LOCALES, locale, render, render_catalog


def source_digest() -> str:
    data = load_entries()
    loc_en = locale("en")
    source = {
        "entries": {
            e["id"]: {key: e.get(key) for key in ("en", "name", "table", "type", "license", "license_status", "url")}
            for e in data["entries"]
        },
        "tables": {t["id"]: t["en"] for t in data["tables"]},
        "ui": loc_en["ui"],
        "rules": loc_en["rules"],
    }
    return hashlib.sha256(json.dumps(source, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def validate_locale(lang: str, loc: dict) -> list[str]:
    data = load_entries()
    errors = []
    expected_entries = {e["id"] for e in data["entries"]}
    expected_tables = {t["id"] for t in data["tables"]}
    expected_notes = {e["id"] for e in data["entries"] if e.get("link_note")}
    expected_licenses = {e["license"] for e in data["entries"]}
    if set(loc.get("entries", {})) != expected_entries:
        errors.append(f"{lang}: entries keys do not match source")
    if set(loc.get("tables", {})) != expected_tables:
        errors.append(f"{lang}: tables keys do not match source")
    if set(loc.get("link_notes", {})) != expected_notes:
        errors.append(f"{lang}: link_notes keys do not match source")
    if set(loc.get("license_summaries", {})) != expected_licenses:
        errors.append(f"{lang}: license_summaries keys do not match source")
    for key, values in (
        ("entries", loc.get("entries", {})),
        ("tables", loc.get("tables", {})),
        ("link_notes", loc.get("link_notes", {})),
        ("license_summaries", loc.get("license_summaries", {})),
    ):
        for item, value in values.items():
            if not value or (isinstance(value, str) and re.search(r"\bTODO\b|\bTBD\b|TRANSLATE_ME", value)):
                errors.append(f"{lang}: incomplete {key}/{item}")
            if isinstance(value, str) and ("\n" in value or re.search(r"(?<!\\)\|", value)):
                errors.append(f"{lang}: unsafe table text {key}/{item}")
    script = {"ja": r"[\u3040-\u30ff]", "ko": r"[\uac00-\ud7af]", "zh-TW": r"[\u4e00-\u9fff]"}[lang]
    for field in ("entries", "tables", "link_notes", "license_summaries"):
        for eid, value in loc.get(field, {}).items():
            if not isinstance(value, str) or not re.search(script, value):
                errors.append(f"{lang}: untranslated {field}/{eid}")
    ui = loc.get("ui", {})
    for key in ("intro", "blurb", "browse", "sort_note", "mobile", "status_unknown", "warn_line"):
        if not re.search(script, ui.get(key, "")):
            errors.append(f"{lang}: untranslated ui/{key}")
    unknown = ui.get("status_unknown", "")
    if "unknown" not in unknown.lower() and "存疑" not in unknown:
        errors.append(f"{lang}: status_unknown must stay visibly unknown/存疑")
    if loc.get("source_sha256") != source_digest():
        errors.append(f"{lang}: source changed; review translations and refresh source_sha256")
    return errors


def main() -> int:
    errors: list[str] = []
    for lang in ("zh-TW", "ja", "ko"):
        try:
            errors += validate_locale(lang, load_locale(lang))
        except (OSError, ValueError) as exc:
            errors.append(str(exc))
    if not errors:
        data = load_entries()
        urls = {e["url"] for e in data["entries"]}
        for lang, (_, suffix) in LOCALES.items():
            for text in (render(lang), render_catalog(lang)):
                found = set(re.findall(r"\]\((https://github\.com/[^)]+)\)", text))
                if not urls <= found:
                    missing = sorted(urls - found)
                    errors.append(f"{lang}: catalog missing urls {missing}")
                for _, other in LOCALES.values():
                    if other != suffix and f"{other}.md)" not in text:
                        errors.append(f"{lang}: missing language navigation {other}")
    print("\n".join(errors) if errors else "Five-language coverage and source-drift checks passed.")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.path.insert(0, str(ROOT / "tools"))
    raise SystemExit(main())
