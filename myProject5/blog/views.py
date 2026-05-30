from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request, 'base.html')

def blog(request):
    students_list = [
        {'name': 'Alice', 'class': '10th'},
        {'name': 'Bob', 'class': '11th'},
        {'name': 'Charlie', 'class': '9th'},
        {'name': 'Diana', 'class': '12th'}
    ]
    return render(request, 'blog_home.html',{'students': students_list})