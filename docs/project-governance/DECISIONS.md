# DECISIONS.md

## 2026-12-06

### 公开仓 + CC0 目录许可

- 用户明确要求公开开源仓，禁止改私有、禁止另开第二仓。
- 清单文字/结构与本仓自写文档、工具用 CC0-1.0（对齐 awesome-game-assets）。
- CC0 不覆盖所链第三方源码、模型权重、媒体。

### 按类型分表

- Skill 主表、MCP、App/Tool、Library 附表、Model/后期、设计相邻附表分开。
- 禁止把 Three.js / Remotion / Real-ESRGAN / HyperFrames 写成 skill。
- 设计相邻四项（unslop / impeccable / taste-skill / hallmark）保持「UI 审美 / 反 slop」，不改写成动画 skill。

### 未知许可与限制性许可

- `license_status=unknown` 必须在目录里显示存疑 / unknown；verify 不得当成 clear。
- Remotion 标 restrictive 双许可；mcp-for-blender 标 GPL-3.0 copyleft。

### 私有仓

- punchbox-video-studio 不进公开目录。
- CoderSkills 视频/动效子集按清单要求点名路径，并标明源仓目前私有，不是公开安装源。

### 媒体与 vendor

- 默认 source-link only。禁止拷贝商业成片、对照 MP4、第三方 SKILL.md 长文。
- 不 vendor Three.js / FFmpeg / Remotion。

### README 即内容

- README 由 `data/entries.json` 生成。内容变更走 PR，不直接推 main，不合并除非用户要求。
