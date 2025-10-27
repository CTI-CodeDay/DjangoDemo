from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def prod_view(*args, **kwargs):
    return HttpResponse("<h1>hi</h1>")