from django.contrib import admin
from blog.models import Student
from blog.models import Profile

# Register your models here.
@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('name' , 'age','email')
    search_fields = ('name' , 'email')
    list_filter = ('age','name')

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('title','experience' , 'passkey')
    ordering = ('-title',)
