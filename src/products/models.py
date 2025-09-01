from django.db import models

# Create your models here.
class Product(models.Model):
  title = models.CharField(max_length=120) # you have to use max leangth, it is require
  price = models.DecimalField(decimal_places=2, max_digits=10000)
  description = models.TextField(blank=True, null=True) 
  summary = models.TextField()
