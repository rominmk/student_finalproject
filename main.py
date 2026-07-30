import numpy as np

"""
Final Project
Student Management System

Student:
Romina Mirtaheri

Student ID:
40423603

Advanced Programming
"""

class Person:
    def __init__(self, name, age, national_id): #constructor هست و به محض اینکه شی ساخته بشه این اجرا میشه
        self.name = name #سلف همان شی فعلی
        self.age = age
        self.national_id = national_id

    def show_info(self): # اطلاعات شخص رو نمایش میده
        print("Name:", self.name)
        print("Age:", self.age)
        print("National ID:", self.national_id)


class Student(Person): #کلاس استیودنت از کلاس پرسن ارث بری میکنه

    student_count = 0 #این یک Class Variable .یعنی این متغیر برای کل کلاس است، نه برای یک دانشجوی خاص.
    #مثلا self.student_id مخصوص هر دانشجو است اما student_count بین همه دانشجوها مشترک است.

    @staticmethod #این تابع به اطلاعات هیچ شیئی احتیاج ندارد
    def check_pass(grade):
        return "Pass" if grade >= 10 else "Fail"

    def __init__(self, name, age, national_id, student_id):
        super().__init__(name, age, national_id) # برو سازنده کلاس پدر (Person) را اجرا کن  
#یعنی دیگه لازم نیست اون سه خط توضیح نام سن و... رو بنویسیم چون قبلا داخل کلاس پرسن نوشته شده

        self.student_id = student_id
        self.courses = [] #یک لیست خالی میسازه چئن تعداد دروس مشخص نیست
        self.grades = {} #یک دیکشنری خالی میسازه چون میتونه با نام درس سریع نمره رو پیدا کنه

        Student.student_count += 1

#این تابع یک درس رو میگیره بررسی میکنه ببینه قبلا انتخاب شده یا نه اگه نه اضافه میکنه 
    def add_course(self, course):

        if course in self.courses:
            print("Course already added.")
            return

        self.courses.append(course)

#این تابع برای حذف درس هستش اگه اسم درس یکی بود حذفش میکنه بعدش نمرش رو هم پاک میکنه
    def remove_course(self, course_name):

        for course in self.courses:

            if course.course_name == course_name:

                self.courses.remove(course)

                if course_name in self.grades:
                    del self.grades[course_name]

                print("Course removed successfully.")
                return

        print("Course not found.")

# تابع ثبت نمره دانشجو
    def set_grade(self, course_name, grade):

        try: #این کد را اجرا کن، اگر خطایی پیش آمد برنامه را متوقف نکن

            grade = float(grade) #تبدیل به عدد اعشاری میکنه

            if grade < 0 or grade > 20:
                raise ValueError("Grade must be between 0 and 20.") #این یعنی خودمون خطا ایجاد کردیم

            found = False #متغییر بولی یعنی اول فرض میکیم درس پیدا نشده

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

    @property #وقتی اینو میزاریم یعنی این چیزی که مینویسیم رو از این به بعد مثل یه تابع باهاش برخورد کن دیگه () نمیزاریم
    #وقتی ازش استفاده کنیم هر بار رو نمره های فعلی محاسبه میکنه و نیاز نیست چیزی رو ذخیره کنیم

    def average(self):

        if len(self.grades) == 0:
            return 0 #اگه اینو ننویسیم اگه چیزی نباشه ممکنه خطای زیرودیوایژن بده

        return sum(self.grades.values()) / len(self.grades)

    def print_report(self):

        print("*" * 40)
        print("Student Report")
        print("*" * 40)

        print("Name:", self.name)
        print("Student ID:", self.student_id)
        print("Age:", self.age)

        print("\nGrades:") #\n یعنی رفتن به خط بعد

        if len(self.grades) == 0:
            print("No grades registered.")

        else:

            for course, grade in self.grades.items(): #items(): کلید (نام درس) و مقدار (نمره) دیکشنری را با هم برمی‌گرداند.
                #items() برای پیمایش دیکشنری استفاده می‌شود و در هر بار اجرای حلقه، کلید و مقدار را با هم برمی‌گرداند
                print(f"{course:<25}{grade}")

            print("*" * 40)
            print("Average:", round(self.average, 2)) #معدل دانشجو را با استفاده از Property محاسبه و برمی‌گرداند و تا دو رقم اعشار گرد میکنه

        print("*" * 40)

