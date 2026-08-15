
from django.contrib import admin
from django.urls import path
from testapp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.index_view),
    path('addmovie/',views.add_movie_view),
    path('movielist/',views.list_movie_view)
]
