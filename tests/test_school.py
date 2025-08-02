import pytest
from source.school import Classroom, Teacher, Student, ToomanyStudents

# 🧙 Fixtures

@pytest.fixture
def hogwarts_teacher():
    return Teacher("Professor McGonagall")

@pytest.fixture
def hogwarts_students():
    return [Student(name) for name in ["Harry", "Hermione", "Ron"]]

@pytest.fixture
def transfiguration_class(hogwarts_teacher, hogwarts_students):
    return Classroom(teacher=hogwarts_teacher, students=hogwarts_students, course_title="Transfiguration")

# 🧪 Test adding a student under limit
@pytest.mark.hogwarts
def test_add_student(transfiguration_class):
    new_student = Student("Neville")
    transfiguration_class.add_student(new_student)
    assert new_student in transfiguration_class.students

# ✨ Test exception when adding too many students
@pytest.mark.hogwarts
def test_add_student_raises_when_limit_exceeded():
    teacher = Teacher("Snape")
    students = [Student(f"Student{i}") for i in range(11)]  # 11 students
    potion_class = Classroom(teacher, students, "Potions")

    with pytest.raises(ToomanyStudents):
        potion_class.add_student(Student("Extra"))

# 🔄 Test removing a student
@pytest.mark.hogwarts
@pytest.mark.parametrize("remove_name", ["Hermione", "Ron"])
def test_remove_student(transfiguration_class, remove_name):
    transfiguration_class.remove_student(remove_name)
    names = [s.name for s in transfiguration_class.students]
    assert remove_name not in names

# 🔁 Test changing teacher
@pytest.mark.hogwarts
def test_change_teacher(transfiguration_class):
    new_teacher = Teacher("Albus Dumbledore")
    transfiguration_class.change_teacher(new_teacher)
    assert transfiguration_class.teacher.name == "Albus Dumbledore"

# 📚 Parameterized student addition
@pytest.mark.parametrize("student_name", ["Luna", "Draco", "Seamus"])
def test_add_multiple_students(student_name):
    teacher = Teacher("Hagrid")
    students = []
    care_class = Classroom(teacher, students, "Care of Magical Creatures")
    student = Student(student_name)
    care_class.add_student(student)
    assert student in care_class.students
