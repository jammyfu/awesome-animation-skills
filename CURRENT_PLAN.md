# CURRENT_PLAN.md

## Plan ID

PLAN-002

## Goal

Import the 2026-12-07 parent-merged, quality-filtered candidate list (pr-ready.json) into the catalog: add new public animation/video rows via `data/entries.json`, regenerate five-language READMEs, keep the original 18 include entries unchanged, open one PR against main (do not merge).

## Current Focus

Phase 2 coverage: vetted batch intake of skills, MCP, apps/tools, libraries and models. Type/table stay as given. Design-adjacent four stay design-adjacent.

## In Scope

- Add pr-ready includes that are still live, public, on-topic, and not already listed
- Record independent drops (dead URL, duplicate, missing SKILL.md, off-topic) in `data/excluded.json` and the PR body
- Locales (zh-TW / ja / ko), `tools/render_readme.py`, `tools/verify.py`, `tools/check_links.py`
- Keep unknown / NOASSERTION licenses visibly unknown

## Out of Scope

- Merging to main
- Creating another repository or flipping visibility
- Recataloging ffmpeg.org or mrdoob/three.js
- Adding jammyfu/punchbox-video-studio
- Relabeling unslop / impeccable / taste-skill / hallmark as animation skills
- Copying commercial videos, fonts, or third-party SKILL.md bodies
- Changing GitHub Actions schedules or daily collect routines

## Tasks

- [x] Deduplicate against `data/entries.json` and `data/excluded.json`
- [x] Re-verify GitHub existence, SPDX, and SKILL.md paths
- [x] Import new rows with type-split tables and five-language blurbs
- [x] Drop dead `phantontonyt/motion-design-skills` (404) and record the reason
- [x] Run `python3 tools/render_readme.py`, `python3 tools/verify.py`, `python3 tools/check_links.py`
- [x] Open one PR against main; do not merge
- [x] Add Preview / 封面 as the first include-table column (official GitHub social/OG hotlinks; CoderSkills unlabeled-private cell)
- [x] Codex P1 on PR #2: classify raea as app-tool with `skills/raea/SKILL.md`; MoviePy `license_status=clear` MIT (not api-only)
- [x] Enlarge Preview / 封面 table thumbnails to width 220 via the renderer

## Verification

- `python3 tools/verify.py`
- `python3 tools/check_links.py`

## Next Candidates

- Daily collection via `playbooks/timed-collection-prompt.md` (PR, do not merge)
- If CoderSkills becomes public, relabel that subset row
