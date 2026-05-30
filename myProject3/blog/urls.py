from django.urls import path , re_path

from . import views

urlpatterns = [
    path('<str:user_name>/', views.user_name, name='user_name'),
    path('post/<int:post_id>/', views.post_id, name='post_id'),
    
    re_path(r'^user/(?P<user_mail>[\w.%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,4})/$', views.user_mail, name='user_mail'),

    path('article/<int:year>/<int:month>/<int:day>/', views.article_detail, name='article_detail'),

]