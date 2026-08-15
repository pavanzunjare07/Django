from django.shortcuts import render
from testapp.models import Course
# Create your views here.

def home_view(request):
    return render(request,'testapp/home.html')

def course_view(request):
    courses = Course.objects.all()
    return render(request,'testapp/course.html',{'courses':courses})
