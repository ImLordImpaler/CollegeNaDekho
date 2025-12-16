# core/views.py
from django.shortcuts import render
from .models import SiteStat

def home(request):
    stat = SiteStat.objects.first()
    return render(request, "home.html", {"stat": stat})
