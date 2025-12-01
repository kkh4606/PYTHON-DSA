from typing import Type, NewType, TypeVar, List


class Student:

    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age

    def __repr__(self) -> str:
        return f"Student(name='{self.name}', age='{self.age}')"


# def print_student_details(student: Student) -> None:
#     print(student.name, student.age)


# def create_student(cls: Type[Student], name: str, age: int) -> Student:
#     return cls(name, age)


# print(create_student(Student, name="Kyaw Kyaw Htwe", age=26))

# StudentID = NewType("StudentID", int)
# CourseID = NewType("CourseID", int)


# def get_student(student_id: StudentID) -> None:
#     pass


# def enroll_in_course(student_id: StudentID, course_id: CourseID) -> None:
#     pass


T = TypeVar("T")


def first_element(lst: List[T]) -> T:
    return lst[0]


numbers = [1, 2, 3, 4, "5"]
print(first_element(numbers))
