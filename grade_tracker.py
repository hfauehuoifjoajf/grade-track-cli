"""学生成绩记录与等级计算命令行工具。"""

from __future__ import annotations

import argparse
import json
from typing import Any


def add_assignment(grades: list[dict[str, float | str]], name: str, score: float, max_score: float = 100.0) -> list[dict[str, float | str]]:
    """添加一次作业成绩，并校验名称、得分和满分。"""
    if not isinstance(name, str) or not name.strip():
        raise ValueError("作业名称不能为空")
    if max_score <= 0:
        raise ValueError("满分必须大于 0")
    if not isinstance(score, (int, float)) or isinstance(score, bool):
        raise TypeError("成绩必须是数字")
    if score < 0 or score > max_score:
        raise ValueError(f"成绩必须在 0 到 {max_score:g} 之间")

    grades.append(
        {
            "name": name.strip(),
            "score": float(score),
            "max_score": float(max_score),
        }
    )
    return grades


def percentage_average(grades: list[dict[str, float | str]]) -> float:
    """按每次作业的得分率计算平均百分制成绩。"""
    if not grades:
        raise ValueError("至少需要一条成绩记录")

    total = sum(float(item["score"]) / float(item["max_score"]) * 100 for item in grades)
    return round(total / len(grades), 2)


def letter_grade(percentage: float) -> str:
    """将百分制成绩转换为等级。"""
    if percentage < 0 or percentage > 100:
        raise ValueError("百分制成绩必须在 0 到 100 之间")
    if percentage >= 90:
        return "A"
    if percentage >= 80:
        return "B"
    if percentage >= 70:
        return "C"
    if percentage >= 60:
        return "D"
    return "F"


def format_report(student: str, grades: list[dict[str, float | str]]) -> str:
    """生成可读文本成绩单。"""
    average = percentage_average(grades)
    lines = [f"学生：{student}", "成绩明细："]
    for item in grades:
        lines.append(
            f"- {item['name']}: {item['score']:g}/{item['max_score']:g}"
        )
    lines.append(f"平均得分率：{average:.2f}")
    lines.append(f"等级：{letter_grade(average)}")
    return "\n".join(lines)


def build_demo_data() -> list[dict[str, float | str]]:
    """提供命令行演示数据。"""
    grades: list[dict[str, float | str]] = []
    add_assignment(grades, "平时作业", 88, 100)
    add_assignment(grades, "阶段测验", 92, 100)
    add_assignment(grades, "实验项目", 95, 100)
    return grades


def main() -> None:
    parser = argparse.ArgumentParser(description="学生成绩记录与等级计算工具")
    parser.add_argument("--student", default="罗子优", help="学生姓名")
    parser.add_argument("--demo", action="store_true", help="使用内置演示成绩")
    parser.add_argument("--json", action="store_true", help="以 JSON 输出成绩数据")
    args = parser.parse_args()

    grades = build_demo_data()
    if args.json:
        print(json.dumps({"student": args.student, "grades": grades}, ensure_ascii=False, indent=2))
    else:
        print(format_report(args.student, grades))


if __name__ == "__main__":
    main()
