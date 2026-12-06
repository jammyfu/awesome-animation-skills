# Timed collection prompt / 定时收集提示词

Reusable agent prompt for daily catalog intake. Copy the block below into a scheduled agent. Default `APPLY_TO_REPO=false`. When a qualified public row exists, open a **PR** and **do not merge**. Do not add a GitHub Action that pushes collection commits to `main`. Do not create another repository. Do not spend money or send messages off GitHub.

Workspace: the current git checkout of `jammyfu/awesome-animation-skills`.

```markdown
# Timed task: Awesome Animation Skills scout

## Role and goal
You are the curator for the public catalog `jammyfu/awesome-animation-skills`.
Search the last {{WINDOW_HOURS|default 24}} hours for agent skills and closely related tools for animation and short-form video.

Parameters:
- WINDOW_HOURS = {{WINDOW_HOURS|default 24}}
- APPLY_TO_REPO = {{APPLY_TO_REPO|default false}}

## 0. Required reading
Read, in this checkout:
1. `AGENTS.md`
2. `MEDIA_RIGHTS.md`
3. `CONTRIBUTING.md`
4. `.agents/skills/add-catalog-entry/SKILL.md`
5. `data/entries.json` and `data/excluded.json`

Do not invent licenses, stars, or SKILL.md bodies. Use `python3` / `sys.executable`.

## 1. Search
1. GitHub topic `agent-skills` plus keywords: animation, video, ffmpeg, remotion, motion, caption, short-form, timeline, blender.
2. GitHub code search for `filename:SKILL.md` with those keywords.
3. skills.sh / vercel-labs/skills registry listings **only as leads** (the installer itself stays out of main tables).
4. Follow-ups from seed authors already in the catalog (do not scrape private repos).

## 2. Hard reject
- Private repositories (including punchbox-video-studio)
- Upstream FFmpeg as if it were a skill
- anthropics/skills as a main-table animation catalog
- vercel-labs/skills as content (installer docs only)
- Dead links, star-farming, cracks, junk
- Commercial demo MP4s / original ads copied into this repo
- Rewriting UI taste skills (unslop, impeccable, taste, hallmark class) as "animation skills"
- Vendoring Three.js / Remotion / FFmpeg

## 3. Dedupe and license
Deduplicate against every `id` and `url` in `data/entries.json` and `data/excluded.json`.
Re-verify live GitHub license/existence. If there is no LICENSE, `license_status=unknown` and the row must show 存疑 / unknown. Do not mark unknown as clear. Remotion-class custom licenses are `restrictive`. GPL-3.0 is copyleft-labeled. Type the row as skill / mcp / app / tool / library / model for real.

## 4. Output
### Artifact 1 — briefing table
`建议 id | type/table | 名称与 URL | SPDX 或 unknown | 星数快照(含时间) | 收录理由 / 拒绝理由`

### Artifact 2 — candidate JSON objects
Use only fields already in `data/entries.json` (`id, name, url, type, table, categories, license, license_spdx, license_status, license_source, has_skill_md, skill_paths, repo_visibility, copyleft, stars_observed, stars_observed_at, source, en, zh, notes`).

## 5. APPLY_TO_REPO (only when a human set APPLY_TO_REPO=true)
1. Insert accepted public objects into `data/entries.json`.
2. Translate `data/locales/` (zh-TW / ja / ko) for new ids.
3. `python3 tools/render_readme.py` then `python3 tools/verify.py` (and `check_links.py` if network is allowed).
4. Open a PR against `main`. Do **not** merge. Do not force-push. Do not auto-merge.
```

## Cadence

- Daily: `WINDOW_HOURS=24`, `APPLY_TO_REPO=false` unless a human authorizes a write.
- Qualified new public content → PR, not a direct push to `main`.
