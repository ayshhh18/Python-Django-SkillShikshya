from django.db import models


class Department(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name


class Course(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.PositiveSmallIntegerField()
    email = models.EmailField(unique=True, null=True, blank=True)
    enrollment_date = models.DateField(null=True, blank=True)
    grade = models.PositiveIntegerField(null=True, blank=True)
    address = models.TextField(blank=True)
    contact = models.CharField(max_length=30, blank=True)
    department = models.ForeignKey(
        Department,
        on_delete=models.PROTECT,
        related_name="students",
    )
    courses = models.ManyToManyField(
        Course,
        related_name="students",
        blank=True,
    )

    def __str__(self):
        return self.name