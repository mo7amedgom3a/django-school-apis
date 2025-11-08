from django.db import models


class Exam(models.Model):
    name = models.CharField(max_length=45)
    status = models.CharField(max_length=45)
    max_mark = models.IntegerField()
    date = models.DateField()

    course = models.ForeignKey(
        "courses.Course",
        on_delete=models.CASCADE
    )

    teacher = models.ForeignKey(
        "teachers.Teacher",
        on_delete=models.CASCADE
    )

    def __str__(self):
        return self.name

