# core/api.py
from django.http import JsonResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import SiteStat

@api_view(['GET'])
def health(request):
    stat = SiteStat.objects.first()
    return Response({
        "status": "ok",
        "visits": stat.value
    })
