from django.contrib import admin
from django.urls import path, include
from ModelApp import views

urlpatterns = [
    path('', views.index, name="home"),
    path('users/', views.AddUser, name="users")
]