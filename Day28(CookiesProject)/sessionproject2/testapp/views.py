from django.shortcuts import render

# Create your views here.
def home_view(request):
    return render(request,'testapp/home.html')

def age_view(request):
    print(request.COOKIES)

    name = request.GET['name']
    
    response = render(request,'testapp/age.html',{'name':name})
    response.set_cookie('name',name)
    return response

def course_view(request):
    print(request.COOKIES)

    name = request.COOKIES['name']
    age = request.GET['age']

    
    response = render(request, 'testapp/course.html',{'name':name, 'age':age})
    response.set_cookie('age',age)
    return response

def result_view(request):
    print(request.COOKIES)
    name = request.COOKIES['name']
    age = request.COOKIES['age']
    course = request.GET['course']

    response = render(request,'testapp/result.html',{'name':name, 'age':age, 'course':course})

    response.set_cookie('course',course)
    
    return response












