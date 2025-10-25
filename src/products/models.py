from django.db import models

class Product(models.Model):
    title = models.CharField(max_length=200)  # max_length is required
    description = models.TextField(blank=True)          # for long text
    price = models.DecimalField(max_digits=10, decimal_places=2)
    summary = models.TextField(default='No summary provided.')
