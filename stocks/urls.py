from django.urls import path
from .views import (
    StockListAPIView,
    LatestPriceAPIView,
    HistoricalPriceAPIView,
    PriceAnalyticsAPIView,

)

urlpatterns = [
    path("", StockListAPIView.as_view()),
    path("<str:symbol>/latest/", LatestPriceAPIView.as_view()),
    path("<str:symbol>/history/", HistoricalPriceAPIView.as_view()),
    path("<str:symbol>/analytics/", PriceAnalyticsAPIView.as_view()),
]
