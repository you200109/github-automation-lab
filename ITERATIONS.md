# 迭代记录

## v1.0 — 基础闭环（2026-12-15）

- 首次推送后 **CI 一次通过**（lint + Python 3.10/3.11/3.12 矩阵，10 个测试，覆盖率 100%）。
- **Pages 首次失败**：推送时仓库尚未启用 Pages（`Get Pages site failed`）。通过 API 开启 `build_type=workflow` 后重跑成功，看板已上线：
  <https://you200109.github.io/github-automation-lab/>
- 已启用：Discussions、自动合并、合并后删分支、Dependabot 告警与安全更新、Secret Scanning + Push Protection、不可变发布、CodeQL 默认设置、Ruleset（随后补充）。
- Dependabot 已自动创建依赖升级 PR（`dependabot/fetch-metadata` v2 → v3）。
- 待排查：Dependabot 自动合并工作流首次运行出现 `startup_failure`。

