from django.shortcuts import render

# Create your views here.
def student_data(request):
    student_profile = {
        'name':' Nobita',
        'age': 25,
        'course':' Python Full Stack',
    }
    return render(request,'testapp/index.html',student_profile)