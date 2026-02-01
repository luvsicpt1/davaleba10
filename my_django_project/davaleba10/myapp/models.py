from django.db import models


class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    email = models.EmailField()

    def __str__(self):
        return self.name


class Teacher(models.Model):
    full_name = models.CharField(max_length=150)
    experience = models.PositiveIntegerField()
    phone = models.CharField(max_length=15)

    def __str__(self):
        return self.full_name


class Course(models.Model):
    title = models.CharField(max_length=200)
    duration = models.FloatField()
    description = models.TextField()

    def __str__(self):
        return self.title