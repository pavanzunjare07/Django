
from django.contrib import admin
from django.urls import path
from testapp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('hello/',views.HelloWorld.as_view()),
    path('temp/',views.TemplateCBV.as_view()),
    path('temp2/',views.TemplateCBV2.as_view()),
]
