
from django.contrib import admin
from django.urls import path
from testapp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.home_view,name='home'),
    path('age/',views.age_view,name='age'),
    path('course/',views.course_view,name='course'),
    path('result/',views.result_view,name='result'),
]
