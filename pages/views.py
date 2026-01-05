from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
def home_views(request, *args, **kwargs): # *args, **kwargs
        return HttpResponse("<h1>Hello World</h1>") #string of HTML code
