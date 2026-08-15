
from django.urls import path
from . import views
urlpatterns = [
    
    path('',views.home_view),
    path('movies/',views.movie_list_view),
    path('movies/<int:id>',views.movie_detail_view),
    path('api/movies/',views.movie_json_view),
]
