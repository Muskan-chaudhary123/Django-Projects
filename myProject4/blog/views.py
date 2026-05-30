from django.shortcuts import render
from datetime import datetime

def blog_about(request):
    return render(request, 'blog/blog_about.html')

    
def home(request):
    return render(request, 'home.html')

def about(request):
    return render(request, 'blog/blog_about.html')