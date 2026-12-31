import pytest

from grade_tracker import (
    add_assignment,
    format_report,
    letter_grade,
    percentage_average,
)


def test_add_assignment_success():
    grades = []
    add_assignment(grades, "作业一", 88, 100)
    assert grades == [{"name": "作业一", "score": 88.0, "max_score": 100.0}]


def test_add_assignment_rejects_empty_name():
    with pytest.raises(ValueError, match="作业名称"):
        add_assignment([], "  ", 90)


def test_add_assignment_rejects_score_out_of_range():
    with pytest.raises(ValueError, match="0 到 100"):
        add_assignment([], "作业二", 101)


def test_percentage_average_uses_score_rate():
    grades = [
        {"name": "小测", "score": 9, "max_score": 10},
        {"name": "项目", "score": 45, "max_score": 50},
    ]
    assert percentage_average(grades) == 90.0


def test_average_requires_grades():
    with pytest.raises(ValueError, match="至少"):
        percentage_average([])


@pytest.mark.parametrize(
    ("score", "expected"),
    [(95, "A"), (82, "B"), (73, "C"), (61, "D"), (40, "F")],
)
def test_letter_grade(score, expected):
    assert letter_grade(score) == expected


def test_format_report_contains_student_and_average():
    grades = []
    add_assignment(grades, "实验", 90, 100)
    report = format_report("罗子优", grades)
    assert "学生：罗子优" in report
    assert "平均得分率：90.00" in report
    assert "等级：A" in report
