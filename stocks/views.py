from django.db.models import Avg, Min, Max, StdDev
from rest_framework.generics import ListAPIView
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import Stock
from .serializers import StockSerializer,StockPriceSerializer
from accounts.permissions import IsAdmin

# Create your views here.

class StockListAPIView(ListAPIView):
    queryset = Stock.objects.filter(is_active=True)
    serializer_class = StockSerializer

    # def get_permissions(self):
    #     if self.action in ["create", "update", "partial_update"]:
    #         return [IsAdmin()]
    #     return []

class LatestPriceAPIView(APIView):
    def get(self, request, symbol):
        stock = Stock.objects.get(symbol=symbol)
        price = stock.prices.first()
        return Response(StockPriceSerializer(price).data)
    
class HistoricalPriceAPIView(APIView):
    def get(self, request, symbol):
        stock = Stock.objects.get(symbol=symbol)
        qs = stock.prices.filter(
            timestamp__range=[
                request.query_params.get("from"),
                request.query_params.get("to"),
            ]
        )
        return Response(StockPriceSerializer(qs, many=True).data)
    
class PriceAnalyticsAPIView(APIView):
    def get(self, request, symbol):
        stock = Stock.objects.get(symbol=symbol)
        data = stock.prices.aggregate(
            min_price=Min("price"),
            max_price=Max("price"),
            avg_price=Avg("price"),
            volatility=StdDev("price"),
        )
        return Response(data)


