# GitHub Automation Lab

一个可以真实运行的 GitHub 自动化实验室：用最小的 Python 风险计算库作为被测项目，把 **Actions、议题/PR 分诊、CodeQL、Dependabot、Secret Scanning、Pages、Release、Ruleset** 串成闭环，并持续迭代。

- 仓库：<https://github.com/you200109/github-automation-lab>
- 在线看板：<https://you200109.github.io/github-automation-lab/>

## 这个仓库演示了什么

| 能力 | 文件 | 触发方式 |
| --- | --- | --- |
| CI 矩阵 + 缓存 + 覆盖率 + 制品 | `.github/workflows/ci.yml` | push / PR / 手动 |
| Issue 自动分诊（关键词打标签 + 回复） | `.github/workflows/issue-triage.yml` | issue opened/edited |
| PR 规模与路径打标签 | `.github/workflows/pr-triage.yml` | PR opened/synchronize |
| 每周仓库健康报告 | `.github/workflows/scheduled-health.yml` + `scripts/health_report.py` | 每周一 01:00 UTC / 手动 |
| Pages 静态看板 | `.github/workflows/pages.yml` + `site/index.html` | push main（site 变更） |
| 发布（构建 + 溯源证明 + Release） | `.github/workflows/release.yml` | 手动 workflow_dispatch |
| Dependabot 自动合并 | `.github/workflows/dependabot-auto-merge.yml` | Dependabot PR |

## 快速开始

```bash
git clone https://github.com/you200109/github-automation-lab.git
cd github-automation-lab
python3 -m venv .venv && source .venv/bin/activate
pip install -e . pytest pytest-cov ruff build
ruff check . && ruff format --check .
pytest --cov=ghlab
```

## 风险计算小库

`src/ghlab/risk.py` 提供三个纯函数，用来把趋势策略里的规则算清楚：

- `position_size(equity, risk_fraction, entry, stop)`：按单笔风险反推仓位。
- `activation_price(entry, side, fee_rate, target_margin_return, leverage)`：把双边手续费算进移动止损激活价。
- `trailing_stop(peak, side, callback_pct)`：按峰值回撤计算追踪止损价。

## 触发一次发布

```bash
gh workflow run release.yml -f version=0.1.0
gh run watch
gh release view v0.1.0
```

## 许可证

MIT
