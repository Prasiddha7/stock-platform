from django.shortcuts import render

# Create your views here.

from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated
from .models import Watchlist
from .serializers import WatchlistSerializer

class WatchlistViewSet(ModelViewSet):
    serializer_class = WatchlistSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return (
            Watchlist.objects.filter(user=self.request.user)
            .prefetch_related("items__stock"))
    
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)