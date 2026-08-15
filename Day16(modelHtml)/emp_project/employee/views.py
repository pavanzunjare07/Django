from django.shortcuts import render
from employee.models import Employee
from django.http import JsonResponse
# Create your views here.

def home_view(request):
    return render(request, 'employee/index.html')

def employee_list(request):
    employee = Employee.objects.all()
    dict = {
        'employee':employee
    }
    return render(request,'employee/emp_list.html',dict)

def employee_api(request):
    employee = Employee.objects.all().values('id','name','age','department','email' )
    return JsonResponse(list(employee),safe=False)