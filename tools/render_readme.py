#!/usr/bin/env python3
"""Render five-language README/catalog files from data/*.json.

Usage:
  python3 tools/render_readme.py          # write files
  python3 tools/render_readme.py --check  # fail if files are out of date
"""
from __future__ import annotations

import re
import sys
from functools import lru_cache

from common import (
    ROOT,
    entries_for_table,
    load_discovery,
    load_entries,
    load_excluded,
    load_locale,
    load_prompts,
)

LOCALES = {
    "en": ("English", ""),
    "zh": ("简体中文", ".zh-CN"),
    "zh-TW": ("繁體中文", ".zh-TW"),
    "ja": ("日本語", ".ja"),
    "ko": ("한국어", ".ko"),
}

# Table-cell thumbnail. Sibling catalogs (awesome-game-assets, reverse-engineering-atlas)
# use 160; awesome-ai-model-showcases gallery cells use 220. 220 is clearly larger on
# GitHub without becoming a hero (heroes stay 900–1200).
PREVIEW_IMG_WIDTH = 220


@lru_cache(maxsize=None)
def locale(lang: str) -> dict:
    result = load_locale(lang)
    if lang in ("en", "zh"):
        data = load_entries()
        result = dict(result)
        result["entries"] = {e["id"]: e[lang] for e in data["entries"]}
        result["link_notes"] = {
            e["id"]: e["link_note"][lang] for e in data["entries"] if e.get("link_note")
        }
        result["tables"] = {t["id"]: t[lang] for t in data["tables"]}
    return result


def language_nav(lang: str, stem: str) -> str:
    return " · ".join(
        f"**{name}**" if code == lang else f"[{name}]({stem}{suffix}.md)"
        for code, (name, suffix) in LOCALES.items()
    )


def anchor(title: str) -> str:
    out = []
    for ch in title.lower():
        if ch.isalnum():
            out.append(ch)
        elif ch in " -":
            out.append("-")
    return "".join(out)


def license_badge(entry: dict, loc: dict) -> str:
    bits = []
    status = entry["license_status"]
    if status == "unknown":
        bits.append(f'**{loc["ui"]["status_unknown"]}**')
    elif status == "restrictive":
        bits.append(f'**{loc["ui"]["status_restrictive"]}**')
    elif status == "api-only":
        bits.append(f'**{loc["ui"]["status_api_only"]}**')
    if entry.get("copyleft"):
        bits.append(f'**{loc["ui"]["status_copyleft"]}**')
    if entry.get("repo_visibility") == "private":
        bits.append(f'**{loc["ui"]["status_private"]}**')
    return " · ".join(bits)


def license_cell(entry: dict, lang: str) -> str:
    loc = locale(lang)
    summary = loc["license_summaries"][entry["license"]]
    badge = license_badge(entry, loc)
    prefix = f"{badge}<br>" if badge else ""
    label = entry["license"].replace("|", "\\|")
    return f"{prefix}{summary}<br><sub>([{label}]({entry['license_source']}))</sub>"


def preview_cell(entry: dict, lang: str) -> str:
    loc = locale(lang)
    preview = entry.get("preview") or {}
    kind = preview.get("kind")
    if kind == "private-none" or entry.get("repo_visibility") == "private":
        return loc["ui"]["preview_private"]
    url = preview.get("url") or ""
    if not url:
        return loc["ui"]["preview_missing"]
    name = (
        entry["name"]
        .replace("|", " ")
        .replace('"', "")
        .replace("<", "")
        .replace(">", "")
        .replace("\n", " ")
    )
    credit = loc["ui"]["preview_credit_github_custom" if preview.get("custom") else "preview_credit_github_og"]
    return (
        f'<a href="{entry["url"]}">'
        f'<img src="{url}" width="{PREVIEW_IMG_WIDTH}" alt="{name} preview"></a>'
        f"<br><sub>{credit}</sub>"
    )


def project_cell(entry: dict, lang: str) -> str:
    loc = locale(lang)
    name = entry["name"].replace("|", "\\|")
    lines = [f"[{name}]({entry['url']})"]
    lines.append(f'<br><sub>{loc["ui"]["source_link"]}</sub>')
    note = link_note_text(entry, lang)
    if note:
        lines.append(f"<br><sub>⚠ {note}</sub>")
    paths = entry.get("skill_paths") or []
    if lang == "en":
        display_paths = [p for p in paths if not re.search(r"[\u4e00-\u9fff]", p)]
    else:
        display_paths = paths
    if display_paths:
        shown = ", ".join(f"`{p}`" for p in display_paths[:8])
        extra = "" if len(display_paths) <= 8 else f" (+{len(display_paths) - 8})"
        hidden = len(paths) - len(display_paths)
        if hidden:
            extra = (extra + f" (+{hidden} non-Latin path" + ("s" if hidden != 1 else "") + ")").strip()
        lines.append(f'<br><sub>{loc["ui"]["skill_paths"]}: {shown}{extra}</sub>')
    elif paths:
        lines.append(f'<br><sub>{loc["ui"]["skill_paths"]}: non-Latin paths on the source page</sub>')
    elif not entry.get("has_skill_md"):
        lines.append(f'<br><sub>{loc["ui"]["no_skill"]}</sub>')
    stars = entry.get("stars_observed")
    private = entry.get("repo_visibility") != "public"
    if stars is not None and not private:
        lines.append("<br><sub>" + loc["ui"]["stars"].format(n=f"{stars:,}") + "</sub>")
    else:
        lines.append(f'<br><sub>{loc["ui"]["unknown_heat"]}</sub>')
    return "".join(lines)


