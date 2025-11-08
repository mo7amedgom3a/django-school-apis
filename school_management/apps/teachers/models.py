from django.db import models


class Teacher(models.Model):
    name = models.CharField(max_length=45)
    specialization = models.CharField(max_length=45)
    age = models.IntegerField()

    department = models.ForeignKey(
        "departments.Department",
        on_delete=models.SET_NULL,
        null=True
    )

    def __str__(self):
        return self.name
