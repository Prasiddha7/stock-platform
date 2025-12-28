from django.urls import path
from .views import LatestPriceView

urlpatterns = [
    path("latest/", LatestPriceView.as_view(), name="latest-price"),
]
