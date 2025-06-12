from django.db import models

# Create your models here.
class Product(models.Model):
    title       = models.CharField(max_length=120) # max_length is REQUIRED
    description = models.TextField(blank=True, null=True) #null means it can be empty in the database or not
    price       = models.DecimalField(max_digits=10000, decimal_places=2)
    summary     = models.TextField(blank=True, null=False) #blank=True means it is required in the rendering
    featured    = models.BooleanField() # null = True, default = True