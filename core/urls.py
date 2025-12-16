from django.urls import path 

# backend/urls.py
from core.views import home
from core.api import health

urlpatterns = [
    path("", home),
    path("api/health/", health),
]
