from django.urls import path 

from .views import *

from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', blog_about, name='blog_about'),
]
