# Awesome Animation Skills

**English** · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

<img src="docs/images/hero-animation-skills.webp" alt="Original catalog identity illustration for Awesome Animation Skills" width="1200">

Original catalog identity art. Not a third-party frame, product screenshot, or redistributed clip.

18 entries · 6 type tables · 5 languages. Skills first; libraries and models stay in their own appendices.

Find a skill or a related tool

[Skills (6)](#agent-skills-animation--video) · [MCP (1)](#mcp-servers) · [Apps / tools (4)](#apps-and-tools-some-ship-skills) · [Libraries (2)](#libraries-not-skills) · [Models / post (1)](#models--post-production) · [Design-adjacent (4)](#design-adjacent-skills-ui-taste--anti-slop)

Curated **agent skills** and closely related tools for animation and short-form video. Tables are split by type: a library is not a skill.

Directory text and this repository's own docs/tools are CC0. Third-party project source, model weights and media keep their own licenses. Previews, if any, credit the source and do not imply redistribution rights.

Do not copy unauthorized commercial footage, original ads, or comparison MP4s into this repository. Link the source. `license_status=unknown` stays **unknown / 存疑** and is never treated as a clear SPDX grant.

## Contents

**[Browse the tables](#agent-skills-animation--video)** · [Contribute](CONTRIBUTING.md)

Within each table, public GitHub rows sort by total stars (snapshot 2026-12-06). Stars are a dated cumulative count, not recent growth or quality. Private or non-GitHub sources have no comparable public metric.

On phones, swipe tables sideways to compare project, license and type.

- [Agent skills (animation / video)](#agent-skills-animation--video) (6)
- [MCP servers](#mcp-servers) (1)
- [Apps and tools (some ship skills)](#apps-and-tools-some-ship-skills) (4)
- [Libraries (not skills)](#libraries-not-skills) (2)
- [Models / post-production](#models--post-production) (1)
- [Design-adjacent skills (UI taste / anti-slop)](#design-adjacent-skills-ui-taste--anti-slop) (4)

## Inclusion rules

- Split by type. Skills, MCP, apps/tools, libraries and models stay in their own tables.
- Each third-party row shows its own SPDX or custom license. CC0 here is the catalog, not their code.
- Unknown licenses stay labeled unknown / 存疑. verify.py must not treat them as clear.
- No private-repo entries except the named CoderSkills subset row, which is labeled private and is not a public install target. punchbox-video-studio stays out.
- No vendoring of Three.js, FFmpeg, Remotion or other upstream trees. No third-party SKILL.md bodies pasted here.
- Licenses and existence were re-checked on 2026-12-06 via the GitHub API. Terms can change; follow the linked source.

## Agent skills (animation / video)

Only rows that are actually agent skills. Libraries, apps and models are in later tables.

| Project | License | What it is |
| --- | --- | --- |
| [emilkowalski/skills](https://github.com/emilkowalski/skills)<br><sub>Source page (no preview copied here)</sub><br><sub>Skill paths: `skills/animate/SKILL.md`, `skills/choreograph/SKILL.md`, `skills/animation-performance/SKILL.md`, `skills/animation-vocabulary/SKILL.md`, `skills/improve-animations/SKILL.md`, `skills/review-animations/SKILL.md`, `skills/remove-animations/SKILL.md`</sub><br><sub>GitHub ★ 63,173</sub> | Commercial use and modification; keep required notices<br><sub>([MIT](https://github.com/emilkowalski/skills/blob/main/LICENSE))</sub> | Designer/engineer skill pack: animate, choreograph, animation-performance/vocabulary, plus improve/review/remove-animations. Web/UI motion, not FFmpeg editing. |
| [FFmpeg Skill](https://github.com/kajisho5/ffmpeg-skill)<br><sub>Source page (no preview copied here)</sub><br><sub>Skill paths: `SKILL.md`, `skills/ffmpeg-skill`</sub><br><sub>GitHub ★ 14,660</sub> | Commercial use and modification; keep required notices<br><sub>([MIT](https://github.com/kajisho5/ffmpeg-skill/blob/main/LICENSE))</sub> | Local video-editing skill for coding agents: 41 FFmpeg tool contracts plus MCP. Cut, captions, reframing, loudness and platform export with no cloud keys. |
| [anidoodle](https://github.com/alexgreensh/anidoodle)<br><sub>Source page (no preview copied here)</sub><br><sub>Skill paths: `skills/anidoodle/SKILL.md`</sub><br><sub>GitHub ★ 2,828</sub> | Commercial use and modification; keep required notices<br><sub>([Apache-2.0](https://github.com/alexgreensh/anidoodle/blob/main/LICENSE))</sub> | Turns illustration, looped motion and launch videos into reproducible code. Ships as Claude/Codex plugins with an anidoodle SKILL.md and engine. |
| [guiji-renoise-remake](https://github.com/10291124jcjc-dotcom/guiji-renoise-remake)<br><sub>Source page (no preview copied here)</sub><br><sub>⚠ License unknown (no LICENSE). Do not copy commercial demo assets.</sub><br><sub>Skill paths: `SKILL.md`</sub><br><sub>GitHub ★ 32</sub> | **unknown / 存疑**<br>Unknown / 存疑: no LICENSE file on GitHub<br><sub>([NO LICENSE](https://github.com/10291124jcjc-dotcom/guiji-renoise-remake))</sub> | Codex + Renoise MCP workflow for commerce short-video remakes: check source/product, character sheets, quote, generate, side-by-side export. License unknown. Do not copy commercial demo assets from that repo. |
| [open-game-skills](https://github.com/jammyfu/open-game-skills)<br><sub>Source page (no preview copied here)</sub><br><sub>Skill paths: `skills/SKILL.md`, `skills/`</sub><br><sub>GitHub ★ 28</sub> | Commercial use and modification; keep required notices<br><sub>([MIT](https://github.com/jammyfu/open-game-skills/blob/main/LICENSE))</sub> | Reusable coding-agent skills for games: feel, combat, camera, engine adapters and runnable examples. Game animation, not short-form editing. |
| [CoderSkills (video / motion subset)](https://github.com/jammyfu/CoderSkills)<br><sub>Source page (no preview copied here)</sub><br><sub>⚠ Source repository is currently private. Skill paths named for maintainers; not a public install source.</sub><br><sub>Skill paths: `skills/plain-talk-ai-video`, `skills/punchbox-motion-authoring`, `skills/punchbox-element-authoring`, `skills/video-platform-ops`, `skills/drama-series-commentary-builder`, `skills/drama-subtitle-ocr`, `skills/kimi-drama-script`, `skills/viral-drama-voiceover-builder` (+2)</sub><br><sub>No comparable public star metric</sub> | **private source**<br>Commercial use and modification; keep required notices<br><sub>([MIT](https://github.com/jammyfu/CoderSkills/blob/main/LICENSE))</sub> | Named video/motion subset inside jammyfu's production Agent Skills library. The source repository is currently private, so this row names skill paths; it is not a public clone or install target. Not the same deliverable as this catalog. |

## MCP servers

Model Context Protocol servers and plugins, not SKILL.md packages.

| Project | License | What it is |
| --- | --- | --- |
| [Blender MCP (mcp-for-blender)](https://github.com/ahujasid/mcp-for-blender)<br><sub>Source page (no preview copied here)</sub><br><sub>⚠ GPL-3.0 copyleft. Combining this with proprietary pipelines has source-sharing obligations.</sub><br><sub>No SKILL.md (not a skill package)</sub><br><sub>GitHub ★ 37,557</sub> | **copyleft**<br>Copyleft: distributed covered code must remain open<br><sub>([GPL-3.0](https://github.com/ahujasid/mcp-for-blender/blob/main/LICENSE))</sub> | Community Blender addon: drive Blender over MCP from any LLM to build 3D scenes. Not official Blender. GPL-3.0 copyleft. |

## Apps and tools (some ship skills)

Video editors, capture apps and pipelines. They may include agent skills, but the project itself is not a skill.

| Project | License | What it is |
| --- | --- | --- |
| [MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo)<br><sub>Source page (no preview copied here)</sub><br><sub>Skill paths: `docs/skill/SKILL.md`</sub><br><sub>GitHub ★ 147,868</sub> | Commercial use and modification; keep required notices<br><sub>([MIT](https://github.com/harry0703/MoneyPrinterTurbo/blob/main/LICENSE))</sub> | Workflow tool that auto-builds HD short videos from a topic/keyword. Ships docs/skill/SKILL.md. Type=tool; promotional/sponsor content may appear upstream. |
| [Open Design](https://github.com/nexu-io/open-design)<br><sub>Source page (no preview copied here)</sub><br><sub>Skill paths: `design-templates`</sub><br><sub>GitHub ★ 111,269</sub> | Commercial use and modification; keep required notices<br><sub>([Apache-2.0](https://github.com/nexu-io/open-design/blob/main/LICENSE))</sub> | Local-first collaborative AI design workspace for motion, prototypes, sites, decks and graphic video. Includes design-templates and contribution skills. An app, not a single skill. |
| [HyperFrames](https://github.com/heygen-com/hyperframes)<br><sub>Source page (no preview copied here)</sub><br><sub>Skill paths: `skills/hyperframes`, `skills/reverse-any-video`, `skills/slideshow`, `skills/remotion-to-hyperframes`</sub><br><sub>GitHub ★ 96,546</sub> | Commercial use and modification; keep required notices<br><sub>([Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE))</sub> | Open-source AI video editor: write HTML/motion, render MP4. Ships Claude/Codex/Cursor plugins and agent skills (captions, changelog videos, motion doctrine). This row is a tool, not a skill. |
| [OpenScreen](https://github.com/getopenscreen/openscreen)<br><sub>Source page (no preview copied here)</sub><br><sub>Skill paths: `plugin/skills/openscreen-capture`, `plugin/skills/openscreen-demo`, `plugin/skills/openscreen-motion`, `plugin/skills/openscreen-effects`</sub><br><sub>GitHub ★ 8,925</sub> | Commercial use and modification; keep required notices<br><sub>([MIT](https://github.com/getopenscreen/openscreen/blob/main/LICENSE))</sub> | Open-source GPU-accelerated screen recorder / demo-video app (Windows/macOS/Linux) with openscreen-capture/demo/motion/effects agent skills. An app, not a skill. |

## Libraries (not skills)

Appendix of animation/video libraries. Do not treat these as agent skills.

| Project | License | What it is |
| --- | --- | --- |
| [Three.js](https://github.com/mrdoob/three.js)<br><sub>Source page (no preview copied here)</sub><br><sub>No SKILL.md (not a skill package)</sub><br><sub>GitHub ★ 120,462</sub> | Commercial use and modification; keep required notices<br><sub>([MIT](https://github.com/mrdoob/three.js/blob/dev/LICENSE))</sub> | JavaScript 3D library for the browser (WebGL/WebGPU). Animation infrastructure, not an agent skill. This catalog does not vendor Three.js. |
| [Remotion](https://github.com/remotion-dev/remotion)<br><sub>Source page (no preview copied here)</sub><br><sub>⚠ Restrictive dual license: free for individuals/small orgs; Company License required above the size threshold.</sub><br><sub>Skill paths: `.agents/skills`</sub><br><sub>GitHub ★ 77,973</sub> | **restrictive**<br>Restrictive dual license: free for individuals/small orgs; Company License above the size threshold<br><sub>([Remotion License (dual free/company)](https://github.com/remotion-dev/remotion/blob/main/LICENSE.md))</sub> | Programmatic video with React. Source is visible, but for-profit orgs above the free-license size need a paid Company License. GitHub SPDX is NOASSERTION. Not a skill. |

## Models / post-production

Restoration and super-resolution models, not agent skills.

| Project | License | What it is |
| --- | --- | --- |
| [Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN)<br><sub>Source page (no preview copied here)</sub><br><sub>No SKILL.md (not a skill package)</sub><br><sub>GitHub ★ 37,982</sub> | Commercial use and modification; keep required notices<br><sub>([BSD-3-Clause](https://github.com/xinntao/Real-ESRGAN/blob/master/LICENSE))</sub> | Practical image/video super-resolution and restoration. A model/tool, not an agent skill. Upstream last pushed 2024-08; still a common post step. |

## Design-adjacent skills (UI taste / anti-slop)

These improve UI taste and fight generic AI look. They are not video timeline engines and are not listed as animation skills.

| Project | License | What it is |
| --- | --- | --- |
| [Taste Skill](https://github.com/Leonxlnx/taste-skill)<br><sub>Source page (no preview copied here)</sub><br><sub>⚠ Design-adjacent: UI taste / anti-slop, not a video timeline engine.</sub><br><sub>Skill paths: `skills/taste-skill/SKILL.md`</sub><br><sub>GitHub ★ 126,290</sub> | Commercial use and modification; keep required notices<br><sub>([MIT](https://github.com/Leonxlnx/taste-skill/blob/main/LICENSE))</sub> | Installs taste for coding agents: art direction, references, browser checks, less generic AI pages. Not an animation engine. |
| [Impeccable](https://github.com/pbakaus/impeccable)<br><sub>Source page (no preview copied here)</sub><br><sub>⚠ Design-adjacent: UI taste / anti-slop, not a video timeline engine.</sub><br><sub>Skill paths: `.agents/skills/impeccable`</sub><br><sub>GitHub ★ 122,853</sub> | Commercial use and modification; keep required notices<br><sub>([Apache-2.0](https://github.com/pbakaus/impeccable/blob/main/LICENSE))</sub> | Design-vocabulary skill for coding agents: polish, courage, review, audit, catch AI slop. References include animate. UI/design, not film editing. |
| [Hallmark](https://github.com/Nutlope/hallmark)<br><sub>Source page (no preview copied here)</sub><br><sub>⚠ Design-adjacent: UI taste / anti-slop, not a video timeline engine.</sub><br><sub>Skill paths: `skills/hallmark/SKILL.md`</sub><br><sub>GitHub ★ 67,643</sub> | Commercial use and modification; keep required notices<br><sub>([MIT](https://github.com/Nutlope/hallmark/blob/main/LICENSE))</sub> | Anti-AI-slop design skill for Claude Code / Cursor / Codex. Design-adjacent, not a video timeline engine. |
| [unslop](https://github.com/heydamir/unslop)<br><sub>Source page (no preview copied here)</sub><br><sub>⚠ Design-adjacent: UI taste / anti-slop, not a video timeline engine.</sub><br><sub>Skill paths: `skills/unslop/SKILL.md`</sub><br><sub>GitHub ★ 26,813</sub> | Commercial use; credit required<br><sub>([CC-BY-4.0](https://github.com/heydamir/unslop/blob/main/LICENSE))</sub> | Claude skill that rewrites AI-looking UI into credible interface design. UI taste, not a video editor. |

## Questions

### Is everything here an agent skill?

No. Only the first table and the design-adjacent appendix are skills. MCP, apps/tools, libraries and models are labeled as such.

### Does CC0 on this repo relicense Remotion or a SKILL.md?

No. CC0 covers this catalog's text, tables, docs and tools. Follow each project's linked license. Remotion is a dual free/company license. mcp-for-blender is GPL-3.0 copyleft.

### Can I copy demo MP4s from guiji-renoise-remake?

No. That row is a process reference with an unknown license. Do not copy commercial source footage or comparison videos into this repo.

### Why is CoderSkills listed if the repo is private?

The inventory asked for a named video/motion subset. The row lists skill paths and marks the source private. It is not a public clone target. punchbox-video-studio is excluded.


## Intentionally not in the main tables

- [anthropics/skills](https://github.com/anthropics/skills) — Official general skills repo, not an animation/short-video catalog. License field empty on GitHub. Stay out of main tables.
- [FFmpeg (upstream)](https://ffmpeg.org/) — Giant upstream encoder. Catalog the kajisho5/ffmpeg-skill wrapper, not FFmpeg itself as a skill.
- `punchbox-video-studio` — Private repository. Must not appear as a public catalog entry.

To install a public skill package you already chose, a generic installer such as [vercel-labs/skills](https://github.com/vercel-labs/skills) (`npx skills`) can help. It is an installer, not an animation catalog, so it stays out of the tables.


## Credits

This catalog follows the public collection style of jammyfu's other lists. Descriptions are rewritten from primary sources; we do not copy third-party SKILL.md bodies.

Add or edit a row in `data/entries.json`, then run `python3 tools/render_readme.py` and `python3 tools/verify.py`. See [CONTRIBUTING.md](CONTRIBUTING.md).

Catalog text/structure and this repo's own docs/tools: [CC0-1.0](LICENSE). That grant does **not** cover linked third-party source, weights or media. Media policy: [MEDIA_RIGHTS.md](MEDIA_RIGHTS.md).
