# Contributing

感谢愿意改进这个实验室。

1. Fork 或以分支方式修改，不要直接推 main。
2. 新增或修改风险计算公式时，必须同时补充 `tests/` 中的测试（覆盖 long / short 与异常输入）。
3. 提交前运行：`ruff check . && ruff format --check . && pytest`。
4. PR 标题请说明类型（feat / fix / docs / ci），并勾选模板里的检查项。
5. 提交信息建议使用 Conventional Commits。

所有 PR 需要 CI 全绿并通过规则集检查后才能合并。
