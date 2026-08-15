
from django.contrib import admin
from django.urls import path
from testapp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.base_view,name='base'),
    path('movie/',views.movie_view, name='movie'),
    path('sports/',views.sports_view, name='sports'),
    path('politics/',views.politics_view, name='politics'),
    path('tech/',views.tech_view, name='tech'),
]
