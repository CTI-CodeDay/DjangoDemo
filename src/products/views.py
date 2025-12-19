from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
def home_view(asd):
    return HttpResponse("<h1>HELLO WORLD ! <h1>")