from django.contrib import admin
from django.urls import path
from reviews import views

urlpatterns = [
    path('', views.home, name='home'),
    path('movie/<int:id>/', views.movie_detail, name='movie_detail'),
    path('reviewer/<int:id>/', views.reviewer_detail, name='reviewer_detail'),
]
