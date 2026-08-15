import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'fakeModel.settings')
import django
django.setup()
from testapp.models import Student
from faker import Faker
fake = Faker()

def generate(n):
    course = ['BCA','MCA','B.Tech','MCS','BA','MA','B.Com','M.Com','M.Tech']
    for i in range(n):
        fname = fake.name()
        fcourse = fake.random_element(elements=course)
        fdate = fake.date()

        Student.objects.get_or_create(rollno=frollno,name=fname,course=fcourse,date=fdate)

n = int(input('Enter Number of Records:'))
generate(n)
print("Record inserted Successfully..")