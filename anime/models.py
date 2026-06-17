# models.py

from django.db import models

class Anime(models.Model):
    title = models.CharField(max_length=200)
    genre = models.CharField(max_length=100)
    rating = models.FloatField()

    def __str__(self):
        return self.title