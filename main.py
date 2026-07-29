import numpy as np


class Person:
    def __init__(self, name, age, national_id):
        self.name = name
        self.age = age
        self.national_id = national_id

    def show_info(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("National ID:", self.national_id)


class Student(Person):

    student_count = 0

    @staticmethod
    def check_pass(grade):
        return "Pass" if grade >= 10 else "Fail"

    def __init__(self, name, age, national_id, student_id):
        super().__init__(name, age, national_id)

        self.student_id = student_id
        self.courses = []
        self.grades = {}

        Student.student_count += 1

    def add_course(self, course):

        if course in self.courses:
            print("Course already added.")
            return

        self.courses.append(course)

    def remove_course(self, course_name):

        for course in self.courses:

            if course.course_name == course_name:

                self.courses.remove(course)

                if course_name in self.grades:
                    del self.grades[course_name]

                print("Course removed successfully.")
                return

        print("Course not found.")

    def set_grade(self, course_name, grade):

        try:

            grade = float(grade)

            if grade < 0 or grade > 20:
                raise ValueError("Grade must be between 0 and 20.")

            found = False

            for course in self.courses:
                if course.course_name == course_name:
                    found = True
                    break

            if not found:
                raise ValueError("Student has not selected this course.")

            self.grades[course_name] = grade
            print("Grade added successfully.")

        except ValueError as error:
            print(error)

    @property
    def average(self):

        if len(self.grades) == 0:
            return 0

        return sum(self.grades.values()) / len(self.grades)

    def print_report(self):

        print("✨" * 40)
        print("Student Report")
        print("✨" * 40)

        print("Name:", self.name)
        print("Student ID:", self.student_id)
        print("Age:", self.age)

        print("\nGrades:")

        if len(self.grades) == 0:
            print("No grades registered.")

        else:

            for course, grade in self.grades.items():
                print(f"{course:<25}{grade}")

            print("-" * 40)
            print("Average:", round(self.average, 2))

        print("✨" * 40)

    def analyze_grades(self):

        if len(self.grades) == 0:
            print("No grades available.")
            return

        grades = np.array(list(self.grades.values()))

        print("Average:", round(np.mean(grades), 2))
        print("Maximum:", round(np.max(grades), 2))
        print("Minimum:", round(np.min(grades), 2))
        print("Standard Deviation:", round(np.std(grades), 2))

        passed = np.sum(grades >= 10)
        failed = np.sum(grades < 10)

        print("Passed:", passed)
        print("Failed:", failed)

    def show_info(self):
        super().show_info()
        print("Student ID:", self.student_id)

    def __str__(self):
        return f"{self.name} ({self.student_id})"

    def __repr__(self):
        return self.__str__()
    
class Course:
    def __init__(self, course_name, course_code, units):
        self.course_name = course_name
        self.course_code = course_code
        self.units = units

    def __str__(self):
        return f"{self.course_name} ({self.course_code})"

    def __repr__(self):
        return self.__str__()


class EducationSystem:
    def __init__(self):
        self.students = []
        self.courses = []

    def add_student(self, student):

        for s in self.students:
            if s.student_id == student.student_id:
                print("Student already exists.")
                return

        self.students.append(student)
        print("Student added successfully.")

    def add_course(self, course):

        for c in self.courses:
            if c.course_code == course.course_code:
                print("Course already exists.")
                return

        self.courses.append(course)
        print("Course added successfully.")

    def remove_student(self, student_id):

        try:

            for student in self.students:

                if student.student_id == student_id:
                    self.students.remove(student)
                    Student.student_count -= 1
                    print("Student removed successfully.")
                    return

            raise ValueError("Student not found.")

        except ValueError as error:
            print(error)

    def find_student(self, student_id):

        for student in self.students:

            if student.student_id == student_id:
                return student

        return None

    def show_all_students(self):

        if len(self.students) == 0:
            print("No students available.")
            return

        print("\nStudent List")

        for student in self.students:
            print(
                student.student_id,
                "-",
                student.name,
                "- Average:",
                round(student.average, 2)
            )

# Bubble Sort:
# در هر دور، دو دانشجوی کنار هم از نظر معدل مقایسه می‌شوند.
# اگر معدل دانشجوی اول کمتر باشد، جای آن‌ها عوض می‌شود.
# این کار تا مرتب شدن کامل لیست ادامه پیدا می‌کند.
# Time Complexity: O(n^2)
# Space Complexity: O(1)
# Worst Case: O(n^2) - Best Case: O(n) (because of swapped)

    def sort_students_by_average(self):

        n = len(self.students)

        for i in range(n):

            swapped = False

            for j in range(n - i - 1):

                if self.students[j].average < self.students[j + 1].average:

                    self.students[j], self.students[j + 1] = (
                        self.students[j + 1],
                        self.students[j],
                    )

                    swapped = True

            if not swapped:
                break

    def show_courses(self):

        if len(self.courses) == 0:
            print("No courses available.")
            return

        print("\nCourses")

        for course in self.courses:
            print(
                course.course_name,
                "-",
                course.course_code,
                "-",
                course.units,
                "Units"
            )


system = EducationSystem()


course1 = Course("Advanced Programming", "CS201", 3)
course2 = Course("Math", "M101", 3)

system.add_course(course1)
system.add_course(course2)


student1 = Student(
    "Ali",
    20,
    "1234567890",
    "401001"
)

student2 = Student(
    "Sara",
    21,
    "0987654321",
    "401002"
)

system.add_student(student1)
system.add_student(student2)


student1.add_course(course1)
student1.add_course(course2)

student2.add_course(course1)
student2.add_course(course2)


student1.set_grade("Advanced Programming", 19)
student1.set_grade("Math", 18)

student2.set_grade("Advanced Programming", 20)
student2.set_grade("Math", 20)


print()

student1.print_report()

print()

student1.analyze_grades()

print()

system.sort_students_by_average()

print("Students Sorted By Average\n")

for student in system.students:
    print(student.name, "-", round(student.average, 2))

print()

system.show_all_students()

print()

system.show_courses()

print()

print(Student.check_pass(18))
print(Student.check_pass(8))

print()

print(student1)

print()

student = system.find_student("401001")

if student:
    print("Found Student:", student.name)

print()

print("Student Count:", Student.student_count)