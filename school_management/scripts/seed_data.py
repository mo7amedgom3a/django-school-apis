import os
import sys
import django
import random
from faker import Faker

# Add the parent directory to the Python path
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE_DIR)

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "school_management.settings")
django.setup()

from apps.students.models import Student, StudentCourses
from apps.courses.models import Course
from apps.departments.models import Department
from apps.teachers.models import Teacher
from apps.homework.models import Homework, StudentsHomework
from apps.exams.models import Exam
from apps.attendance.models import Attendance
from apps.grades.models import Grade

fake = Faker()


def create_departments(n=4):
    print("Creating Departments...")
    for _ in range(n):
        Department.objects.create(name=fake.word().capitalize())
    print("Departments Created!\n")


def create_teachers(n=10):
    print("Creating Teachers...")
    departments = list(Department.objects.all())
    for _ in range(n):
        Teacher.objects.create(
            name=fake.name(),
            specialization=fake.job(),
            age=random.randint(25, 60),
            department=random.choice(departments)
        )
    print("Teachers Created!\n")


def create_courses(n=12):
    print("Creating Courses...")
    departments = list(Department.objects.all())
    for _ in range(n):
        Course.objects.create(
            name=fake.word().capitalize(),
            dept=random.choice(departments),
        )
    print("Courses Created!\n")


def create_students(n=50):
    print("Creating Students...")
    departments = list(Department.objects.all())

    for _ in range(n):
        Student.objects.create(
            fname=fake.first_name(),
            lname=fake.last_name(),
            gender=random.choice(['Male', 'Female']),
            birth_date=fake.date_of_birth(minimum_age=10, maximum_age=20),
            enroll_date=fake.date_this_decade(),
            address=fake.address(),
            img_url=fake.image_url(),
            department=random.choice(departments),
        )
    print("Students Created!\n")


def enroll_students_in_courses():
    print("Enrolling Students To Courses...")
    students = list(Student.objects.all())
    courses = list(Course.objects.all())

    for student in students:
        selected = random.sample(courses, random.randint(2, 5))
        for c in selected:
            StudentCourses.objects.get_or_create(student=student, course=c)

    print("Students Enrolled!\n")


def create_homework(n=50):
    print("Creating Homework...")
    teachers = list(Teacher.objects.all())
    courses = list(Course.objects.all())

    for _ in range(n):
        Homework.objects.create(
            title=fake.sentence(),
            description=fake.text(),
            due_date=fake.date_time_this_year(),
            file_url=fake.url(),
            teacher=random.choice(teachers),
            course=random.choice(courses)
        )
    print("Homework Created!\n")


def create_exams(n=20):
    print("Creating Exams...")
    teachers = list(Teacher.objects.all())
    courses = list(Course.objects.all())

    for _ in range(n):
        Exam.objects.create(
            name=fake.word(),
            status="scheduled",
            max_mark=100,
            date=fake.date_this_year(),
            teacher=random.choice(teachers),
            course=random.choice(courses),
        )
    print("Exams Created!\n")


def create_attendance(n=200):
    print("Creating Attendance Records...")
    students = list(Student.objects.all())
    courses = list(Course.objects.all())

    for _ in range(n):
        Attendance.objects.create(
            date=fake.date_this_year(),
            status=random.choice([True, False]),
            student=random.choice(students),
            course=random.choice(courses)
        )
    print("Attendance Records Created!\n")


def run():
    create_departments()
    create_teachers()
    create_courses()
    create_students()
    enroll_students_in_courses()
    create_homework()
    create_exams()
    create_attendance()
    print("✅ Dummy Data Generation Completed Successfully!")


if __name__ == "__main__":
    run()
