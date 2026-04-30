from process_grades import process_grades
import pytest

def test_normal_case():
    data = [
        "Иванов: 85",
        "Петров: 42",
        "Сидоров: abc",
        "Козлов: 90",
        ": 55",
        "Иванов: 70"
    ]

    result = process_grades(data)

    assert result["valid_count"] == 4
    assert result["average"] == 71.8
    assert result["passed"] == ["Иванов", "Козлов"]
    assert result["skipped"] == 2

def test_all_invalid():
    data = ["", "abc", ":", "Иванов: -5"]

    result = process_grades(data)

    assert result["valid_count"] == 0
    assert result["average"] == 0.0
    assert result["passed"] == []
    assert result["skipped"] == 4


def test_all_valid():
    data = ["А: 60", "Б: 100", "В: 59"]

    result = process_grades(data)

    assert result["valid_count"] == 3
    assert result["average"] == 73.0
    assert result["passed"] == ["А", "Б"]
    assert result["skipped"] == 0

    result = process_grades(data)

    assert result["valid_count"] == 3
    