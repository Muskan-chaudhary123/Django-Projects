from urllib import request

from django.contrib import admin
from .models import YouTubeUser
from django.core.cache import cache
from django.contrib import messages


# Register your models here.
@admin.action(description='Clear cache for selected users')
def clear_cache(modeladmin, request, queryset):
    
        cache.delete('user_data')
        messages.success(request, 'Cache cleared for selected users.')

@admin.register(YouTubeUser)
class YouTubeUserAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subscriber')
    actions = [clear_cache]