def link_note_text(entry: dict, lang: str) -> str | None:
    if lang in ("en", "zh"):
        note = (entry.get("link_note") or {}).get(lang)
        return note or None
    return locale(lang).get("link_notes", {}).get(entry["id"])


def desc_cell(entry: dict, lang: str) -> str:
    if lang in ("en", "zh"):
        return entry[lang]
    return locale(lang)["entries"][entry["id"]]


def render_table(table_id: str, lang: str) -> list[str]:
    data = load_entries()
    loc = locale(lang)
    heading = loc["tables"][table_id]
    note = loc["table_notes"][table_id]
    rows = entries_for_table(table_id, data)
    lines = ["", f"## {heading}", "", note, "", loc["ui"]["cols"], "| --- | --- | --- | --- |"]
    for entry in rows:
        desc = desc_cell(entry, lang).replace("|", "\\|")
        lines.append(
            f"| {preview_cell(entry, lang)} | {project_cell(entry, lang)} | {license_cell(entry, lang)} | {desc} |"
        )
    if not rows:
        lines.append("| — | — | — | — |")
    return lines


def render_faq(lang: str) -> list[str]:
    loc = locale(lang)
    lines = ["", loc["ui"]["faq_heading"], ""]
    for question, answer in loc["faq"]:
        lines.extend([f"### {question}", "", answer, ""])
    return lines


def render_excluded(lang: str) -> list[str]:
    loc = locale(lang)
    excluded = load_excluded()["entries"]
    lines = ["", loc["ui"]["excluded_h"], ""]
    for item in excluded:
        reason = item["drop_reason"] if lang == "en" else item.get("drop_reason_zh") or item["drop_reason"]
        if item["id"] == "vercel-labs-skills":
            continue
        if item["id"] == "punchbox-video-studio":
            lines.append(f"- `{item['name']}` — {reason}")
        else:
            lines.append(f"- [{item['name']}]({item['url']}) — {reason}")
    lines += ["", loc["ui"]["install_note"], ""]
    return lines


def render_reader_routes(lang: str) -> list[str]:
    data = load_entries()
    spec = load_discovery()
    loc_disc = spec["locales"][lang]
    loc = locale(lang)
    links = []
    for table_id, label in zip(spec["routes"], loc_disc["route_labels"]):
        count = sum(1 for e in data["entries"] if e["table"] == table_id)
        heading = loc["tables"][table_id]
        links.append(f"[{label} ({count})](#{anchor(heading)})")
    summary = loc_disc["summary"].format(entries=len(data["entries"]), tables=len(data["tables"]))
    return [summary, "", loc_disc["heading"], "", " · ".join(links), ""]


def render_body(lang: str, homepage: bool) -> str:
    data = load_entries()
    loc = locale(lang)
    t = loc["ui"]
    suffix = LOCALES[lang][1]
    nav_stem = "README" if homepage else "catalog"
    lines: list[str] = [t["catalog_title"] if not homepage else t["title"], "", language_nav(lang, nav_stem), ""]
    if homepage:
        lines += [
            f'<img src="{data["discovery"]["hero"]}" alt="{t["hero_alt"]}" width="1200">',
            "",
            t["hero_caption"],
            "",
        ]
        lines += render_reader_routes(lang)
    else:
        lines += [f'[{t["back"]}](README{suffix}.md)', ""]
    lines += [t["intro"], "", t["blurb"], "", t["warn_line"], "", t["contents"], ""]
    lines += [
        f'**[{t["browse"]}](#{anchor(locale(lang)["tables"][data["tables"][0]["id"]])})** · [{t["contribute_label"]}](CONTRIBUTING.md)',
        "",
        t["sort_note"].format(date=data["verified_on"]),
        "",
        t["mobile"],
        "",
    ]
    for table in data["tables"]:
        heading = locale(lang)["tables"][table["id"]]
        count = sum(1 for e in data["entries"] if e["table"] == table["id"])
        lines.append(f"- [{heading}](#{anchor(heading)}) ({count})")
    lines += ["", t["rules_h"], ""]
    lines += [f"- {r.format(date=data['verified_on'])}" for r in loc["rules"]]
    for table in data["tables"]:
        lines += render_table(table["id"], lang)
    lines += render_faq(lang)
    lines += render_excluded(lang)
    lines += ["", t["credits_h"], "", t["credits"], "", t["contrib"], "", t["license"], ""]
    text = "\n".join(lines)
    if not homepage:
        for name in tuple("README" + suffix + ".md" for _, suffix in LOCALES.values()) + (
            "CONTRIBUTING.md",
            "LICENSE",
            "MEDIA_RIGHTS.md",
        ):
            text = text.replace("](" + name + ")", "](../" + name + ")")
        text = text.replace('src="docs/images/', 'src="images/')
    return text


