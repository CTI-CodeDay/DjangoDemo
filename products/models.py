from django.db import models

# Create your models here.
# models.Model is the base class for all models in Django. It provides a lot of functionality, such as saving to the database, querying, etc. 
# You put this in the paranthesis for inheritance. To tell Django that this is a model, you need to inherit from models.Model.
class Product(models.Model):
    title       = models.CharField(max_length=120)
    description = models.TextField(blank = True, null = True)
    price       = models.DecimalField(blank = False, decimal_places=2, max_digits=10000)
    summary     = models.TextField(blank = True)
    featured    = models.BooleanField(default=False)