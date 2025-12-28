from celery import shared_task
from django.contrib.auth import get_user_model
from .models import Notification, WebhookSubscription
from .channels.email import send_email
from .channels.webhook import send_webhook

User = get_user_model()

@shared_task
def send_notification(user_id, title, message, payload):
    user = User.objects.get(id=user_id)

    # In-app
    Notification.objects.create(
        user=user,
        channel=Notification.IN_APP,
        title=title,
        message=message,
        payload=payload,
    )

    # Email (mock)
    send_email(user, title, message)

    # Webhooks
    webhooks = WebhookSubscription.objects.filter(user=user, is_active=True)
    for hook in webhooks:
        send_webhook(hook, payload)
