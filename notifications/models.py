from django.db import models
from django.conf import settings

from accounts.models import User

class Notification(models.Model):
    IN_APP = "IN_APP"
    EMAIL = "EMAIL"
    WEBHOOK = "WEBHOOK"

    CHANNELS = [
        (IN_APP, "In App"),
        (EMAIL, "Email"),
        (WEBHOOK, "Webhook"),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    channel = models.CharField(max_length=20, choices=CHANNELS)
    title = models.CharField(max_length=255)
    message = models.TextField()
    payload = models.JSONField(default=dict, blank=True)

    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)


class WebhookSubscription(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    target_url = models.URLField()
    is_active = models.BooleanField(default=True)
    secret = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)

