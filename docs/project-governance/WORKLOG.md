# WORKLOG.md

## 2026-12-06 — PLAN-001 first catalog

- Re-verified live GitHub existence and SPDX for inventory `include=true` rows.
- Confirmed `guiji-renoise-remake` still has no LICENSE (`license_status=unknown`).
- Confirmed Remotion GitHub SPDX `NOASSERTION` (dual free/company).
- Confirmed `mcp-for-blender` GPL-3.0.
- Confirmed `jammyfu/CoderSkills` is private; listed as a named video/motion subset with a private label, not a public install target.
- Confirmed `jammyfu/punchbox-video-studio` stays excluded.
- Imported 18 entries into `data/entries.json`, generated five-language READMEs, added MEDIA_RIGHTS, playbook, CI, and `add-catalog-entry` skill.
- Did not merge. Did not create another repository. Did not change visibility.

## 2026-12-06 — Codex review: en/zh source of truth

- Render now reads English and Simplified Chinese descriptions and link notes from the entry in `data/entries.json`, not the copies in `data/locales/en.json` / `zh.json`.
- Added tests that a modified entry description appears even when locale copies stay stale.
