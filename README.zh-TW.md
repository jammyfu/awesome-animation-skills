# Awesome Animation Skills

[English](README.md) · [简体中文](README.zh-CN.md) · **繁體中文** · [日本語](README.ja.md) · [한국어](README.ko.md)

<img src="docs/images/hero-animation-skills.webp" alt="Awesome Animation Skills 原創目錄識別插畫" width="1200">

本倉原創目錄識別。不是第三方畫面、產品截圖或再散布成片。

18 條 · 6 張類型表 · 5 種語言。Skill 主表在前；函式庫與模型放附表。

找 skill 或相關工具

[Skill (6)](#agent-skill動畫--影片) · [MCP (1)](#mcp-伺服器) · [應用 / 工具 (4)](#應用--工具部分附帶-skill) · [函式庫 (2)](#函式庫不是-skill) · [模型 / 後製 (1)](#模型--後製) · [設計相鄰 (4)](#設計相鄰-skillui-品味--反-slop)

動畫與短影音相關的 **Agent Skill** 精選目錄，以及緊密相關的工具。依類型分表：函式庫不是 skill。

目錄正文與本倉自寫文件／工具為 CC0。第三方專案原始碼、模型權重與媒體仍用各自授權。若有預覽，只註明出處，不暗示再散布權。

禁止把未授權商業成片、原片或對照 MP4 放進本倉。只連來源頁。`license_status=unknown` 必須保持 **存疑 / unknown**，verify 不得把它當成已核清 SPDX。

## 目錄

**[瀏覽表格](#agent-skill動畫--影片)** · [參與貢獻](CONTRIBUTING.md)

每張表內，公開 GitHub 條目依總星數排序（快照 2026-12-06）。星數是有日期的累計值，不是近期成長或品質。私有或非 GitHub 來源沒有可比較的公開指標。

手機上可橫向滑動表格，比較專案、授權與類型。

- [Agent Skill（動畫 / 影片）](#agent-skill動畫--影片) (6)
- [MCP 伺服器](#mcp-伺服器) (1)
- [應用 / 工具（部分附帶 skill）](#應用--工具部分附帶-skill) (4)
- [函式庫（不是 skill）](#函式庫不是-skill) (2)
- [模型 / 後製](#模型--後製) (1)
- [設計相鄰 Skill（UI 品味 / 反 slop）](#設計相鄰-skillui-品味--反-slop) (4)

## 收錄規則

- 依類型分表。Skill、MCP、應用／工具、函式庫、模型不混成一張「全是 skill」。
- 每條第三方專案標自己的 SPDX 或自訂授權。本倉 CC0 只覆蓋目錄編排，不覆蓋它們的程式碼。
- 授權 unknown 必須保持存疑／unknown。verify.py 不得把它當成 clear。
- 除點名的 CoderSkills 子集列（標明私有、不是公開安裝來源）外，不收私有倉。punchbox-video-studio 不進表。
- 不 vendor Three.js、FFmpeg、Remotion 或其他上游整樹。不貼上第三方 SKILL.md 正文。
- 授權與存在性於 2026-12-06 用 GitHub API 覆核。條款會變，以來源頁為準。

## Agent Skill（動畫 / 影片）

只收真正的 agent skill。函式庫、應用與模型見後面的表，不混進本表。

| 專案 | 授權 | 是什麼 |
| --- | --- | --- |
| [emilkowalski/skills](https://github.com/emilkowalski/skills)<br><sub>只連來源頁（此處不複製預覽）</sub><br><sub>Skill 路徑: `skills/animate/SKILL.md`, `skills/choreograph/SKILL.md`, `skills/animation-performance/SKILL.md`, `skills/animation-vocabulary/SKILL.md`, `skills/improve-animations/SKILL.md`, `skills/review-animations/SKILL.md`, `skills/remove-animations/SKILL.md`</sub><br><sub>GitHub ★ 63,173</sub> | 可商用、可修改；保留必要著作權與授權聲明<br><sub>([MIT](https://github.com/emilkowalski/skills/blob/main/LICENSE))</sub> | 設計師／工程師向 skill 包：animate、choreograph、animation-performance/vocabulary、improve/review/remove-animations 等。偏 Web/UI 動效，不是 FFmpeg 剪輯。 |
| [FFmpeg Skill](https://github.com/kajisho5/ffmpeg-skill)<br><sub>只連來源頁（此處不複製預覽）</sub><br><sub>Skill 路徑: `SKILL.md`, `skills/ffmpeg-skill`</sub><br><sub>GitHub ★ 14,660</sub> | 可商用、可修改；保留必要著作權與授權聲明<br><sub>([MIT](https://github.com/kajisho5/ffmpeg-skill/blob/main/LICENSE))</sub> | 給 coding agent 用的本機影片剪輯 skill：41 個 FFmpeg 工具合約 + MCP；裁剪、字幕、 reframing、響度、平台匯出，無需雲端金鑰。 |
| [anidoodle](https://github.com/alexgreensh/anidoodle)<br><sub>只連來源頁（此處不複製預覽）</sub><br><sub>Skill 路徑: `skills/anidoodle/SKILL.md`</sub><br><sub>GitHub ★ 2,828</sub> | 可商用、可修改；保留必要著作權與授權聲明<br><sub>([Apache-2.0](https://github.com/alexgreensh/anidoodle/blob/main/LICENSE))</sub> | 把插畫／循環動畫／發布片寫成可復現程式碼；Claude/Codex 外掛形態，含 anidoodle SKILL.md 與引擎。 |
| [guiji-renoise-remake](https://github.com/10291124jcjc-dotcom/guiji-renoise-remake)<br><sub>只連來源頁（此處不複製預覽）</sub><br><sub>⚠ 授權存疑（無 LICENSE）。禁止複製商業演示成片。</sub><br><sub>Skill 路徑: `SKILL.md`</sub><br><sub>GitHub ★ 32</sub> | **存疑 / unknown**<br>存疑／unknown：GitHub 上無 LICENSE 檔<br><sub>([NO LICENSE](https://github.com/10291124jcjc-dotcom/guiji-renoise-remake))</sub> | Codex + Renoise MCP 帶貨短影音復刻流程。無公開 LICENSE（授權存疑）。禁止把倉內他人商業原片／成片複製進本整理倉，只連來源頁。 |
| [open-game-skills](https://github.com/jammyfu/open-game-skills)<br><sub>只連來源頁（此處不複製預覽）</sub><br><sub>Skill 路徑: `skills/SKILL.md`, `skills/`</sub><br><sub>GitHub ★ 28</sub> | 可商用、可修改；保留必要著作權與授權聲明<br><sub>([MIT](https://github.com/jammyfu/open-game-skills/blob/main/LICENSE))</sub> | 用 coding agent 做遊戲的可重用 skills（手感、戰鬥、相機、引擎適配等）與可執行範例。偏遊戲動畫／手感，與短影音剪輯不同軌。 |
| [CoderSkills (video / motion subset)](https://github.com/jammyfu/CoderSkills)<br><sub>只連來源頁（此處不複製預覽）</sub><br><sub>⚠ 來源倉目前為私有。此處只列出 skill 路徑，不是公開安裝來源。</sub><br><sub>Skill 路徑: `skills/plain-talk-ai-video`, `skills/punchbox-motion-authoring`, `skills/punchbox-element-authoring`, `skills/video-platform-ops`, `skills/drama-series-commentary-builder`, `skills/drama-subtitle-ocr`, `skills/kimi-drama-script`, `skills/viral-drama-voiceover-builder` (+2)</sub><br><sub>無比較用的公開星數</sub> | **來源倉私有**<br>可商用、可修改；保留必要著作權與授權聲明<br><sub>([MIT](https://github.com/jammyfu/CoderSkills/blob/main/LICENSE))</sub> | jammyfu 生產級 Agent Skills 庫中的影片／動效子集。來源倉目前為私有，本列只點名路徑，不是公開克隆入口。本整理倉與這些 skill 不是同一交付。 |

## MCP 伺服器

MCP 服務／外掛，不是 SKILL.md 技能套件。

| 專案 | 授權 | 是什麼 |
| --- | --- | --- |
| [Blender MCP (mcp-for-blender)](https://github.com/ahujasid/mcp-for-blender)<br><sub>只連來源頁（此處不複製預覽）</sub><br><sub>⚠ GPL-3.0 copyleft。與專有管線結合時需履行原始碼義務。</sub><br><sub>無 SKILL.md（不是 skill 套件）</sub><br><sub>GitHub ★ 37,557</sub> | **copyleft**<br>Copyleft：散布受授權程式碼須依要求開源<br><sub>([GPL-3.0](https://github.com/ahujasid/mcp-for-blender/blob/main/LICENSE))</sub> | 社群 Blender 外掛：用任意 LLM 經 MCP 操控 Blender 搭 3D 場景（非 Blender 官方）。GPL-3.0 copyleft。 |

## 應用 / 工具（部分附帶 skill）

剪輯器、錄影應用與流水線。倉內可能帶 skill，但專案本身不是 skill。

| 專案 | 授權 | 是什麼 |
| --- | --- | --- |
| [MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo)<br><sub>只連來源頁（此處不複製預覽）</sub><br><sub>Skill 路徑: `docs/skill/SKILL.md`</sub><br><sub>GitHub ★ 147,868</sub> | 可商用、可修改；保留必要著作權與授權聲明<br><sub>([MIT](https://github.com/harry0703/MoneyPrinterTurbo/blob/main/LICENSE))</sub> | 依主題／關鍵詞自動產生高清短影音的工作流工具；倉內 docs/skill/SKILL.md。類型是 tool，不是 skill。 |
| [Open Design](https://github.com/nexu-io/open-design)<br><sub>只連來源頁（此處不複製預覽）</sub><br><sub>Skill 路徑: `design-templates`</sub><br><sub>GitHub ★ 111,269</sub> | 可商用、可修改；保留必要著作權與授權聲明<br><sub>([Apache-2.0](https://github.com/nexu-io/open-design/blob/main/LICENSE))</sub> | 本機優先的協作 AI 設計工作區，可做 motion／原型／站點／簡報／圖影片。是應用，勿整倉當單一 skill。 |
| [HyperFrames](https://github.com/heygen-com/hyperframes)<br><sub>只連來源頁（此處不複製預覽）</sub><br><sub>Skill 路徑: `skills/hyperframes`, `skills/reverse-any-video`, `skills/slideshow`, `skills/remotion-to-hyperframes`</sub><br><sub>GitHub ★ 96,546</sub> | 可商用、可修改；保留必要著作權與授權聲明<br><sub>([Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE))</sub> | 開源 AI 影片編輯器：寫 HTML／動效後渲染 MP4；帶 Claude/Codex/Cursor 外掛與多套 agent skills。主體是工具，不是單一 skill。 |
| [OpenScreen](https://github.com/getopenscreen/openscreen)<br><sub>只連來源頁（此處不複製預覽）</sub><br><sub>Skill 路徑: `plugin/skills/openscreen-capture`, `plugin/skills/openscreen-demo`, `plugin/skills/openscreen-motion`, `plugin/skills/openscreen-effects`</sub><br><sub>GitHub ★ 8,925</sub> | 可商用、可修改；保留必要著作權與授權聲明<br><sub>([MIT](https://github.com/getopenscreen/openscreen/blob/main/LICENSE))</sub> | 開源 GPU 加速錄影／演示片工具（Win/macOS/Linux）；附 openscreen-capture/demo/motion/effects 等 agent skills。這是應用，不是 skill。 |

## 函式庫（不是 skill）

動畫／影片相關函式庫的附表。不要把它們當成 agent skill。

| 專案 | 授權 | 是什麼 |
| --- | --- | --- |
| [Three.js](https://github.com/mrdoob/three.js)<br><sub>只連來源頁（此處不複製預覽）</sub><br><sub>無 SKILL.md（不是 skill 套件）</sub><br><sub>GitHub ★ 120,462</sub> | 可商用、可修改；保留必要著作權與授權聲明<br><sub>([MIT](https://github.com/mrdoob/three.js/blob/dev/LICENSE))</sub> | 瀏覽器端 JavaScript 3D 函式庫（WebGL/WebGPU），動畫基礎設施。不是 agent skill。本倉不 vendor Three.js。 |
| [Remotion](https://github.com/remotion-dev/remotion)<br><sub>只連來源頁（此處不複製預覽）</sub><br><sub>⚠ 限制性雙授權：個人／小團隊免費；超過規模閾值需 Company License。</sub><br><sub>Skill 路徑: `.agents/skills`</sub><br><sub>GitHub ★ 77,973</sub> | **限制性授權**<br>限制性雙授權：個人／小團隊免費；超過規模閾值需 Company License<br><sub>([Remotion License (dual free/company)](https://github.com/remotion-dev/remotion/blob/main/LICENSE.md))</sub> | 用 React 程式化做影片。原始碼可見，但超過規模的營利公司需付費 Company License（限制性雙授權）。不是 skill。 |

## 模型 / 後製

超解析／修復模型，不是 agent skill。

| 專案 | 授權 | 是什麼 |
| --- | --- | --- |
| [Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN)<br><sub>只連來源頁（此處不複製預覽）</sub><br><sub>無 SKILL.md（不是 skill 套件）</sub><br><sub>GitHub ★ 37,982</sub> | 可商用、可修改；保留必要著作權與授權聲明<br><sub>([BSD-3-Clause](https://github.com/xinntao/Real-ESRGAN/blob/master/LICENSE))</sub> | 實用影像／影片超解析與修復實作。是模型／工具，不是 agent skill。 |

## 設計相鄰 Skill（UI 品味 / 反 slop）

主戰場是 UI 品味與反 AI slop，不是影片時間軸引擎，也不寫成「動畫 skill」。

| 專案 | 授權 | 是什麼 |
| --- | --- | --- |
| [Taste Skill](https://github.com/Leonxlnx/taste-skill)<br><sub>只連來源頁（此處不複製預覽）</sub><br><sub>⚠ 設計相鄰：UI 品味／反 slop，不是影片時間軸引擎。</sub><br><sub>Skill 路徑: `skills/taste-skill/SKILL.md`</sub><br><sub>GitHub ★ 126,290</sub> | 可商用、可修改；保留必要著作權與授權聲明<br><sub>([MIT](https://github.com/Leonxlnx/taste-skill/blob/main/LICENSE))</sub> | 給 coding agent 裝品味：藝術指導、參考圖、瀏覽器檢查，避免千篇一律 AI 頁。不是動畫引擎。 |
| [Impeccable](https://github.com/pbakaus/impeccable)<br><sub>只連來源頁（此處不複製預覽）</sub><br><sub>⚠ 設計相鄰：UI 品味／反 slop，不是影片時間軸引擎。</sub><br><sub>Skill 路徑: `.agents/skills/impeccable`</sub><br><sub>GitHub ★ 122,853</sub> | 可商用、可修改；保留必要著作權與授權聲明<br><sub>([Apache-2.0](https://github.com/pbakaus/impeccable/blob/main/LICENSE))</sub> | 給 coding agent 的設計詞彙 skill：打磨／加膽／評審／稽核，抓 AI slop。主戰場是 UI／設計，不是剪片。 |
| [Hallmark](https://github.com/Nutlope/hallmark)<br><sub>只連來源頁（此處不複製預覽）</sub><br><sub>⚠ 設計相鄰：UI 品味／反 slop，不是影片時間軸引擎。</sub><br><sub>Skill 路徑: `skills/hallmark/SKILL.md`</sub><br><sub>GitHub ★ 67,643</sub> | 可商用、可修改；保留必要著作權與授權聲明<br><sub>([MIT](https://github.com/Nutlope/hallmark/blob/main/LICENSE))</sub> | 反 AI slop 設計 skill，面向 Claude Code / Cursor / Codex。設計相鄰，不是影片時間軸引擎。 |
| [unslop](https://github.com/heydamir/unslop)<br><sub>只連來源頁（此處不複製預覽）</sub><br><sub>⚠ 設計相鄰：UI 品味／反 slop，不是影片時間軸引擎。</sub><br><sub>Skill 路徑: `skills/unslop/SKILL.md`</sub><br><sub>GitHub ★ 26,813</sub> | 可商用，須署名<br><sub>([CC-BY-4.0](https://github.com/heydamir/unslop/blob/main/LICENSE))</sub> | Claude skill：把看起來像 AI 亂生成的 UI 改成像樣的設計介面。偏 UI／設計打磨，不是剪輯引擎。 |

## 常見問題

### 這裡全是 agent skill 嗎？

不是。只有第一張表與「設計相鄰」附表是 skill。MCP、應用／工具、函式庫、模型都依實際類型標註。

### 本倉 CC0 等於把 Remotion 或別人的 SKILL.md 也 CC0 了？

不是。CC0 只覆蓋本目錄的文字、表格、文件與工具。請看每條連結的授權。Remotion 是免費＋公司雙授權；mcp-for-blender 是 GPL-3.0 copyleft。

### 能不能把 guiji-renoise-remake 的演示 MP4 拷進來？

不能。該列是流程參考，授權存疑。禁止把商業原片或對照影片放進本倉。

### CoderSkills 是私有倉為什麼還出現？

清單要求點名影片／動效子集。該列列出路徑並標明來源倉私有，不是公開克隆入口。punchbox-video-studio 不收錄。


## 主表故意不收

- [anthropics/skills](https://github.com/anthropics/skills) — 非动画/短视频专项；许可字段 API 为空需另核；不进主表。
- [FFmpeg (upstream)](https://ffmpeg.org/) — 巨型上游工具；与 kajisho5/ffmpeg-skill 分开。主表只收 skill/封装。
- `punchbox-video-studio` — 私有仓，无法作为公开整理条目再分发。

若你已選好公開 skill 套件，可用通用安裝器如 [vercel-labs/skills](https://github.com/vercel-labs/skills)（`npx skills`）。它是安裝器，不是動畫目錄，故不進主表。


## 致謝

體例對齊 jammyfu 其他公開整理倉。描述依一手來源重寫，不貼上第三方 SKILL.md 正文。

在 `data/entries.json` 增改條目，然後執行 `python3 tools/render_readme.py` 與 `python3 tools/verify.py`。見 [CONTRIBUTING.md](CONTRIBUTING.md)。

目錄正文／結構與本倉自寫文件／工具：[CC0-1.0](LICENSE)。該放棄**不**覆蓋所連第三方原始碼、權重或媒體。媒體政策：[MEDIA_RIGHTS.md](MEDIA_RIGHTS.md)。
