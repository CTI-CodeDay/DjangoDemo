from django.test import TestCase

# Create your tests here.
from django.contrib import admin
from django.urls import path
from pages import views  # ✅ Make sure this import is here

urlpatterns = [
    path("admin/", admin.site.urls),
    path('', views.home_view, name='home'),
]
