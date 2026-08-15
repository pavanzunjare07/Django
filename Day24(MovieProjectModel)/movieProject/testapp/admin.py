from django.contrib import admin
from testapp.models import Movie

# Register your models here.

#date, moviename, hero, heroine, rating
class MovieAdmin(admin.ModelAdmin):
    list_display = ['date','moviename','hero','heroine','rating']
admin.site.register(Movie,MovieAdmin)

# Admin ===> Superuser
# 1. py manage.py createsuperuser
