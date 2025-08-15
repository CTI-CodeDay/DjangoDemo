from django.db import models

# Create your models here.
class Product(models.Model):
    title       = models.CharField(max_length=120) # max_length = required
    description = models.TextField(blank=True,null=True)
    price       = models.DecimalField(decimal_places=2, max_digits=1000)
    summary     = models.TextField(blank=False, null=False)
    featured    = models.BooleanField() # null=True or default=True for any past objects

    # blank makes the field required when entering a new object in the database, while null makes it so that the value can be null within the database