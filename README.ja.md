# Awesome Animation Skills

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · **日本語** · [한국어](README.ko.md)

<img src="docs/images/hero-animation-skills.webp" alt="Awesome Animation Skills のオリジナルカタログ識別イラスト" width="1200">

本カタログのオリジナル識別。第三者のフレーム、製品スクリーンショット、再配布クリップではありません。

18 件 · 6 種類の表 · 5 言語。スキル表が先。ライブラリとモデルは付表。

スキルまたは関連ツールを探す

[スキル (6)](#エージェントスキルアニメーション--動画) · [MCP (1)](#mcp-サーバー) · [アプリ / ツール (4)](#アプリ--ツール一部は-skill-同梱) · [ライブラリ (2)](#ライブラリスキルではない) · [モデル / ポスト (1)](#モデル--ポストプロセス) · [デザイン隣接 (4)](#デザイン隣接スキルui-の味--反スロップ)

アニメーションと短尺動画向けの **エージェントスキル** と、それに近いツールのキュレーション。種類ごとに表を分けます。ライブラリはスキルではありません。

カタログ本文と本リポジトリ自身の文書／ツールは CC0 です。第三者のソース、重み、メディアはそれぞれのライセンスのままです。プレビューがある場合も出典明示のみで、再配布権は意味しません。

未許可の商用フッテージ、元広告、比較 MP4 をこのリポジトリに入れないでください。ソースへリンクします。`license_status=unknown` は **不明 / 存疑** のままにし、clear な SPDX としては扱いません。

## 目次

**[表を見る](#エージェントスキルアニメーション--動画)** · [貢献する](CONTRIBUTING.md)

各表内の公開 GitHub 行はスター総数で並べます（スナップショット 2026-12-06）。スターは日付付きの累計であり、直近成長や品質ではありません。プライベートまたは非 GitHub 源には比較可能な公開指標がありません。

スマートフォンでは表を横にスワイプして、プロジェクト、ライセンス、種類を比較できます。

- [エージェントスキル（アニメーション / 動画）](#エージェントスキルアニメーション--動画) (6)
- [MCP サーバー](#mcp-サーバー) (1)
- [アプリ / ツール（一部は skill 同梱）](#アプリ--ツール一部は-skill-同梱) (4)
- [ライブラリ（スキルではない）](#ライブラリスキルではない) (2)
- [モデル / ポストプロセス](#モデル--ポストプロセス) (1)
- [デザイン隣接スキル（UI の味 / 反スロップ）](#デザイン隣接スキルui-の味--反スロップ) (4)

## 収録ルール

- 種類ごとに表を分ける。スキル、MCP、アプリ／ツール、ライブラリ、モデルを一つの「全部スキル」表にしない。
- 第三者の各行は自身の SPDX またはカスタムライセンスを示す。ここの CC0 はカタログであり、彼らのコードではない。
- 不明ライセンスは unknown／存疑のまま。verify.py は clear として扱ってはならない。
- 名前付き CoderSkills 部分集合行（プライベート表示、公開インストール先ではない）以外のプライベートリポジトリは収録しない。punchbox-video-studio は入れない。
- Three.js、FFmpeg、Remotion などの上流ツリーをベンダーしない。第三者の SKILL.md 本文を貼らない。
- ライセンスと存在は 2026-12-06 に GitHub API で再確認。条項は変わり得るのでリンク先に従う。

## エージェントスキル（アニメーション / 動画）

実際のエージェントスキルだけを載せる。ライブラリ、アプリ、モデルは後の表。

| プロジェクト | ライセンス | 何か |
| --- | --- | --- |
| [emilkowalski/skills](https://github.com/emilkowalski/skills)<br><sub>ソースページへ（プレビューは複製しない）</sub><br><sub>スキルパス: `skills/animate/SKILL.md`, `skills/choreograph/SKILL.md`, `skills/animation-performance/SKILL.md`, `skills/animation-vocabulary/SKILL.md`, `skills/improve-animations/SKILL.md`, `skills/review-animations/SKILL.md`, `skills/remove-animations/SKILL.md`</sub><br><sub>GitHub ★ 63,173</sub> | 商用・改変できる。必要な表示を残す。<br><sub>([MIT](https://github.com/emilkowalski/skills/blob/main/LICENSE))</sub> | デザイナー／エンジニア向けスキルパック。animate、choreograph、animation-performance/vocabulary、improve/review/remove-animations など。Web/UI モーションであり FFmpeg 編集ではない。 |
| [FFmpeg Skill](https://github.com/kajisho5/ffmpeg-skill)<br><sub>ソースページへ（プレビューは複製しない）</sub><br><sub>スキルパス: `SKILL.md`, `skills/ffmpeg-skill`</sub><br><sub>GitHub ★ 14,660</sub> | 商用・改変できる。必要な表示を残す。<br><sub>([MIT](https://github.com/kajisho5/ffmpeg-skill/blob/main/LICENSE))</sub> | コーディングエージェント向けのローカル動画編集スキル。41 の FFmpeg ツール契約と MCP。カット、字幕、リフレーム、ラウドネス、各プラットフォーム書き出し。クラウドキー不要。 |
| [anidoodle](https://github.com/alexgreensh/anidoodle)<br><sub>ソースページへ（プレビューは複製しない）</sub><br><sub>スキルパス: `skills/anidoodle/SKILL.md`</sub><br><sub>GitHub ★ 2,828</sub> | 商用・改変できる。必要な表示を残す。<br><sub>([Apache-2.0](https://github.com/alexgreensh/anidoodle/blob/main/LICENSE))</sub> | イラスト、ループモーション、ローンチ動画を再現可能なコードにする。Claude/Codex プラグインと anidoodle の SKILL.md／エンジンを同梱。 |
| [guiji-renoise-remake](https://github.com/10291124jcjc-dotcom/guiji-renoise-remake)<br><sub>ソースページへ（プレビューは複製しない）</sub><br><sub>⚠ ライセンス不明（LICENSE なし）。商用デモ素材を複製しない。</sub><br><sub>スキルパス: `SKILL.md`</sub><br><sub>GitHub ★ 32</sub> | **ライセンス不明 / unknown / 存疑**<br>不明 / 存疑：GitHub に LICENSE ファイルがない。<br><sub>([NO LICENSE](https://github.com/10291124jcjc-dotcom/guiji-renoise-remake))</sub> | Codex と Renoise MCP によるコマース短尺リメイク手順。公開 LICENSE なし（ライセンス不明）。商用デモ素材の複製は禁止。ソースページへリンクのみ。 |
| [open-game-skills](https://github.com/jammyfu/open-game-skills)<br><sub>ソースページへ（プレビューは複製しない）</sub><br><sub>スキルパス: `skills/SKILL.md`, `skills/`</sub><br><sub>GitHub ★ 28</sub> | 商用・改変できる。必要な表示を残す。<br><sub>([MIT](https://github.com/jammyfu/open-game-skills/blob/main/LICENSE))</sub> | ゲーム向けの再利用可能なコーディングエージェントスキル（手触り、戦闘、カメラ、エンジン適応）と実行例。ゲームアニメーションであり短尺編集ではない。 |
| [CoderSkills (video / motion subset)](https://github.com/jammyfu/CoderSkills)<br><sub>ソースページへ（プレビューは複製しない）</sub><br><sub>⚠ ソースリポジトリは現在プライベート。スキルパスの列挙であり公開インストール先ではない。</sub><br><sub>スキルパス: `skills/plain-talk-ai-video`, `skills/punchbox-motion-authoring`, `skills/punchbox-element-authoring`, `skills/video-platform-ops`, `skills/drama-series-commentary-builder`, `skills/drama-subtitle-ocr`, `skills/kimi-drama-script`, `skills/viral-drama-voiceover-builder` (+2)</sub><br><sub>比較可能な公開スター指標なし</sub> | **ソースはプライベート**<br>商用・改変できる。必要な表示を残す。<br><sub>([MIT](https://github.com/jammyfu/CoderSkills/blob/main/LICENSE))</sub> | jammyfu の本番 Agent Skills ライブラリ内の動画／モーション部分集合。ソースリポジトリは現在プライベート。スキルパスを列挙するだけで、公開クローン先ではない。 |

## MCP サーバー

MCP サーバー／プラグインであり、SKILL.md パッケージではない。

| プロジェクト | ライセンス | 何か |
| --- | --- | --- |
| [Blender MCP (mcp-for-blender)](https://github.com/ahujasid/mcp-for-blender)<br><sub>ソースページへ（プレビューは複製しない）</sub><br><sub>⚠ GPL-3.0 コピーレフト。プロプライエタリなパイプラインと組み合わせるとソース公開義務が発生しうる。</sub><br><sub>SKILL.md なし（スキルパッケージではない）</sub><br><sub>GitHub ★ 37,557</sub> | **コピーレフト**<br>コピーレフト。配布する対象コードはオープンのままにする。<br><sub>([GPL-3.0](https://github.com/ahujasid/mcp-for-blender/blob/main/LICENSE))</sub> | コミュニティ製 Blender アドオン。任意の LLM から MCP 経由で Blender を操作し 3D シーンを組む。公式 Blender ではない。GPL-3.0 コピーレフト。 |

## アプリ / ツール（一部は skill 同梱）

エディタ、キャプチャアプリ、パイプライン。skills を同梱することがあるが、プロジェクト自体はスキルではない。

| プロジェクト | ライセンス | 何か |
| --- | --- | --- |
| [MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo)<br><sub>ソースページへ（プレビューは複製しない）</sub><br><sub>スキルパス: `docs/skill/SKILL.md`</sub><br><sub>GitHub ★ 147,868</sub> | 商用・改変できる。必要な表示を残す。<br><sub>([MIT](https://github.com/harry0703/MoneyPrinterTurbo/blob/main/LICENSE))</sub> | テーマ／キーワードから HD 短尺動画を自動生成するワークフローツール。docs/skill/SKILL.md あり。種類は tool であり skill ではない。 |
| [Open Design](https://github.com/nexu-io/open-design)<br><sub>ソースページへ（プレビューは複製しない）</sub><br><sub>スキルパス: `design-templates`</sub><br><sub>GitHub ★ 111,269</sub> | 商用・改変できる。必要な表示を残す。<br><sub>([Apache-2.0](https://github.com/nexu-io/open-design/blob/main/LICENSE))</sub> | ローカル優先の共同 AI デザイン作業空間。モーション、プロトタイプ、サイト、資料、グラフィック動画向け。アプリであり単一スキルではない。 |
| [HyperFrames](https://github.com/heygen-com/hyperframes)<br><sub>ソースページへ（プレビューは複製しない）</sub><br><sub>スキルパス: `skills/hyperframes`, `skills/reverse-any-video`, `skills/slideshow`, `skills/remotion-to-hyperframes`</sub><br><sub>GitHub ★ 96,546</sub> | 商用・改変できる。必要な表示を残す。<br><sub>([Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE))</sub> | オープンソースの AI 動画エディタ。HTML／モーションを書いて MP4 をレンダリング。Claude/Codex/Cursor プラグインと複数の agent skills を同梱。本体はツールでありスキルではない。 |
| [OpenScreen](https://github.com/getopenscreen/openscreen)<br><sub>ソースページへ（プレビューは複製しない）</sub><br><sub>スキルパス: `plugin/skills/openscreen-capture`, `plugin/skills/openscreen-demo`, `plugin/skills/openscreen-motion`, `plugin/skills/openscreen-effects`</sub><br><sub>GitHub ★ 8,925</sub> | 商用・改変できる。必要な表示を残す。<br><sub>([MIT](https://github.com/getopenscreen/openscreen/blob/main/LICENSE))</sub> | GPU 加速のオープンソース画面録画／デモ動画アプリ（Win/macOS/Linux）。openscreen-capture/demo/motion/effects などの agent skills 付き。アプリでありスキルではない。 |

## ライブラリ（スキルではない）

アニメーション／動画ライブラリの付表。エージェントスキルとして扱わない。

| プロジェクト | ライセンス | 何か |
| --- | --- | --- |
| [Three.js](https://github.com/mrdoob/three.js)<br><sub>ソースページへ（プレビューは複製しない）</sub><br><sub>SKILL.md なし（スキルパッケージではない）</sub><br><sub>GitHub ★ 120,462</sub> | 商用・改変できる。必要な表示を残す。<br><sub>([MIT](https://github.com/mrdoob/three.js/blob/dev/LICENSE))</sub> | ブラウザ向け JavaScript 3D ライブラリ（WebGL/WebGPU）。アニメーション基盤でありエージェントスキルではない。本カタログは Three.js をベンダーしない。 |
| [Remotion](https://github.com/remotion-dev/remotion)<br><sub>ソースページへ（プレビューは複製しない）</sub><br><sub>⚠ 制限付きデュアルライセンス。個人／小規模は無料。規模閾値を超えると Company License が必要。</sub><br><sub>スキルパス: `.agents/skills`</sub><br><sub>GitHub ★ 77,973</sub> | **制限的**<br>制限付きデュアルライセンス。個人／小規模は無料。規模閾値を超えると Company License が必要。<br><sub>([Remotion License (dual free/company)](https://github.com/remotion-dev/remotion/blob/main/LICENSE.md))</sub> | React でプログラム的に動画を作る。ソースは公開だが、規模を超える営利組織は有償の Company License が必要（制限付きデュアルライセンス）。スキルではない。 |

## モデル / ポストプロセス

超解像／修復モデルであり、エージェントスキルではない。

| プロジェクト | ライセンス | 何か |
| --- | --- | --- |
| [Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN)<br><sub>ソースページへ（プレビューは複製しない）</sub><br><sub>SKILL.md なし（スキルパッケージではない）</sub><br><sub>GitHub ★ 37,982</sub> | 商用・改変できる。必要な表示を残す。<br><sub>([BSD-3-Clause](https://github.com/xinntao/Real-ESRGAN/blob/master/LICENSE))</sub> | 実用的な画像／動画超解像と修復。モデル／ツールでありエージェントスキルではない。 |

## デザイン隣接スキル（UI の味 / 反スロップ）

主戦場は UI の味と反 AI スロップ。動画タイムラインエンジンではなく、「アニメーションスキル」と書き換えない。

| プロジェクト | ライセンス | 何か |
| --- | --- | --- |
| [Taste Skill](https://github.com/Leonxlnx/taste-skill)<br><sub>ソースページへ（プレビューは複製しない）</sub><br><sub>⚠ デザイン隣接：UI の味／反スロップであり、動画タイムラインエンジンではない。</sub><br><sub>スキルパス: `skills/taste-skill/SKILL.md`</sub><br><sub>GitHub ★ 126,290</sub> | 商用・改変できる。必要な表示を残す。<br><sub>([MIT](https://github.com/Leonxlnx/taste-skill/blob/main/LICENSE))</sub> | コーディングエージェントに審美眼を入れる。アートディレクション、参照画像、ブラウザ確認。アニメーションエンジンではない。 |
| [Impeccable](https://github.com/pbakaus/impeccable)<br><sub>ソースページへ（プレビューは複製しない）</sub><br><sub>⚠ デザイン隣接：UI の味／反スロップであり、動画タイムラインエンジンではない。</sub><br><sub>スキルパス: `.agents/skills/impeccable`</sub><br><sub>GitHub ★ 122,853</sub> | 商用・改変できる。必要な表示を残す。<br><sub>([Apache-2.0](https://github.com/pbakaus/impeccable/blob/main/LICENSE))</sub> | コーディングエージェント向けのデザイン語彙スキル。磨き、大胆さ、レビュー、監査、AI スロップ検出。主戦場は UI／デザインであり編集ではない。 |
| [Hallmark](https://github.com/Nutlope/hallmark)<br><sub>ソースページへ（プレビューは複製しない）</sub><br><sub>⚠ デザイン隣接：UI の味／反スロップであり、動画タイムラインエンジンではない。</sub><br><sub>スキルパス: `skills/hallmark/SKILL.md`</sub><br><sub>GitHub ★ 67,643</sub> | 商用・改変できる。必要な表示を残す。<br><sub>([MIT](https://github.com/Nutlope/hallmark/blob/main/LICENSE))</sub> | Claude Code / Cursor / Codex 向けの反 AI スロップ・デザインスキル。デザイン隣接であり動画タイムラインエンジンではない。 |
| [unslop](https://github.com/heydamir/unslop)<br><sub>ソースページへ（プレビューは複製しない）</sub><br><sub>⚠ デザイン隣接：UI の味／反スロップであり、動画タイムラインエンジンではない。</sub><br><sub>スキルパス: `skills/unslop/SKILL.md`</sub><br><sub>GitHub ★ 26,813</sub> | 商用できる。クレジットが必須。<br><sub>([CC-BY-4.0](https://github.com/heydamir/unslop/blob/main/LICENSE))</sub> | AI っぽい UI をきちんとしたデザインに直す Claude スキル。UI の味であり動画エディタではない。 |

## 質問

### ここは全部エージェントスキルですか？

いいえ。最初の表とデザイン隣接の付表だけがスキルです。MCP、アプリ／ツール、ライブラリ、モデルはそれぞれの種類です。

### このリポジトリの CC0 は Remotion や他人の SKILL.md にも及ぶ？

及びません。CC0 は本カタログの文章、表、文書、ツールです。各行のリンク先ライセンスに従ってください。Remotion は無料／会社のデュアル、mcp-for-blender は GPL-3.0 コピーレフトです。

### guiji-renoise-remake のデモ MP4 をコピーしてよい？

いいえ。その行は手順の参照でライセンス不明です。商用原片や比較動画をこのリポジトリに入れないでください。

### CoderSkills がプライベートなのに載っている理由は？

インベントリが動画／モーション部分集合の名前を求めたためです。パスを列挙しプライベートと明示します。公開クローン先ではありません。punchbox-video-studio は除外です。


## 主表に入れないもの

- [anthropics/skills](https://github.com/anthropics/skills) — 非动画/短视频专项；许可字段 API 为空需另核；不进主表。
- [FFmpeg (upstream)](https://ffmpeg.org/) — 巨型上游工具；与 kajisho5/ffmpeg-skill 分开。主表只收 skill/封装。
- `punchbox-video-studio` — 私有仓，无法作为公开整理条目再分发。

選んだ公開スキルパッケージを入れるには、汎用インストーラ [vercel-labs/skills](https://github.com/vercel-labs/skills)（`npx skills`）が使えます。インストーラでありアニメーションカタログではないため、表には入れません。


## クレジット

公開コレクションの体裁は jammyfu の他リストに揃えています。説明は一次情報から書き直し、第三者の SKILL.md 本文は貼りません。

`data/entries.json` を編集し、`python3 tools/render_readme.py` と `python3 tools/verify.py` を実行してください。[CONTRIBUTING.md](CONTRIBUTING.md) を参照。

カタログ本文／構造と本リポジトリ自身の文書／ツール：[CC0-1.0](LICENSE)。この放棄はリンク先の第三者ソース、重み、メディアには及びません。メディア方針：[MEDIA_RIGHTS.md](MEDIA_RIGHTS.md)。
