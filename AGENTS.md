# Repository instructions for AI coding agents

- 项目是纯 Python 的小型风险计算库，必须保持无第三方运行时依赖。
- 修改 `src/ghlab/risk.py` 时，同步更新 `tests/test_risk.py`，覆盖 long/short 以及非法输入。
- 提交前运行：`ruff check . && ruff format --check . && pytest`。
- 不要修改 `.github/workflows/` 里的权限为 write 除非明确需要，并遵循最小权限。
- 不要提交任何 token、密钥或真实账户信息。
