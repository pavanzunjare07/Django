from django.db import models

# Create your models here.

#date, moviename, hero, heroine, rating

#Python Code ==> SOL code ==> Execute ==> Table(database)
class Movie(models.Model):
    date = models.DateField()
    moviename = models.CharField(max_length=40)
    hero = models.CharField(max_length=25)
    heroine = models.CharField(max_length=25)
    rating = models.IntegerField()
