from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from stocks.serializers import StockPriceSerializer
from .models import StockPrice
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi


class LatestPriceView(APIView):

    @swagger_auto_schema(
        manual_parameters=[
            openapi.Parameter(
                "symbol",
                openapi.IN_QUERY,
                description="Stock symbol (e.g. AAPL)",
                type=openapi.TYPE_STRING,
                required=True,
            )
        ],
        responses={
            200: StockPriceSerializer,
            400: "Symbol is required",
            404: "Price not found",
        },
    )
    def get(self, request):
        symbol = request.query_params.get("symbol")

        if not symbol:
            return Response(
                {"errors": ["symbol query param required"]},
                status=status.HTTP_400_BAD_REQUEST,
            )

        price = (
            StockPrice.objects
            .select_related("stock")    
            .filter(stock__symbol=symbol)
            .order_by("-timestamp")
            .first()
        )

        if not price:
            return Response(
                {"errors": ["price not found"]},
                status=status.HTTP_404_NOT_FOUND,
            )

        serializer = StockPriceSerializer(price)

        return Response(
            {"data": serializer.data},
            status=status.HTTP_200_OK,
        )
