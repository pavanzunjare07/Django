import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'miproject2.settings')
import django
django.setup()

from faker import Faker
from testapp.models import Employee
from random import *

faker = Faker()
def populate(n):
    for i in range(n):
        feno = randint(1001,9999)
        fename = faker.name()
        fesal = randint(10000,50000)
        feaddr = faker.city()

        emp_record = Employee.objects.get_or_create(
            eno=feno,
            ename=fename,
            esal=fesal,
            eaddr=feaddr
        )

n = int(input("Enter How many employee:"))
populate(n)
print(f'{n} Employees inserted successfully..!')