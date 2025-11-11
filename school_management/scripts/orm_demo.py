import os
import sys
import django

# Add the parent directory to the Python path
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE_DIR)

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "school_management.settings")
django.setup()

from apps.students.models import Student
from apps.courses.models import Course
from apps.attendance.models import Attendance
from django.db.models import Count, Q


print("\n✅ ORM DEMO\n")


# -------------------------------
# RETRIEVE ALL STUDENTS
# -------------------------------
print("All Students:")
for stu in Student.objects.all()[:10]:
    print(stu.id, stu.fname, stu.lname)

print("*" * 50)
# -------------------------------
# FILTER EXAMPLES
# -------------------------------
print("\nStudent with id 1:")
students_named_john = Student.objects.filter(id=1)
print(students_named_john.first().fname)

print("*" * 50)

print("\nMale Students:")
male_students = Student.objects.filter(gender="Male")

print(male_students.count())

print("*" * 50)
# -------------------------------
# RELATION EXAMPLE (Student Courses)
# -------------------------------
student = Student.objects.first()
print(f"\nCourses for {student.fname}:")
for c in student.studentcourses_set.select_related('course').all():
    print("→", c.course.name)

print("*" * 50)
# -------------------------------
# UPDATE
# -------------------------------
print("\nUpdating first student’s address...")

student.address = "New Updated Address"
student.save()

print("Updated student:", student.address)

print("*" * 50)
# -------------------------------
# DELETE
# -------------------------------
print("\nDeleting the last student...")

last_student = Student.objects.last()
last_student.delete()

print("Deleted!")


# -------------------------------
# AGGREGATIONS
# -------------------------------
print("\nNumber of students per department:")
from apps.departments.models import Department

result = Department.objects.annotate(total=Count("student"))
for dept in result:
    print(dept.name, "→", dept.total)

print("*" * 50)
# -------------------------------
# COMPLEX QUERIES
# -------------------------------
print("\nStudents with more than 3 attendance records:")

students_attendance = Student.objects.annotate(
    attendance_count=Count("attendance")
).filter(attendance_count__gt=3).order_by("-attendance_count")

for s in students_attendance:
    print(s.fname, s.attendance_count)

print("*" * 50)
print("\n✅ ORM Demo Finished\n")
