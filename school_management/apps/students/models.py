from django.db import models


from django.contrib.auth.models import User
class Student(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    fname = models.CharField(max_length=45)
    lname = models.CharField(max_length=45)
    gender = models.CharField(max_length=10)
    birth_date = models.DateField()
    enroll_date = models.DateField()
    address = models.CharField(max_length=60)
    img_url = models.CharField(max_length=80)

    grade = models.ForeignKey(
        "grades.Grade",
        on_delete=models.SET_NULL,
        null=True
    )

    department = models.ForeignKey(
        "departments.Department",
        on_delete=models.SET_NULL,
        null=True
    )

    def __str__(self):
        return f"{self.fname} {self.lname}"


class StudentCourses(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, default=None)
    course = models.ForeignKey("courses.Course", on_delete=models.CASCADE)

    class Meta:
        unique_together = ("student", "course")

