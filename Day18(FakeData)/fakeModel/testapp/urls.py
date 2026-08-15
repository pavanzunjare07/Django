from django.urls import path
from testapp import views

urlpatterns = [
    path('student/',views.student_view),
    path('api/',views.student_jsonview),
]