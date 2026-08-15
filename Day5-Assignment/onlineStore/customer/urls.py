from django.contrib import admin
from django.urls import path
from customer import views

urlpatterns = [
    path('profile/',views.profile_view),
    path('dashboard/',views.dashboard_view),
]