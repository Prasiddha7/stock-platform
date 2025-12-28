from django.db import models
from django.conf import settings
from accounts.models import User
from stocks.models import Stock

class PriceAlert(models.Model):
    ABOVE = "ABOVE"
    BELOW = "BELOW"
    PERCENT = "PERCENT"

    TYPES = [
        (ABOVE, "Above"),
        (BELOW, "Below"),
        (PERCENT, "Percent Change"),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    stock = models.ForeignKey(Stock, on_delete=models.CASCADE)
    alert_type = models.CharField(max_length=20, choices=TYPES)
    value = models.DecimalField(max_digits=10, decimal_places=2)
    window_minutes = models.IntegerField(null=True, blank=True)
    is_active = models.BooleanField(default=True)
