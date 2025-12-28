from django.db import models

# Create your models here.

class Watchlist(models.Model):
    user = models.ForeignKey("accounts.User", on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    is_default = models.BooleanField(default=False)

class WatchlistItem(models.Model):
    watchlist = models.ForeignKey(Watchlist, on_delete=models.CASCADE)
    stock = models.ForeignKey("stocks.Stock", on_delete=models.CASCADE)
    alert_thresholds = models.JSONField(default=dict)

    class Meta:
        unique_together = ("watchlist", "stock")
