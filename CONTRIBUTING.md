# 贡献指南

感谢关注 `grade-track-cli`。本项目是课程综合实践作品，也欢迎同学通过 Issue 或 Pull Request 提出改进。

## 提交 Issue

提交问题前，请先检查是否已有相同 Issue。新 Issue 建议包含：

1. 运行环境，包括操作系统和 Python 版本；
2. 复现步骤、输入数据和期望结果；
3. 实际输出、报错信息或截图。

## 提交 Pull Request

1. Fork 本仓库或从 `main` 创建功能分支，例如 `fix/score-validation`、`docs/readme`。
2. 修改代码前先说明或确认问题，避免重复开发。
3. 新增功能或修复缺陷时，在 `test_grade_tracker.py` 中补充对应测试。
4. 提交前在本地运行：

   ```bash
   python -m pytest -v
   ```

5. 确认命令行示例仍可运行，并同步更新 `README.md` 中的命令、功能或项目结构。
6. 提交信息建议使用 `feat:`、`fix:`、`test:`、`docs:`、`ci:` 等前缀，例如 `fix: reject negative score`。
7. PR 描述中说明修改内容、测试结果和关联 Issue；如涉及界面或命令输出变化，可附截图。

## 代码风格

- 使用清晰的函数名和类型标注。
- 函数保持单一职责，校验错误使用 `ValueError` 或 `TypeError`。
- 不提交 `__pycache__`、虚拟环境、本地缓存、密码、令牌或个人隐私数据。

## 新贡献者入门

可以先从补充边界测试、完善文档示例、改进命令行输出格式或增加成绩统计功能开始。提交 PR 后，维护者会检查测试结果和修改范围，确认通过后合并到 `main` 分支。
