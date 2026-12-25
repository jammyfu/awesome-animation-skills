# CURRENT_PLAN.md

## Plan ID

PLAN-003

## Goal

Run the 2026-12-25 timed collection and quality-gate pass: live-verify candidate public rows, repair dead links and stale licenses in the current catalog, add qualified new entries via `data/entries.json`, regenerate five-language READMEs, open one PR against main (do not merge).

## Current Focus

Timed collection intake plus catalog maintenance: skills, MCP, apps/tools and libraries, with type-split tables unchanged.

## In Scope

- Deduplicate against `data/entries.json` and `data/excluded.json`
- Live-verify GitHub existence, SPDX, SKILL.md paths and star snapshots dated 2026-12-25
- Add qualified public rows; drop dead URLs; record independent rejects in `data/excluded.json`
- Locales (zh-TW / ja / ko), `tools/render_readme.py`, `tools/verify.py`, `tools/check_links.py`
- Keep unknown / NOASSERTION licenses visibly unknown; label GPL/AGPL copyleft and Remotion-class custom TOS as restrictive

## Out of Scope

- Merging to main
- Creating another repository or flipping visibility
- Recataloging ffmpeg.org or mrdoob/three.js
- Adding jammyfu/punchbox-video-studio
- Relabeling unslop / impeccable / taste-skill / hallmark as animation skills
- Copying commercial videos, fonts, or third-party SKILL.md bodies
- Changing GitHub Actions schedules or daily collect routines
- Editing, closing or merging existing open PRs

## Tasks

- [x] Deduplicate against `data/entries.json` and `data/excluded.json`
- [x] Re-verify GitHub existence, SPDX, and SKILL.md paths for the 2026-12-25 candidate list
- [x] Add qualified public rows with type-split tables and five-language blurbs
- [x] Drop dead `aipmandy/andy-video-skill`, `datongcfl/keynote-shorts-skill`, `datongcfl/graphite-shorts-skill`, `luckysonyu99/claymation-video-skill`
- [x] Repair renamed `acooldora/launch-motion-library` → `acooldora/launch-video-skills` (now MIT)
- [x] Repair stale licenses: `aiseo-virtualabdigital/mcp-video-editor` AGPL-3.0, `dirty1234dirty-dev/aeolus-reel` AGPL-3.0, `chilingling/web-tutorial-video` MIT
- [x] Record meta/aggregation/paid-storefront drops in `data/excluded.json`
- [x] Run `python3 tools/render_readme.py`, `python3 tools/verify.py`, `python3 tools/check_links.py`
- [ ] Open one PR against main; do not merge

## Verification

- `python3 tools/verify.py`
- `python3 tools/check_links.py`

## Next Candidates

- Daily collection via `playbooks/timed-collection-prompt.md` (PR, do not merge)
- If CoderSkills becomes public, relabel that subset row
