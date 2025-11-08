from django.db import models


class Grade(models.Model):
    full_mark = models.IntegerField()
    student_mark = models.IntegerField()

    def __str__(self):
        return f"{self.student_mark}/{self.full_mark}"

