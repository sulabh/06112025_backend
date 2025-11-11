from django.urls import path
from . import views

urlpatterns = [
    path('', views.blog_list, name='blog_list'),
    path('api/blogs/', views.blog_api, name='blog_api'),
    path('api/quiz/', views.quiz_api, name='quiz_api'),
    path('api/conditions/', views.conditions_api, name='conditions_api'),
]