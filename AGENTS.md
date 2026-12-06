# AGENTS.md

## Working Rules

- `CURRENT_PLAN.md` is the only current execution entry point; `MASTER_PLAN.md` is the roadmap; `TODO_BACKLOG.md` holds candidates.
- `data/entries.json` is the single source of truth. English and Simplified Chinese descriptions (`en` / `zh`) and `link_note` text are read from the entry when rendering; `data/locales/` holds UI copy plus Traditional Chinese, Japanese and Korean translations. Never hand-edit generated README/catalog files (`README.md`, `README.zh-CN.md`, `README.zh-TW.md`, `README.ja.md`, `README.ko.md`, `docs/catalog*.md`) or `llms.txt` / `docs/image-prompts.md`; run `python3 tools/render_readme.py`.
- Maintain English, Simplified Chinese, Traditional Chinese (Taiwan), Japanese and Korean. Every entry needs URL, license, `license_status`, and a complete description in all five languages. `data/locales/` holds translations; update them when English sources change. Run `tools/check_locales.py`; never refresh source hashes without reviewing translations. Use natural Taiwan terminology (專案、程式碼、授權、檔案), not mechanical character conversion.
- Split tables by `type` / `table`. Do not present libraries, apps, MCP servers or models as if they were skills. Design-adjacent skills stay in their appendix and must not be rewritten as animation/timeline engines.
- Verify licenses for real: GitHub API `license` / `spdx_id` for public repos. `license_status=unknown` stays visibly unknown / 存疑; `verify.py` and `check_links.py` must not treat it as clear. Restrictive dual-licenses (Remotion) and GPL copyleft stay labeled. No pirated, cracked or star-farmed repos. Never make up data.
- Private repositories: do not add punchbox-video-studio or other private apps. The CoderSkills video/motion subset may appear only as a named, labeled-private row of skill paths, not as a public install target.
- Media: do not copy unauthorized commercial footage, original ads, comparison MP4s, or third-party SKILL.md bodies into this repo. Do not vendor Three.js, FFmpeg, Remotion or other upstream trees. Rows link to the source page; display is not a redistribution grant. See `MEDIA_RIGHTS.md`.
- Zero telemetry: no analytics, trackers, counters or visitor badges.
- Always run `python3 tools/verify.py` (offline) and `python3 tools/check_links.py` (network) before claiming completion.
- Changes go through a PR; do not push catalog content to `main` directly. Do not merge unless a human asks. Do not create another repository. Do not flip visibility to private.

## Owner-required presentation

- Keep type-grouped comparison tables in all five READMEs and catalogs. Do not replace tables with cards to claim mobile responsiveness.
- For narrow screens, reduce column count and use GitHub's native table scrolling. Keep project/source, license evidence and description.
- Keep the original catalog identity hero. It is not a third-party frame or product screenshot.

## Catalog vs production skills

- This repository is an awesome catalog. It is not `video-platform-ops`, `plain-talk-ai-video`, or a video studio.
- In-repo `.agents/skills/add-catalog-entry` teaches how to add a catalog row. It is not the catalog itself.
