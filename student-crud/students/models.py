from django.db import models


class Student(models.Model):
    roll_no = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=100)
    email = models.EmailField()
    department = models.CharField(max_length=50)
    age = models.PositiveIntegerField()

    def __str__(self):
        return self.name
