
from django.urls import path
from employee import views

urlpatterns = [
    path('',views.home_view),
    path('employee/',views.employee_list,name='employee_list'),
    path('api/employee/',views.employee_api,name='employee_api'),
]