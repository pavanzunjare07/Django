
from django.contrib import admin
from django.urls import path, include
from testapp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.home_page, name='home'),
    path('java/',views.java_page_view, name='java'),
    path('python/',views.python_page_view,name='python'),
    path('apti/',views.apti_page_view,name='apti'),
    path('accounts/',include('django.contrib.auth.urls')),
    path('logout/',views.logout_view),
    path('signup/',views.signup_view),
]

