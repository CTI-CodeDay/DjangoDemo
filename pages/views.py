from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
def home_view(*args, **kwargs): # *args, **kwargs 
    return HttpResponse("Hello World")  # string of HTML code
