from django.shortcuts import render

from django.http import HttpResponse

def post_id(request,post_id):
    return HttpResponse(f'<h1>Post ID: {post_id}</h1>')

def user_name(request,user_name):
    return HttpResponse(f'<h1>Username: {user_name}</h1>')

def user_mail(request,user_mail):
    return HttpResponse(f'<h1>User Mail: {user_mail}</h1>')

def article_detail(request,**kwargs):
    year = kwargs.get('year')
    month = kwargs.get('month')
    day = kwargs.get('day')
    return HttpResponse(f'<h1>Article Date: {year}-{month}-{day}</h1>')