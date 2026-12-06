# Contributing / 参与贡献

**English** · [简体中文](#简体中文)

1. Add or edit an entry in `data/entries.json` (never hand-edit generated `README.md`, `README.zh-CN.md`, `README.zh-TW.md`, `README.ja.md`, `README.ko.md` or `docs/catalog*.md`).
2. Each entry needs: `url`, `type`, `table`, `license`, `license_spdx`, `license_status` (`clear` / `unknown` / `restrictive` / `api-only`), `license_source`, `repo_visibility`, `preview` (official GitHub social/OG hotlink, or `private-none` for private sources), and what it is in English (`en`) and Chinese (`zh`). Edit `en` / `zh` on the entry itself; regenerating READMEs reads those fields, not the copies in `data/locales/en.json` and `data/locales/zh.json`. The Preview / 封面 column is generated; do not paste commercial demo MP4s into this repo.
3. Put the row in the correct table. Skills go in `skill` or `design-adjacent`. MCP, apps/tools, libraries and models have their own tables. Do not mark Remotion or Three.js as skills.
4. Unknown licenses stay `license_status=unknown` and must render as unknown / 存疑. Do not guess a SPDX id to make CI look green.
5. Do not add private repositories (for example `jammyfu/punchbox-video-studio`). Do not paste third-party `SKILL.md` bodies; link the source path. Do not copy commercial demo MP4s or ads into this repo.
6. Translations live in `data/locales/`. Traditional Chinese uses Taiwan terminology. Run:

```bash
python3 tools/render_readme.py
python3 tools/verify.py
python3 tools/check_links.py
```

Open a pull request; do not merge to `main` unless a maintainer asks. CI runs `verify.py` and, when the network is allowed, `check_links.py`.

A small in-repo skill describes the same workflow: [`.agents/skills/add-catalog-entry/SKILL.md`](.agents/skills/add-catalog-entry/SKILL.md).

To *install* a public skill you already chose, a generic installer such as [vercel-labs/skills](https://github.com/vercel-labs/skills) (`npx skills`) can help. It is not an animation catalog, so it stays out of the main tables. See [docs/install-skills.md](docs/install-skills.md).

## 简体中文

1. 在 `data/entries.json` 里新增或修改条目（不要手改生成的 README / catalog）。
2. 每条必须有：`url`、`type`、`table`、许可证字段、`license_status`、核实页、`preview`（公开仓热链 GitHub 官方 social/OG；私有行标 `private-none`），以及中英文说明。英文/简体写在条目的 `en` / `zh` 上；重新生成 README 读这两项，不以 `data/locales/en.json`、`zh.json` 里的副本为准。封面列由生成器写出，不要把商业演示 MP4 放进本仓。
3. 按真实类型分表。不要把库、应用、MCP、模型写成 skill。设计相邻 skill 放附表，不要改写成「动画 skill」。
4. 许可不明就标 `unknown` / 存疑，不要为了过 CI 编一个 SPDX。
5. 不收私有仓（如 punchbox-video-studio）。不粘贴第三方 SKILL.md 正文。不把商业成片放进本仓。
6. 跑上面三条命令，全绿后开 PR；不要自行合并到 `main`。
