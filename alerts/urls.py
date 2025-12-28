from rest_framework.routers import DefaultRouter
from .views import PriceAlertViewSet

router = DefaultRouter()
router.register("", PriceAlertViewSet, basename="price-alerts")

urlpatterns = router.urls
