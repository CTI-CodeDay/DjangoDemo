from django.http import HttpResponse
from django.shortcuts import render

def home_view(*args, **kwargs): # *args, **kwargs
    return "<h1>Hello World<h1>" # String of HTML code

