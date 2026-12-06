---
name: add-catalog-entry
description: Use when adding, editing, or reviewing a row in awesome-animation-skills. Walk through data/entries.json fields, type-split tables, license_status (including unknown/存疑), MEDIA_RIGHTS, and verify.py. Do not use this skill to produce videos or to treat this catalog as video-platform-ops / plain-talk-ai-video.
---

# Add a catalog entry

You are editing a **curated catalog**, not shipping a video skill. The source of truth is `data/entries.json`. Generated READMEs must not be edited by hand.

## Non-triggers

- Implementing `plain-talk-ai-video`, `video-platform-ops`, Remotion compositions, or FFmpeg graphs
- Copying third-party `SKILL.md` bodies into this repo
- Adding private repositories such as `jammyfu/punchbox-video-studio`
- Pushing collection commits to `main` or merging the PR

## Workflow

1. Read `AGENTS.md`, `MEDIA_RIGHTS.md`, `CONTRIBUTING.md`, and the current `data/entries.json`.
2. Deduplicate against existing `id` / `url` and `data/excluded.json`.
3. Re-verify the live GitHub repo: public, not archived, SPDX or explicit unknown.
4. Choose `type` and `table` from reality:
   - `skill` table: agent skills for animation/video
   - `design-adjacent`: UI taste / anti-slop skills (never rewrite as animation engines)
   - `mcp`, `app-tool`, `library`, `model`: not skills
5. Fill required fields: `id, name, url, type, table, license, license_spdx, license_status, license_source, has_skill_md, skill_paths, repo_visibility, en, zh`.
6. If there is no LICENSE, set `license` to `NO LICENSE` and `license_status` to `unknown`. Do not mark it `clear`.
7. Link skill paths; do not paste SKILL.md prose. Do not copy commercial MP4s.
8. Translate new ids in `data/locales/zh-TW.json`, `ja.json`, `ko.json`. Refresh `source_sha256` only after reviewing translations.
9. Run:

```bash
python3 tools/render_readme.py
python3 tools/verify.py
python3 tools/check_links.py
```

10. Open a PR against `main`. Do not merge.

## Scoring (self-check)

- Requirement fit: correct table/type, no private junk
- License honesty: unknown stays 存疑
- Rights: source-link only unless MEDIA_RIGHTS allows a preview
- Verify: `tools/verify.py` exits 0
