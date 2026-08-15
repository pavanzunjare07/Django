from django.shortcuts import render
from testapp.forms import StudentForm
# Create your views here.

def student_view(request):
    

    if request.method == 'POST': # Not an empty form
        form = StudentForm(request.POST) # Form with user details

        if form.is_valid(): # True means authorized person
            # save form data into database
            form.save(commit=True)

            print("Record inserted successfully!")
    form = StudentForm() #Empty form object
    return render(request,'testapp/student.html',{'form':form})
