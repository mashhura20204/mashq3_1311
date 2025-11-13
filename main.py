class Student:
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
        self.__grades = []

    def add_grade(self, grade):
        self.__grades.append(grade)

    def get_average(self):
        return sum(self.__grades) / len(self.__grades) if self.__grades else 0


class Teacher:
    def __init__(self, name):
        self.name = name

    def assign_grade(self, student, grade):
        student.add_grade(grade)


# Test
s = Student("Zafar", 1)
t = Teacher("Aziza")
t.assign_grade(s, 90)
t.assign_grade(s, 80)
print(s.get_average())  # 85.0
