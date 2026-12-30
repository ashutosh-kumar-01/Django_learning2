from django.db import models


class StudentProfile(models.Model):
    name = models.CharField(max_length=100)
    registration_no = models.CharField(max_length=20)
    department = models.CharField(max_length=100)
    skills = models.CharField(max_length=200, blank=True)

    def __str__(self):
        return self.name
