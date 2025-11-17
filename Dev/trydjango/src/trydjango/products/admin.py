from django.contrib import admin
from .models import Product # imports class from .models

# Register your models here.
admin.site.register(Product)