def render(lang: str) -> str:
    return render_body(lang, homepage=True)


def render_catalog(lang: str) -> str:
    return render_body(lang, homepage=False)


def render_llms() -> str:
    data = load_entries()
    repo = "https://github.com/" + load_discovery()["repository"]
    lines = [
        "# Awesome Animation Skills",
        "",
        f"> A curated directory of {len(data['entries'])} animation and short-form-video agent skills and closely related tools, split into {len(data['tables'])} type tables, in English, Simplified Chinese, Traditional Chinese (Taiwan), Japanese and Korean. A library or app is not a skill.",
        "",
        "## Scope and use rights",
        "",
        "CC0 applies to this catalog's text, tables, docs and tools. It does not relicense third-party source, model weights or media. Unknown licenses stay unknown. Remotion uses a dual free/company license. mcp-for-blender is GPL-3.0 copyleft. Do not copy commercial demo footage into this repository.",
        "",
        "## Language entry points",
        "",
    ]
    for lang, (label, suffix) in LOCALES.items():
        lines.append(f"- [{label} overview]({repo}/blob/main/README{suffix}.md)")
        lines.append(f"- [{label} catalog]({repo}/blob/main/docs/catalog{suffix}.md)")
    lines += ["", "## Tables", ""]
    loc = locale("en")
    for table in data["tables"]:
        count = sum(1 for e in data["entries"] if e["table"] == table["id"])
        lines.append(f"- {loc['tables'][table['id']]}: {count}")
    lines += [
        "",
        "## Data and provenance",
        "",
        f"- [Source dataset]({repo}/blob/main/data/entries.json)",
        f"- [Excluded from main tables]({repo}/blob/main/data/excluded.json)",
        f"- [Localization files]({repo}/tree/main/data/locales)",
        f"- [Contributing]({repo}/blob/main/CONTRIBUTING.md)",
        f"- [List license]({repo}/blob/main/LICENSE): CC0 for catalog text only",
        f"- [Media rights]({repo}/blob/main/MEDIA_RIGHTS.md)",
        "",
        "## Interpretation limits",
        "",
        "GitHub stars are a dated cumulative snapshot, not recent growth. The Preview column hotlinks official GitHub social/OG cards; display is not a media reuse grant. Private sources are labeled and are not public install targets. This file is optional navigation for tools that choose to read it. It does not guarantee indexing, search ranking or AI citations.",
        "",
    ]
    return "\n".join(lines)


def render_prompts() -> str:
    p = load_prompts()
    lines = [
        "# Image prompts / 配图说明",
        "",
        "The hero in `docs/images/` is original catalog identity art for this list. The catalog **Preview / 封面** column hotlinks each public GitHub repository's official social / Open Graph card (GitHub-generated default card or a maintainer-uploaded social preview). Those images are not copied into this repository. A table preview credits the source and is not a redistribution license. Private rows (CoderSkills) show a labeled empty cell instead of a leaked screenshot. Do not copy commercial demo MP4s or ads here, including from guiji-renoise-remake.",
        "",
        "`docs/images/` 里的头图是本目录原创标识。主表 **封面 / Preview** 列热链各公开 GitHub 仓的官方 social / Open Graph 卡（GitHub 默认卡片或维护者上传的 social preview），不把第三方预览文件存进本仓。表内展示只注明出处，不等于再分发许可。私有行（CoderSkills）用标明「无公开预览」的空单元格，不泄露私有截图。禁止把商业演示 MP4/广告拷进本仓，包括 guiji-renoise-remake。",
        "",
        f"- Tool / 工具: {p['tool']}",
        *([f"- Model / 模型: {p['model']}"] if p.get("model") else []),
        f"- Date / 日期: {p['date']}",
        f"- Style / 风格: {p['style']}",
        "",
        "| File | Prompt |",
        "| --- | --- |",
    ]
    for f, prompt in p["images"].items():
        lines.append(f"| `{f}` | {prompt} |")
    lines.append("")
    return "\n".join(lines)


OUTPUTS = {
    "docs/image-prompts.md": render_prompts,
    "llms.txt": render_llms,
}

for code, (_, suffix) in LOCALES.items():
    OUTPUTS["README" + suffix + ".md"] = lambda code=code: render(code)
    OUTPUTS["docs/catalog" + suffix + ".md"] = lambda code=code: render_catalog(code)


def main() -> int:
    check = "--check" in sys.argv
    stale = []
    for name, fn in OUTPUTS.items():
        path = ROOT / name
        content = fn()
        if not content.endswith("\n"):
            content += "\n"
        if check:
            if not path.exists() or path.read_text(encoding="utf-8") != content:
                stale.append(name)
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
            print(f"wrote {name}")
    if stale:
        print("Out of date (run python3 tools/render_readme.py): " + ", ".join(stale))
        return 1
    if check:
        print("Generated files are up to date.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