#این تابع نمره‌های دانشجو را تحلیل می‌کند و میانگین، بیشترین نمره، کمترین نمره، انحراف معیار، تعداد قبولی‌ها و مردودی‌ها را نمایش می‌دهد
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
#تعداد درست هارو میشماره
        print("Passed:", passed)
        print("Failed:", failed)

    def show_info(self):
        super().show_info()
        print("Student ID:", self.student_id)

    def __str__(self):
        return f"{self.name} ({self.student_id})"

    def __repr__(self):
        return self.__str__()
    
#این کلاس برای نگهداری اطلاعات هر درس استفاده می‌شود
class Course:
    def __init__(self, course_name, course_code, units):
        self.course_name = course_name
        self.course_code = course_code
        self.units = units

#مشخص می‌کند هنگام چاپ شیء Course چه متنی نمایش داده شود
    def __str__(self):
        return f"{self.course_name} ({self.course_code})"

#مایش رسمی شیء را مشخص می‌کند و در این پروژه همان خروجی __str__ را برمی‌گرداند
    def __repr__(self):
        return self.__str__()
    
    def show_info(self):
        print("Course:", self.course_name)
        print("Code:", self.course_code)
        print("Units:", self.units)

#این کلاس وظیفه مدیریت کل سیستم آموزشی را بر عهده دارد و لیست دانشجوها و درس‌ها را نگهداری می‌کند
class EducationSystem:
    def __init__(self): #سازنده کلاس است و هنگام ایجاد سیستم آموزشی، لیست دانشجوها و درس‌ها را ایجاد می‌کند
        self.students = []
        self.courses = []

    def add_student(self, student):

        for s in self.students:
            if s.student_id == student.student_id: #بررسی می‌کند شماره دانشجویی تکراری نباشد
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

#دانشجو را با استفاده از شماره دانشجویی حذف می‌کند.
    def remove_student(self, student_id):

        try:

            for student in self.students:

                if student.student_id == student_id:
                    self.students.remove(student)
                    Student.student_count -= 1
                    print("Student removed successfully.")
                    return

            raise ValueError("Student not found.") #اگر دانشجو پیدا نشود، یک خطا ایجاد می‌کند

        except ValueError as error:
            print(error)

    def find_student(self, student_id):

        for student in self.students:

            if student.student_id == student_id:
                return student

        return None
#اطلاعات همه دانشجوهای موجود را نمایش می‌دهد.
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
# Time Complexity ورست کیس پیچیدگیزمانی: O(n^2)
# Space Complexity پیچیدگی فضایی: O(1) الگوریتم فقط از چند متغیر کمکی استفاده می‌کند و حافظه اضافی قابل توجهی مصرف نمی‌کند
# Worst Case: O(n^2) - Best Case: O(n) (because of swapped)
#Best Case (O(n)): اگر لیست از قبل مرتب باشد، به کمک swapped فقط یک بار بررسی می‌شود.
#Average Case (O(n²)): در حالت معمولی تعداد زیادی مقایسه انجام می‌شود.
#Worst Case (O(n²)): اگر لیست کاملاً نامرتب باشد، بیشترین تعداد مقایسه و جابه‌جایی انجام می‌شود.

#این تابع دانشجوها را بر اساس معدل، از بیشترین به کمترین مرتب می‌کند
    def sort_students_by_average(self):

        n = len(self.students)

        for i in range(n): #تعداد دفعات مرتب‌سازی

            swapped = False

            for j in range(n - i - 1): #چون بعد از هر دور، بزرگ‌ترین معدل در جای درست خود قرار می‌گیرد و دیگر نیازی به بررسی دوباره آن نیست؛
                # بنابراین تعداد مقایسه‌ها کمتر می‌شود

                if self.students[j].average < self.students[j + 1].average:

                    self.students[j], self.students[j + 1] = (
                        self.students[j + 1],
                        self.students[j],
                    )

                    swapped = True

            if not swapped:
                break

#این تابع تمام درس‌های موجود در سیستم را نمایش می‌دهد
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
student1.show_info()
print(student1)

print()

student = system.find_student("401001")

if student:
    print("Found Student:", student.name)

print()

print("Student Count:", Student.student_count)

system.remove_student("401002")
print("Student Count:", Student.student_count)

student1.remove_course("Math")
student1.print_report()

student = system.find_student("999999")

if student is None:
    print("Student not found.")