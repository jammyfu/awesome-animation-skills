# Awesome Animation Skills

[English](README.md) · **简体中文** · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

<img src="docs/images/hero-animation-skills.webp" alt="Awesome Animation Skills 原创目录标识插画" width="1200">

本仓原创目录标识。不是第三方画面、产品截图或再分发成片。

18 条 · 6 张类型表 · 5 种语言。Skill 主表在前；库和模型放附表。

找 skill 或相关工具

[Skill (6)](#agent-skill动画--视频) · [MCP (1)](#mcp) · [应用 / 工具 (4)](#应用--工具部分附带-skill) · [库 (2)](#库不是-skill) · [模型 / 后期 (1)](#模型--后期) · [设计相邻 (4)](#设计相邻-skillui-审美--反-slop)

动画与短视频相关的 **Agent Skill** 精选目录，以及紧密相关的工具。按类型分表：库不是 skill。

目录正文和本仓自写文档/工具为 CC0。第三方项目源码、模型权重和媒体仍用各自许可。若有预览，只注明出处，不暗示再分发权。

禁止把未授权商业成片、原片或对照 MP4 放进本仓。只链源页。`license_status=unknown` 必须保持 **存疑 / unknown**，verify 不得把它当成已核清 SPDX。

## 目录

**[浏览表格](#agent-skill动画--视频)** · [参与贡献](CONTRIBUTING.md)

每张表内，公开 GitHub 条目按总星数排序（快照 2026-12-06）。星数是有日期的累计值，不是近期增长或质量。私有或非 GitHub 来源没有可比较的公开指标。

手机上可横向滑动表格，对比项目、许可和类型。

- [Agent Skill（动画 / 视频）](#agent-skill动画--视频) (6)
- [MCP](#mcp) (1)
- [应用 / 工具（部分附带 skill）](#应用--工具部分附带-skill) (4)
- [库（不是 skill）](#库不是-skill) (2)
- [模型 / 后期](#模型--后期) (1)
- [设计相邻 Skill（UI 审美 / 反 slop）](#设计相邻-skillui-审美--反-slop) (4)

## 收录规则

- 按类型分表。Skill、MCP、应用/工具、库、模型不混成一张「全是 skill」。
- 每条第三方项目标自己的 SPDX 或自定义许可。本仓 CC0 只覆盖目录编排，不覆盖它们的代码。
- 许可 unknown 必须保持存疑 / unknown。verify.py 不得把它当成 clear。
- 除点名的 CoderSkills 子集行（标明私有、不是公开安装源）外，不收私有仓。punchbox-video-studio 不进表。
- 不 vendor Three.js、FFmpeg、Remotion 或其他上游整树。不粘贴第三方 SKILL.md 正文。
- 许可与存在性于 2026-12-06 用 GitHub API 复核。条款会变，以源页为准。

## Agent Skill（动画 / 视频）

只收真正的 agent skill。库、应用和模型见后面的表，不混进本表。

| 项目 | 许可证 | 是什么 |
| --- | --- | --- |
| [emilkowalski/skills](https://github.com/emilkowalski/skills)<br><sub>只链源页（此处不复制预览）</sub><br><sub>Skill 路径: `skills/animate/SKILL.md`, `skills/choreograph/SKILL.md`, `skills/animation-performance/SKILL.md`, `skills/animation-vocabulary/SKILL.md`, `skills/improve-animations/SKILL.md`, `skills/review-animations/SKILL.md`, `skills/remove-animations/SKILL.md`</sub><br><sub>GitHub ★ 63,173</sub> | 可商用、可修改；保留必要版权与许可声明<br><sub>([MIT](https://github.com/emilkowalski/skills/blob/main/LICENSE))</sub> | 设计师/工程师向 skill 包：animate、choreograph、animation-performance/vocabulary、improve/review/remove-animations 等。偏 Web/UI 动效，不是 FFmpeg 剪辑。 |
| [FFmpeg Skill](https://github.com/kajisho5/ffmpeg-skill)<br><sub>只链源页（此处不复制预览）</sub><br><sub>Skill 路径: `SKILL.md`, `skills/ffmpeg-skill`</sub><br><sub>GitHub ★ 14,660</sub> | 可商用、可修改；保留必要版权与许可声明<br><sub>([MIT](https://github.com/kajisho5/ffmpeg-skill/blob/main/LICENSE))</sub> | 给 coding agent 用的本地视频剪辑 skill：41 个 FFmpeg 工具合同 + MCP；裁剪、字幕、 reframing、响度、平台导出，无云端密钥。 |
| [anidoodle](https://github.com/alexgreensh/anidoodle)<br><sub>只链源页（此处不复制预览）</sub><br><sub>Skill 路径: `skills/anidoodle/SKILL.md`</sub><br><sub>GitHub ★ 2,828</sub> | 可商用、可修改；保留必要版权与许可声明<br><sub>([Apache-2.0](https://github.com/alexgreensh/anidoodle/blob/main/LICENSE))</sub> | 把插画/循环动画/发布片写成可复现代码；Claude/Codex 插件形态，含 anidoodle SKILL.md 与引擎。 |
| [guiji-renoise-remake](https://github.com/10291124jcjc-dotcom/guiji-renoise-remake)<br><sub>只链源页（此处不复制预览）</sub><br><sub>⚠ 许可存疑（无 LICENSE）。禁止复制商业演示成片。</sub><br><sub>Skill 路径: `SKILL.md`</sub><br><sub>GitHub ★ 32</sub> | **存疑 / unknown**<br>存疑 / unknown：GitHub 上无 LICENSE 文件<br><sub>([NO LICENSE](https://github.com/10291124jcjc-dotcom/guiji-renoise-remake))</sub> | Codex + Renoise MCP 带货短视频复刻流程。无公开 LICENSE（许可存疑）。禁止把仓内他人商业原片/成片复制进本整理仓，只链源页。 |
| [open-game-skills](https://github.com/jammyfu/open-game-skills)<br><sub>只链源页（此处不复制预览）</sub><br><sub>Skill 路径: `skills/SKILL.md`, `skills/`</sub><br><sub>GitHub ★ 28</sub> | 可商用、可修改；保留必要版权与许可声明<br><sub>([MIT](https://github.com/jammyfu/open-game-skills/blob/main/LICENSE))</sub> | 用 coding agent 做游戏的可复用 skills（手感、战斗、相机、引擎适配等）与可运行示例。偏游戏动画/手感，与短视频剪辑不同轨。 |
| [CoderSkills (video / motion subset)](https://github.com/jammyfu/CoderSkills)<br><sub>只链源页（此处不复制预览）</sub><br><sub>⚠ 源仓目前为私有。此处只列出 skill 路径，不是公开安装源。</sub><br><sub>Skill 路径: `skills/plain-talk-ai-video`, `skills/punchbox-motion-authoring`, `skills/punchbox-element-authoring`, `skills/video-platform-ops`, `skills/drama-series-commentary-builder`, `skills/drama-subtitle-ocr`, `skills/kimi-drama-script`, `skills/viral-drama-voiceover-builder` (+2)</sub><br><sub>无比较用的公开星数</sub> | **源仓私有**<br>可商用、可修改；保留必要版权与许可声明<br><sub>([MIT](https://github.com/jammyfu/CoderSkills/blob/main/LICENSE))</sub> | jammyfu 生产级 Agent Skills 库中的视频/动效子集：plain-talk-ai-video、punchbox-motion/element-authoring、video-platform-ops、drama-*、transcript-timeline、scene-cards 等。源仓目前为私有，本行只点名路径，不是公开克隆入口。本整理仓与这些 skill 不是同一交付。 |

## MCP

MCP 服务 / 插件，不是 SKILL.md 技能包。

| 项目 | 许可证 | 是什么 |
| --- | --- | --- |
| [Blender MCP (mcp-for-blender)](https://github.com/ahujasid/mcp-for-blender)<br><sub>只链源页（此处不复制预览）</sub><br><sub>⚠ GPL-3.0 copyleft。与专有管线结合时需履行源码义务。</sub><br><sub>无 SKILL.md（不是 skill 包）</sub><br><sub>GitHub ★ 37,557</sub> | **copyleft**<br>Copyleft：分发受许可代码须按要求开源<br><sub>([GPL-3.0](https://github.com/ahujasid/mcp-for-blender/blob/main/LICENSE))</sub> | 社区 Blender 插件：用任意 LLM 经 MCP 操控 Blender 搭 3D 场景（非 Blender 官方）。GPL-3.0 copyleft。 |

## 应用 / 工具（部分附带 skill）

剪辑器、录屏应用和流水线。仓内可能带 skill，但项目本身不是 skill。

| 项目 | 许可证 | 是什么 |
| --- | --- | --- |
| [MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo)<br><sub>只链源页（此处不复制预览）</sub><br><sub>Skill 路径: `docs/skill/SKILL.md`</sub><br><sub>GitHub ★ 147,868</sub> | 可商用、可修改；保留必要版权与许可声明<br><sub>([MIT](https://github.com/harry0703/MoneyPrinterTurbo/blob/main/LICENSE))</sub> | 按主题/关键词自动化生成高清短视频的工作流工具；仓内 docs/skill/SKILL.md。类型是 tool，不是 skill。注意上游推广/赞助内容。 |
| [Open Design](https://github.com/nexu-io/open-design)<br><sub>只链源页（此处不复制预览）</sub><br><sub>Skill 路径: `design-templates`</sub><br><sub>GitHub ★ 111,269</sub> | 可商用、可修改；保留必要版权与许可声明<br><sub>([Apache-2.0](https://github.com/nexu-io/open-design/blob/main/LICENSE))</sub> | 本地优先的协作 AI 设计工作区，可做 motion/原型/站点/演示/图视频；含 design-templates 与贡献向 skills。是应用，勿整仓当单一 skill。 |
| [HyperFrames](https://github.com/heygen-com/hyperframes)<br><sub>只链源页（此处不复制预览）</sub><br><sub>Skill 路径: `skills/hyperframes`, `skills/reverse-any-video`, `skills/slideshow`, `skills/remotion-to-hyperframes`</sub><br><sub>GitHub ★ 96,546</sub> | 可商用、可修改；保留必要版权与许可声明<br><sub>([Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE))</sub> | 开源 AI 视频编辑器：写 HTML/动效后渲染 MP4；带 Claude/Codex/Cursor 插件与多套 agent skills。主体是工具，不是单一 skill。 |
| [OpenScreen](https://github.com/getopenscreen/openscreen)<br><sub>只链源页（此处不复制预览）</sub><br><sub>Skill 路径: `plugin/skills/openscreen-capture`, `plugin/skills/openscreen-demo`, `plugin/skills/openscreen-motion`, `plugin/skills/openscreen-effects`</sub><br><sub>GitHub ★ 8,925</sub> | 可商用、可修改；保留必要版权与许可声明<br><sub>([MIT](https://github.com/getopenscreen/openscreen/blob/main/LICENSE))</sub> | 开源 GPU 加速录屏/演示片工具（Win/macOS/Linux）；附 openscreen-capture/demo/motion/effects 等 agent skills。这是应用，不是 skill。 |

## 库（不是 skill）

动画 / 视频相关库的附表。不要把它们当成 agent skill。

| 项目 | 许可证 | 是什么 |
| --- | --- | --- |
| [Three.js](https://github.com/mrdoob/three.js)<br><sub>只链源页（此处不复制预览）</sub><br><sub>无 SKILL.md（不是 skill 包）</sub><br><sub>GitHub ★ 120,462</sub> | 可商用、可修改；保留必要版权与许可声明<br><sub>([MIT](https://github.com/mrdoob/three.js/blob/dev/LICENSE))</sub> | 浏览器端 JavaScript 3D 库（WebGL/WebGPU），动画相关基础设施。不是 agent skill。本仓不 vendor Three.js。 |
| [Remotion](https://github.com/remotion-dev/remotion)<br><sub>只链源页（此处不复制预览）</sub><br><sub>⚠ 限制性双许可：个人/小团队免费；超过规模阈值需 Company License。</sub><br><sub>Skill 路径: `.agents/skills`</sub><br><sub>GitHub ★ 77,973</sub> | **限制性许可**<br>限制性双许可：个人/小团队免费；超过规模阈值需 Company License<br><sub>([Remotion License (dual free/company)](https://github.com/remotion-dev/remotion/blob/main/LICENSE.md))</sub> | 用 React 程序化做视频。源码可见，但超规模营利公司需付费 Company License（限制性双许可）。GitHub SPDX 为 NOASSERTION。不是 skill。 |

## 模型 / 后期

超分 / 修复模型，不是 agent skill。

| 项目 | 许可证 | 是什么 |
| --- | --- | --- |
| [Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN)<br><sub>只链源页（此处不复制预览）</sub><br><sub>无 SKILL.md（不是 skill 包）</sub><br><sub>GitHub ★ 37,982</sub> | 可商用、可修改；保留必要版权与许可声明<br><sub>([BSD-3-Clause](https://github.com/xinntao/Real-ESRGAN/blob/master/LICENSE))</sub> | 实用图像/视频超分与修复算法实现。是模型/工具，不是 agent skill。上游较久未推（2024-08），但仍是常用后期项。 |

## 设计相邻 Skill（UI 审美 / 反 slop）

主战场是 UI 审美和反 AI slop，不是视频时间线引擎，也不写成「动画 skill」。

| 项目 | 许可证 | 是什么 |
| --- | --- | --- |
| [Taste Skill](https://github.com/Leonxlnx/taste-skill)<br><sub>只链源页（此处不复制预览）</sub><br><sub>⚠ 设计相邻：UI 审美 / 反 slop，不是视频时间线引擎。</sub><br><sub>Skill 路径: `skills/taste-skill/SKILL.md`</sub><br><sub>GitHub ★ 126,290</sub> | 可商用、可修改；保留必要版权与许可声明<br><sub>([MIT](https://github.com/Leonxlnx/taste-skill/blob/main/LICENSE))</sub> | 给 coding agent 装审美：艺术指导、参考图、浏览器检查，避免千篇一律 AI 页。不是动画引擎。 |
| [Impeccable](https://github.com/pbakaus/impeccable)<br><sub>只链源页（此处不复制预览）</sub><br><sub>⚠ 设计相邻：UI 审美 / 反 slop，不是视频时间线引擎。</sub><br><sub>Skill 路径: `.agents/skills/impeccable`</sub><br><sub>GitHub ★ 122,853</sub> | 可商用、可修改；保留必要版权与许可声明<br><sub>([Apache-2.0](https://github.com/pbakaus/impeccable/blob/main/LICENSE))</sub> | 给 coding agent 的设计词汇 skill：打磨/加胆/评审/审计，抓 AI slop；参考文档含 animate 等。主战场是 UI/设计，不是剪片。 |
| [Hallmark](https://github.com/Nutlope/hallmark)<br><sub>只链源页（此处不复制预览）</sub><br><sub>⚠ 设计相邻：UI 审美 / 反 slop，不是视频时间线引擎。</sub><br><sub>Skill 路径: `skills/hallmark/SKILL.md`</sub><br><sub>GitHub ★ 67,643</sub> | 可商用、可修改；保留必要版权与许可声明<br><sub>([MIT](https://github.com/Nutlope/hallmark/blob/main/LICENSE))</sub> | 反 AI slop 设计 skill，面向 Claude Code / Cursor / Codex。设计相邻，不是视频时间线引擎。 |
| [unslop](https://github.com/heydamir/unslop)<br><sub>只链源页（此处不复制预览）</sub><br><sub>⚠ 设计相邻：UI 审美 / 反 slop，不是视频时间线引擎。</sub><br><sub>Skill 路径: `skills/unslop/SKILL.md`</sub><br><sub>GitHub ★ 26,813</sub> | 可商用，须署名<br><sub>([CC-BY-4.0](https://github.com/heydamir/unslop/blob/main/LICENSE))</sub> | Claude skill：把看起来像 AI 乱生成的 UI 改成像样的设计界面。偏 UI/设计打磨，不是剪辑/动画引擎。 |

## 常见问题

### 这里全是 agent skill 吗？

不是。只有第一张表和「设计相邻」附表是 skill。MCP、应用/工具、库、模型都按实际类型标注。

### 本仓 CC0 等于把 Remotion 或别人的 SKILL.md 也 CC0 了？

不是。CC0 只覆盖本目录的文字、表格、文档和工具。请看每条链接的许可。Remotion 是免费+公司双许可；mcp-for-blender 是 GPL-3.0 copyleft。

### 能不能把 guiji-renoise-remake 的演示 MP4 拷进来？

不能。该行是流程参考，许可存疑。禁止把商业原片或对照视频放进本仓。

### CoderSkills 是私有仓为什么还出现？

清单要求点名视频/动效子集。该行列出路径并标明源仓私有，不是公开克隆入口。punchbox-video-studio 不收录。


## 主表故意不收

- [anthropics/skills](https://github.com/anthropics/skills) — 非动画/短视频专项；许可字段 API 为空需另核；不进主表。
- [FFmpeg (upstream)](https://ffmpeg.org/) — 巨型上游工具；与 kajisho5/ffmpeg-skill 分开。主表只收 skill/封装。
- `punchbox-video-studio` — 私有仓，无法作为公开整理条目再分发。

若你已经选好公开 skill 包，可用通用安装器如 [vercel-labs/skills](https://github.com/vercel-labs/skills)（`npx skills`）。它是安装器，不是动画目录，故不进主表。


## 致谢

体例对齐 jammyfu 其他公开整理仓。描述按一手来源重写，不粘贴第三方 SKILL.md 正文。

在 `data/entries.json` 增改条目，然后运行 `python3 tools/render_readme.py` 和 `python3 tools/verify.py`。见 [CONTRIBUTING.md](CONTRIBUTING.md)。

目录正文/结构与本仓自写文档/工具：[CC0-1.0](LICENSE)。该放弃**不**覆盖所链第三方源码、权重或媒体。媒体政策：[MEDIA_RIGHTS.md](MEDIA_RIGHTS.md)。
