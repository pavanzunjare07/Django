from django.contrib import admin
from testapp.models import Student

class StudentAdmin(admin.ModelAdmin):
    #show these columns in admin list view
    list_display = ['rollno','name','marks','email']

    #add search box (by name or rollnumber)
    search_fields = ['name','rollno']

    #add filter sidebar (by marks)
    list_filter = ['marks']

    #sort by roll number by default
    ordering = ['rollno']

# Register your models here.
admin.site.register(Student)