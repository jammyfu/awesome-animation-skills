# ACCEPTANCE.md

## Phase 1 验收

- 18 条 include 条目按类型进表；include=false 不进主表
- 每条有地址、自身许可证、`license_status`、中英用途；未知许可显示存疑
- 五语 README 条目一致、互链
- LICENSE 为 CC0-1.0；MEDIA_RIGHTS 说明分层
- 仓库内无第三方商业媒体二进制，无上游整树 vendor
- `python3 tools/verify.py` 全绿；联网时 `python3 tools/check_links.py` 全绿
- 对着 main 的 PR 已打开；未合并；仓库仍为 public

## Phase 2 验收

- 合格新公开 skill / MCP / 应用工具 / 库 / 模型以 PR 增量进入，仍不合 main 除非用户要求
- 首批 18 条 include 条目仍在、类型表未改写；设计相邻四项仍不是动画引擎
- 未知许可保持存疑；星数快照不是质量排序
