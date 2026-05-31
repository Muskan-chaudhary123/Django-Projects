from django.urls import path
from . import views

urlpatterns = [
    path('', views.send_bulk_emails, name='send_bulk_emails'),
]