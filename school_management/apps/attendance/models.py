from django.db import models


class Attendance(models.Model):
    date = models.DateField()
    status = models.BooleanField()   # 1 = present, 0 = absent

    student = models.ForeignKey(
        "students.Student",
        on_delete=models.CASCADE
    )

    course = models.ForeignKey(
        "courses.Course",
        on_delete=models.CASCADE
    )

    def __str__(self):
        return f"{self.student} - {self.course} - {self.date}"
