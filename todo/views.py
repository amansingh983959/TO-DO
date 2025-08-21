from django.shortcuts import render

# Create your views here.
from django.contrib import admin
from django.urls import path
from todo import views  # import view directly

urlpatterns = [
    path('admin/', admin.site.urls),
      # direct view call
]
