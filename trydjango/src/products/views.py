from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
def product_view(*args, **kwargs):
    return HttpResponse("<h1>These are my products</h1>")