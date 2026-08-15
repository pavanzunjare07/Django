from django.db import models

# Create your models here.
class Student(models.Model):
    #rollno and name
    rollno = models.IntegerField()
    name = models.CharField(max_length=40)
    