
from django.contrib import admin
from django.urls import path
from testapp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.news_info),
    path('movies/',views.movie_view),
    path('sports/',views.sport_view),
    path('politics/',views.politics_view),
]
