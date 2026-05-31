from django.shortcuts import render
from .models import YouTubeUser
from django.core.cache import cache 

# Create your views here.
def user_list(request):
    users = cache.get('users_data')
    if not users:
        print("Data not in cache, fetching from database")
        users = YouTubeUser.objects.all()
        cache.set('users', users, timeout=60)  # Cache for 60 seconds
    else:
        print("Data retrieved from cache")
    return render(request, 'user_list.html', {'users': users})