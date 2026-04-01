import pytest
from src.student import Student

def test_student_creation():
    s = Student("Hari", 80)
    assert s.get_marks() == 80

def test_negative_marks():
    with pytest.raises(ValueError):
        Student("Hari", -10)
