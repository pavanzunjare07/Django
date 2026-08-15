
from django.urls import path
from . import views
urlpatterns = [
    path('student/',views.student_view,name='student_view'),
    path('api/student/',views.student_json_view,name='student_json'),
]
