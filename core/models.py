from django.db import models

# Create your models here.
class Movie(models.Model):
    nomi = models.CharField(max_length=100)
    yil = models.IntegerField()
    rejissor = models.CharField(max_length=50)
    janr = models.CharField(choices=[
        ("comedia", "Camediya"),
        ("Animated", "Animated"),
        ("drama", "Drama"),
        ("Action", "Action"),
        ("horror", "Horror")
    ])