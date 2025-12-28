from datetime import timezone
import os
from celery import Celery, shared_task

from pricing.models import StockPrice

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
app = Celery("config")
app.config_from_object("django.conf:settings", namespace="CELERY")
app.autodiscover_tasks()
