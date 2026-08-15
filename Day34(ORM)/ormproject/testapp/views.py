from django.shortcuts import render
from testapp.models import Employee

# Create your views here.
def retrive_view(request):
    #ORM queries to fetch database records
    #fetch all the records

    emp_list = Employee.objects.all() #select * from Employee
    #gt,gte,lt,lte
    #emp_list = Employee.objects.filter(esal__gte=15000) #lte==>less than or equal to
    #emp_list = Employee.objects.filter(ename__contains='john')
    emp_list = Employee.objects.filter(ename__startswith='a')
     
    return render(request, 'testapp/index.html',{"emp_list":emp_list})
 