from django.db import models

class Car(models.Model):
    nomi = models.CharField(max_length=100)
    narxi = models.IntegerField()
    rangi = models.CharField(max_length=50)

    def __str__(self):
        return self.nomi

class Kitob(models.Model):
    nomi = models.CharField(max_length=100)
    muallif = models.CharField(max_length=100)
    narxi = models.IntegerField()

    def __str__(self):
        return self.nomi