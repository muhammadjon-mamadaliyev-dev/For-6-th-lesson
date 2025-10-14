from django.db import models

# Create your models here.

class Dokon(models.Model):
    nomi = models.CharField(max_length=30)
    manzili = models.CharField(max_length=100)
    
class Mahsulot(models.Model):
    nomi = models.CharField(max_length=50)
    narxi = models.FloatField()
    dokon = models.ForeignKey(Dokon, on_delete=models.CASCADE, related_name="mahsulotlar")