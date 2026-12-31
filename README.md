# grade-track-cli

一个使用 Python 标准库实现的学生成绩记录与等级计算命令行小工具，支持成绩校验、按得分率计算平均分、等级转换和文本成绩单输出。

## 功能说明

- 添加作业、测验和实验成绩，并校验作业名称、满分和得分范围。
- 按每次任务的得分率计算平均成绩，兼容不同满分的作业。
- 按 90、80、70、60 分边界转换为 A、B、C、D、F 等级。
- 输出可读文本成绩单，也支持 JSON 输出，便于后续扩展。

## 运行环境

- Python 3.10 及以上版本；开发与验证环境为 Windows + Python 3.13。
- 测试依赖 `pytest`，运行主程序不需要安装第三方包。

## 安装依赖

```bash
python -m pip install -r requirements.txt
```

## 运行方式

在项目根目录执行：

```bash
python grade_tracker.py --demo
```

指定学生姓名：

```bash
python grade_tracker.py --demo --student 罗子优
```

输出 JSON：

```bash
python grade_tracker.py --demo --json
```

## 运行测试

```bash
python -m pytest -v
```

## 项目结构

```text
grade-track-cli/
├── .github/workflows/ci.yml   # GitHub Actions 持续集成配置
├── grade_tracker.py           # 成绩计算与命令行入口
├── test_grade_tracker.py      # pytest 单元测试
├── requirements.txt             # 测试依赖
├── CONTRIBUTING.md              # 贡献指南
├── LICENSE                     # MIT 许可证
└── README.md
```

## 使用示例

```text
学生：罗子优
成绩明细：
- 平时作业: 88/100
- 阶段测验: 92/100
- 实验项目: 95/100
平均得分率：91.67
等级：A
```

## 许可证

本项目使用 [MIT License](LICENSE)，允许学习、修改、分发和商业使用，但分发时必须保留版权声明和许可声明。
