# Entry fields

Required:

- `id` kebab-case unique
- `name`, `url`
- `type`: skill | mcp | app | tool | library | model
- `table`: skill | mcp | app-tool | library | model | design-adjacent
- `license`, `license_spdx` (nullable when unknown), `license_status` (clear | unknown | restrictive | api-only), `license_source`
- `has_skill_md`, `skill_paths`
- `repo_visibility`: public | private
- `en`, `zh`
- `stars_observed`, `stars_observed_at`
- `preview`: `{kind, url, custom}`. Public GitHub rows use `kind=github-og` and hotlink the official social/OG card. Private rows use `kind=private-none` and `url=null`.

`license_status=unknown` must render as unknown / 存疑. `verify.py` fails if it is treated as a clear SPDX grant. A GitHub social/OG hotlink is allowed on unknown-license public repos; do not vendor their demo assets.
