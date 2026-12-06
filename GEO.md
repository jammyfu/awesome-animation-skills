# Repository discovery: About, Topics and AI-readable sources

Updated: 2026-12-06. This is the repository's editorial metadata record, **not** a GitHub or search-engine configuration standard.

## Applied GitHub settings

- 目标仓库：`jammyfu/awesome-animation-skills`
- 一句话描述 (About)：`Curated agent skills and closely related tools for animation and short-form video. Directory is CC0; third-party projects keep their own licenses.`
- 主页链接 (Homepage URL)：unset. No separate live website is claimed.
- Topics:
  - awesome-list
  - agent-skills
  - animation
  - video-editing
  - ffmpeg
  - remotion
  - motion-graphics
  - mcp
  - claude-code
  - codex
  - cursor
  - cc0
- Status: About was set at repo creation and is kept. Intended Topics are listed above and in `data/discovery.json`. A write to the GitHub Topics API from this initialization environment returned 403, so a maintainer may still need to apply the 12 topics in the GitHub UI. Five-language navigation lives in README. Chinese blurb lives in `README.zh-CN.md`. The manifest is validated offline; it does not automatically change GitHub settings.

## Search intent and evidence

| Intent | Reader destination | Topic/phrase decision |
| --- | --- | --- |
| Find agent skills for animation / short video | Skill table first | agent-skills, animation, video-editing, motion-graphics |
| Find FFmpeg-oriented skills (not upstream FFmpeg) | FFmpeg Skill row | ffmpeg |
| Find Remotion as a library, not a skill | Library appendix | remotion |
| Find Blender MCP | MCP table | mcp |
| Find coding-agent install contexts | README + contributing | claude-code, codex, cursor |
| Find a curated list | Type-split tables | awesome-list |
| Find catalog reuse terms | LICENSE + MEDIA_RIGHTS | cc0 describes this list, not third-party projects |

These are intent-based editorial choices, not measured search-volume rankings. No keyword-volume, traffic or star-growth claim is made.

## README and GEO implementation

- Five-language summaries state what is indexed: agent skills plus closely related MCP / apps / libraries / models. Live counts come from `data/entries.json`.
- `llms.txt` is generated from the same dataset. It does not guarantee indexing or AI citations.
- No crawler directives, JSON-LD, canonical or hreflang tags are injected into README: this repository does not control github.com's HTML head. No tracking code, visitor badge, promotion posting or star automation was added.

## What this can and cannot establish

GitHub repository search uses name, description and topics by default. Topics are classification labels, not ranking guarantees. CC0 in About describes this directory, not Remotion, GPL projects, or media.

## 中文说明

About 保持一句英文。中文简介写在 `README.zh-CN.md`。Topics 来自目录真实内容，不把库标成 skill，也不把 CC0 说成第三方项目的许可。GEO.md 只是维护记录。
