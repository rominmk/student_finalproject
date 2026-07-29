import numpy as np

class person:
    def __init__(self, name, age, national_id):  # این تابع وقتی یک شخص ساخته میشه خودش اجرا میشه
        # سلف همون شی هستش که داریم میسازیم
        self.name = name
        self.age = age
        self.national_id = national_id

    # از polymorphism استفاده میکنیم یعنی یک اسم چند رفتار
    def show_info(self):
        print("person:", self.name)


# student از person ارث میبرد
# class variable بین تمام شی های این کلاس مشترک است
class student(person):

    # از static method استفاده میکنیم چون این تابع به دانشجو و درس نیاز نداره فقط یه عدد میگیره
    @staticmethod
    def check_pass(grade):
        if grade >= 10:
            return "Pass"
        else:
            return "Fail"

    student_count = 0

    def __init__(self, name, age, national_id, student_id):
        # برو سازنده کلاس person رو اجرا کن
        super().__init__(name, age, national_id)

        self.student_id = student_id
        self.courses = []
        self.grades = {}

        student.student_count += 1

    def add_course(self, course):
        self.courses.append(course)

    # استفاده از exception handling try/except
    def set_grade(self, course_name, grade):
        try:
            grade = float(grade)

            if grade < 0 or grade > 20:
                raise ValueError

            self.grades[course_name] = grade
            print("Grade added successfully")

        except ValueError:
            print("Invalid. Grade must be between 0 and 20")

    # @property استفاده میکنیم انگار معدل یک ویژگی attribute است
    @property
    def average(self):
        if len(self.grades) == 0:
            return 0

        total = sum(self.grades.values())
        return total / len(self.grades)

    # این قسمت برای نمایش کارنامس
    def print_report(self):
        print("=" * 30)
        print("student report")
        print("Name:", self.name)
        print("student_id:", self.student_id)
        print()

        print("grades:")
        for course, grade in self.grades.items():
            print(course, ":", grade)

        if len(self.grades) > 0:
            print("\nAverage:", round(self.average, 2))
        else:
            print("\nNo grades registered")

        print("=" * 30)

    def show_info(self):
        print("person:", self.name)
        print("student_id:", self.student_id)

    def analyze_grades(self):
        if len(self.grades) == 0:
            print("No grades available.")
            return

        grades = np.array(list(self.grades.values()))

        print("Average:", np.mean(grades))
        print("Maximum:", np.max(grades))
        print("Minimum:", np.min(grades))
        print("Standard Deviation:", np.std(grades))

        passed = np.sum(grades >= 10)
        failed = np.sum(grades < 10)

        print("Passed:", passed)
        print("Failed:", failed)

    # dunder method
    def __str__(self):
        return f"{self.name} ({self.student_id})"
    
    # کلاس درس
class course:
    def __init__(self, course_name, course_code, units):
        self.course_name = course_name
        self.course_code = course_code
        self.units = units


# سیستم آموزشی
class educationsystem:
    def __init__(self):
        self.students = []
        self.courses = []

    def add_student(self, student):
        self.students.append(student)

    def add_course(self, course):
        self.courses.append(course)

    def remove_student(self, student_id):
        try:
            for student in self.students:
                if student.student_id == student_id:
                    self.students.remove(student)
                    print("Student removed successfully.")
                    return

            raise Exception("Student not found.")

        except Exception as error:
            print(error)

    # استفاده از bubble sort
    # دو عضو کنار هم رو مقایسه میکنه
    def sort_students_by_average(self):
        n = len(self.students)

        # تعداد دورهای مرتب سازی
        for i in range(n):

            # مقایسه اعضای کنار هم
            for j in range(n - i - 1):

                if self.students[j].average < self.students[j + 1].average:
                    self.students[j], self.students[j + 1] = (
                        self.students[j + 1],
                        self.students[j],
                    )











