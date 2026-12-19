# CURRENT_PLAN.md

## Plan ID

PLAN-003

## Goal

Run the 2026-12-19 timed collection and quality gate from current `main`: add qualified public animation/short-video rows found since PR #11 (2026-12-15), repair live dead links / license drift on existing main rows, regenerate five-language READMEs, open one PR against main (do not merge).

## Current Focus

Phase 2 coverage: 48–96 hour scout (skills, MCP, apps/tools, libraries, models). Type/table stay as given. Design-adjacent four stay design-adjacent.

## In Scope

- Search GitHub `topic:agent-skills`, SKILL.md leads, and closely related MCP / app / tool / library / model
- Deduplicate against `data/entries.json`, `data/excluded.json`, and open PRs #4–#12 (read-only)
- Repair main-row URL/license drift that is still live
- Locales (zh-TW / ja / ko), `tools/render_readme.py`, `tools/verify.py`, `tools/check_links.py`
- Keep unknown / NOASSERTION licenses visibly unknown

## Out of Scope

- Merging to main
- Creating another repository or flipping visibility
- Recataloging ffmpeg.org or mrdoob/three.js
- Adding jammyfu/punchbox-video-studio
- Relabeling unslop / impeccable / taste-skill / hallmark as animation skills
- Copying commercial videos, fonts, or third-party SKILL.md bodies
- Commenting on, closing, or merging already-open PRs
- Changing GitHub Actions schedules or daily collect routines

## Tasks

- [x] Deduplicate against `data/entries.json`, `data/excluded.json`, and open PRs #4–#12
- [x] Re-verify GitHub existence, SPDX, and SKILL.md paths
- [x] Import new public rows with type-split tables and five-language blurbs
- [x] Repair transferred/renamed/license-changed main rows
- [x] Drop dead `aipmandy/andy-video-skill` (404) into `data/excluded.json`
- [x] Run `python3 tools/render_readme.py`, `python3 tools/verify.py`, `python3 tools/check_links.py`
- [ ] Open one PR against main; do not merge

## Verification

- `python3 tools/verify.py`
- `python3 tools/check_links.py`

## Next Candidates

- Daily collection via `playbooks/timed-collection-prompt.md` (PR, do not merge)
- If CoderSkills becomes public, relabel that subset row
