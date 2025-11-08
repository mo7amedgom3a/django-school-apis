from django.db import models


class Course(models.Model):
    name = models.CharField(max_length=45)
    dept = models.ForeignKey("departments.Department", on_delete=models.CASCADE)

    def __str__(self):
        return self.name
