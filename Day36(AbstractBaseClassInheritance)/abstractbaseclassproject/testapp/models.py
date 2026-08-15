
from django.db import models

# Abstract Model Class Inheritance
#Note: ContactInfo class is abstract class and hence table won't be created.
class ContactInfo(models.Model):
    name = models.CharField(max_length=30)
    email = models.EmailField()
    address = models.CharField(max_length=40)

    #make this class as abstract class
    class Meta:
        abstract = True

class Student(ContactInfo):
    rollno = models.IntegerField()
    marks = models.IntegerField()

class Teacher(ContactInfo):
    subject = models.CharField(max_length=30)
    salary = models.FloatField()

# Multi Table Inheritance
class ContactInfo2(models.Model):
    name = models.CharField(max_length=30)
    email = models.EmailField()
    address = models.CharField(max_length=40)

class Student2(ContactInfo2):
    rollno = models.IntegerField()
    marks = models.IntegerField()

class Teacher2(ContactInfo2):
    subject = models.CharField(max_length=30)
    salary = models.FloatField()


#Multilevel Inheritance 
class Person(models.Model):
    name = models.CharField(max_length=30)
    age = models.IntegerField()

class Employee(Person):
    eno = models.IntegerField()
    esal = models.FloatField()

class Manager(Employee):
    exp = models.IntegerField()
    team_size = models.IntegerField()


#Multiple Inheritance is not supported because default id will be same for both parent class 
# But both parent class must have unique fields

# class Parent1(models.Model):
#     f1 = models.CharField(max_length=30)
#     f2 = models.CharField(max_length=30)

# class Parent2(models.Model):
#     f3 = models.CharField(max_length=30)
#     f4 = models.CharField(max_length=30)

# class Child(Parent1,Parent2):
#     f5 = models.CharField(max_length=30)
#     f6 = models.CharField(max_length=30)
