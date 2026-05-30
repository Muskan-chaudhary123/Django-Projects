from django.http import HttpResponse
from django.shortcuts import render

def home(request):
    return HttpResponse('<h1>This is the blog Home page</h1>')

def about(request):
    return HttpResponse('<h1>This is the blog about page</h1>')