import pytest
from src.grade import calculate_grade

@pytest.mark.parametrize("marks,expected", [
    (95, "A"),
    (80, "B"),
    (60, "C"),
    (30, "Fail")
])
def test_calculate_grade(marks, expected):
    assert calculate_grade(marks) == expected
