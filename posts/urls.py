from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('posts/', views.post_list, name='post_list'),
    path('posts/latest/', views.latest_post, name='latest_post'),
    path('posts/<int:pk>/', views.post_detail, name='post_detail'),
]