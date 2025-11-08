from django.db import models


class Homework(models.Model):
    title = models.CharField(max_length=100)
    description = models.CharField(max_length=300)
    due_date = models.DateTimeField()
    file_url = models.CharField(max_length=150)

    teacher = models.ForeignKey(
        "teachers.Teacher",
        on_delete=models.CASCADE
    )

    course = models.ForeignKey(
        "courses.Course",
        on_delete=models.CASCADE
    )

    def __str__(self):
        return self.title


class StudentsHomework(models.Model):
    student = models.ForeignKey("students.Student", on_delete=models.CASCADE)
    homework = models.ForeignKey(Homework, on_delete=models.CASCADE)
    submission_date = models.DateTimeField(null=True, blank=True)
    status = models.BooleanField()    # 1 = submitted, 0 = not submitted

    class Meta:
        unique_together = ("student", "homework")
