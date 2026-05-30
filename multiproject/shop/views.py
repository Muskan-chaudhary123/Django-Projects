from django.http import HttpResponse
from django.shortcuts import render

def home(request):
    return HttpResponse('<h1>This is the Shop Home page</h1>')

def product(request):
    return HttpResponse('<h1>This is the Shop product page</h1>')