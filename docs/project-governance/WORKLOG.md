# WORKLOG.md

## 2026-12-25 — Timed collection and quality gate

- Live-verified 33 candidate GitHub repos. Accepted 30 public rows after license/SKILL.md/type checks. Star snapshots dated 2026-12-25.
- Dropped 4 catalog rows that 404: `aipmandy/andy-video-skill`, `datongcfl/keynote-shorts-skill`, `datongcfl/graphite-shorts-skill`, `luckysonyu99/claymation-video-skill`.
- Repaired rename `acooldora/launch-video-skills` (MIT). Repaired licenses: mcp-video-editor and aeolus-reel AGPL-3.0 copyleft; web-tutorial-video MIT.
- Excluded community skill directories, a Three.js-vendoring aggregation, and `youichi-uda/blender-mcp-pro` (paid stub, no LICENSE). Did not merge.

## 2026-12-07 — Retry GitHub API 502 in check_links

- `tools/check_links.py` retries GitHub repo metadata on 429/5xx and timeouts. CI failed once on a live `lgarbayo/product-walkthrough-video` 502; the catalog row is unchanged.

## 2026-12-07 — Larger Preview / 封面 thumbnails

- Renderer `PREVIEW_IMG_WIDTH` is 220 (sibling table convention was 160; showcases gallery cells use 220). Regenerated five-language READMEs. Did not merge.

## 2026-12-07 — Codex P1 on PR #2

- raea: type/table `app` / `app-tool`; skill path `skills/raea/SKILL.md` (submodule of shinyobjectz/raea-skills). Did not keep the CLI docs page as a fake skill package.
- MoviePy: `license_status=clear`, MIT; removed api-only and paid-account copy. Regenerated READMEs. Did not merge.

## 2026-12-07 — Preview / 封面 column

- Added `preview` on every include row. Public GitHub repos hotlink `openGraphImageUrl` (official social/OG card). CoderSkills is `private-none` (no leaked screenshot). guiji-renoise-remake uses the GitHub default OG card only, not demo MP4s.
- Preview is the first table column in all five languages, generated from `data/entries.json` via `tools/render_readme.py`. Updated MEDIA_RIGHTS.md and image-prompts.md. Did not merge. Did not open a second PR.

## 2026-12-07 — PLAN-002 catalog expansion

- Imported the 2026-12-07 pr-ready candidate list (288 includes) into `data/entries.json` without rewriting the original 18 rows (including unslop / impeccable / taste-skill / hallmark as design-adjacent).
- Re-checked GitHub: 287 live public repos; dropped `phantontonyt/motion-design-skills` (HTTP 404). Did not add jammyfu/punchbox-video-studio. Did not recatalog ffmpeg.org or mrdoob/three.js.
- Mixed packs (`freshtechbro/claudedesignskills`, `lemonface0309/charles-skills`) catalog only the animation/video subset, same idea as the CoderSkills video-subset row.
- Unknown / NOASSERTION licenses stay `license_status=unknown`. `api-only` and AGPL restrictive rows kept as given. Star snapshots are not a quality ranking.
- Recorded parent-rejected meta lists in `data/excluded.json`. Regenerated five-language READMEs. Did not merge. Did not open a second PR.

## 2026-12-06 — PLAN-001 first catalog

- Re-verified live GitHub existence and SPDX for inventory `include=true` rows.
- Confirmed `guiji-renoise-remake` still has no LICENSE (`license_status=unknown`).
- Confirmed Remotion GitHub SPDX `NOASSERTION` (dual free/company).
- Confirmed `mcp-for-blender` GPL-3.0.
- Confirmed `jammyfu/CoderSkills` is private; listed as a named video/motion subset with a private label, not a public install target.
- Confirmed `jammyfu/punchbox-video-studio` stays excluded.
- Imported 18 entries into `data/entries.json`, generated five-language READMEs, added MEDIA_RIGHTS, playbook, CI, and `add-catalog-entry` skill.
- Did not merge. Did not create another repository. Did not change visibility.

## 2026-12-06 — README WebP hero

- Added original catalog identity WebP (`docs/images/hero-animation-skills.webp`, 1600×640) as the live README hero. Generation recorded in `data/image-prompts.json` (Codex CLI 0.162.1 built-in image_generation, model gpt-6.1-sol, date 2026-12-07).
- Left `docs/images/hero-timeline.svg` in the tree as a leftover asset; it is no longer the live README hero.
- Regenerated five-language READMEs via `tools/render_readme.py`. Did not merge. Did not open a new PR.

## 2026-12-06 — Codex review: en/zh source of truth

- Render now reads English and Simplified Chinese descriptions and link notes from the entry in `data/entries.json`, not the copies in `data/locales/en.json` / `zh.json`.
- Added tests that a modified entry description appears even when locale copies stay stale.
