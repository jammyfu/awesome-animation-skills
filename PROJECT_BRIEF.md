# PROJECT_BRIEF.md

## 项目名称

- 仓库名：`awesome-animation-skills`（公开仓；用户明确要求公开，禁止改私有）
- 展示名：`Awesome Animation Skills`

## 一句话定义

awesome 风格的动画 / 短视频 **Agent Skill** 目录：按真实类型分表，附紧密相关的 MCP、应用/工具、库与后期模型，每条带地址、自身许可证和用途。

## 为什么要做

- 帖子与搜索会把剪辑 skill、MCP、React 视频库、超分模型和 UI 审美 skill 混成「全是 skill」。
- 做短视频 / 动效的 agent 工作流需要一份可核对许可、不托管他人成片的公开入口。

## 需求依据

- 用户确认：jammyfu 下公开开源仓，不要私有，不要另开第二仓。
- 体例对齐 `awesome-game-assets`、`awesome-ai-model-showcases`。
- 脚手架参考 jammyfu/CoderSkills 的 `project-blueprint`、`git-project-harness`；仓内可选 `skill-lab-builder` 只写「如何贡献一条目录条目」。
- 本仓不是 `video-platform-ops` / `plain-talk-ai-video` 的生产交付。

## 首期目标

- 18 条 inventory `include=true` 条目，按 Skill / MCP / App+Tool / Library / Model / 设计相邻 分表。
- 五语 README 由 `data/entries.json` 生成。
- CC0 目录许可 + `MEDIA_RIGHTS.md`；`license_status=unknown` 保持存疑。
- CI 跑 `tools/verify.py`；联网时跑 `tools/check_links.py`。
- 内容走 PR，不合 main。

## 非首期范围

- 不托管任何第三方媒体或上游源码树。
- 不做独立网站、搜索或统计。
- 不把 UI 审美 skill 改写成动画引擎。
