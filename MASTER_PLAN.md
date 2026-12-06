# MASTER_PLAN.md

## 总目标

做一份可信、按类型分表、可持续维护的开源动画 / 短视频 Agent Skill 目录：每条有地址和自身许可证，未知许可保持存疑，五语一致，CI 自动把关。

## 当前阶段

Phase 2: Coverage（首批 18 条保留；2026-12-07 批量扩容走 PR，先不合）

## 阶段路线

### Phase 1: Foundations
- 标准文件集、`data/entries.json`、五语 README
- 18 条 include 条目按类型分表
- 离线 `tools/verify.py` + 联网 `tools/check_links.py` + CI
- 每日收集例程以 playbook 形式存在，不自动往 main 推送

### Phase 2: Coverage
- 按 playbook 增量收录合格公开 skill（去重、死链、许可、垃圾）
- 补更多「真正的剪辑 / 动效 skill」，设计相邻保持附表

### Phase 3: Upkeep
- 定期复查链接和许可证
- 社区 PR 模板与审核流程

## 当前阶段的完成定义

- PR 对着 main 打开，CI 的 `verify.py` 为绿
- 仓库保持 public；不合并，除非用户另说
- 零第三方商业媒体二进制；CC0 + MEDIA_RIGHTS 分层正确

## 下一次评审应回答的问题

- 下一轮公开 skill 优先补哪些来源（GitHub `topic:agent-skills`、skills.sh、种子作者）
- CoderSkills 若改为公开，是否把子集行改成可克隆的公开条目
