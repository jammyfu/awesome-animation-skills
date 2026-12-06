# CURRENT_PLAN.md

## Plan ID

PLAN-001

## Goal

Replace the placeholder README with the first public catalog: 18 include entries, five-language READMEs, CC0 + MEDIA_RIGHTS, verify.py green, PR against main (do not merge).

## Current Focus

First catalog import and discoverability harness (README / GEO / llms.txt / Topics).

## In Scope

- `data/entries.json` as source of truth and generated READMEs
- Type-split tables; unknown/restrictive/copyleft/private labels
- Playbook for timed collection; CI that runs verify.py
- In-repo `add-catalog-entry` skill for contributing a row

## Out of Scope

- Merging to main
- Creating another repository or flipping visibility
- Vendoring upstream code or commercial demo media
- Treating this catalog as `video-platform-ops` / `plain-talk-ai-video`

## Tasks

- [x] Re-verify live GitHub licenses for the 18 include rows
- [x] Import entries with correct types/tables
- [x] Generate five-language READMEs and catalog docs
- [x] Add MEDIA_RIGHTS, playbook, CI, contribute skill
- [ ] Open PR against main; do not merge

## Verification

- `python3 tools/verify.py`
- `python3 tools/check_links.py`

## Next Candidates

- Daily collection via `playbooks/timed-collection-prompt.md` (PR, do not merge)
- If CoderSkills becomes public, relabel that subset row
