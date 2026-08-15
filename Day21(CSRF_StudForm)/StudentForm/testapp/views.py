from django.shortcuts import render
from testapp.forms import StdForm

# Create your views here.
def student_input_view(request):
    #create object of form class
    obj = StdForm()
    return render(request,'testapp/std.html',{'obj':obj})