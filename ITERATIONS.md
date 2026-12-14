# 迭代记录

## v1.0 — 基础闭环（2026-12-15）

- 首次推送后 **CI 一次通过**（lint + Python 3.10/3.11/3.12 矩阵，10 个测试，覆盖率 100%）。
- **Pages 首次失败**：推送时仓库尚未启用 Pages（`Get Pages site failed`）。通过 API 开启 `build_type=workflow` 后重跑成功，看板已上线：
  <https://you200109.github.io/github-automation-lab/>
- 已启用：Discussions、自动合并、合并后删分支、Dependabot 告警与安全更新、Secret Scanning + Push Protection、不可变发布、CodeQL 默认设置、Ruleset（随后补充）。
- Dependabot 已自动创建依赖升级 PR（`dependabot/fetch-metadata` v2 → v3）。
- 待排查：Dependabot 自动合并工作流首次运行出现 `startup_failure`。

## v1.1 — 修复 pull_request_target 默认封锁（2026-12-02 新规）

- 现象：Dependabot 自动合并工作流 0 秒 `startup_failure`。
- 原因：公开仓库没有自定义 Actions 策略时，默认禁止 `pull_request_target`。
- 修复：创建仓库级 Actions 策略（仅放行 `.github/workflows/dependabot-auto-merge.yml` 的该事件）。

## v1.2 — 自动合并条件与权限

- 判断从 `github.actor` 改为 `github.event.pull_request.user.login`。
- `GITHUB_TOKEN` 无法声明 `workflows: write`（会导致工作流无效），改为跳过改动 `.github/workflows/` 的 PR。
- 普通 PR 验证：PR triage 打标签并评论；Ruleset 要求 `lint` 与 `test (3.10/3.11/3.12)`，通过后合并成功；直接 API 写 main 被 409 拒绝。

## v1.3 — 邮箱验证与可见性

- 验证主邮箱后，GitHub 解除 403 限制。
- 仓库曾短暂设为私有以保护历史中的邮箱；随后按要求恢复公开，并重新启用 Pages（HTTP 200）。
- 下一步：让 Dependabot 的 pip 更新 PR 走完「auto-merge 开启 → 必需检查通过 → 自动 squash」闭环。

## v1.4 — 自动合并闭环跑通

- 在 `pyproject.toml` 固定 dev 依赖后，Dependabot 自动创建 PR #9（pytest 8.0.0 → 9.0.3）。
- `Dependabot auto-merge` 以 PR 作者判断触发成功，开启 auto-merge（enabledAt 21:33:27）。
- 必需检查（lint + 3 个 Python 版本测试）通过后，PR #9 被自动 squash 合并。
- 结论：非 workflow 文件的 Dependabot PR 已实现「建 PR → 开自动合并 → 检查通过 → 自动合并」闭环；workflow 文件升级 PR 仍交由人工合并。
