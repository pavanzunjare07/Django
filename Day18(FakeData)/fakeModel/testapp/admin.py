from django.contrib import admin
from testapp.models import Student

class studentAdmin(admin.ModelAdmin):
    list_display = ['id','name','course','date']
    search_fields = ['id','course']
    list_filter = ['id']
# Register your models here.
admin.site.register(Student,studentAdmin)