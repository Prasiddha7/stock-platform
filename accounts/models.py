from django.db import models
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin
from django.utils import timezone
from .managers import UserManager

class User(AbstractBaseUser, PermissionsMixin):
    ADMIN = "ADMIN"
    PREMIUM = "PREMIUM"
    STANDARD = "STANDARD"

    ACCOUNT_TIERS = [
        (ADMIN, "Admin"),
        (PREMIUM, "Premium"),
        (STANDARD, "Standard"),
    ]

    email = models.EmailField(unique=True)
    full_name = models.CharField(max_length=255)
    account_tier = models.CharField(
        max_length=20, choices=ACCOUNT_TIERS, default=STANDARD
    )
    user_timezone = models.CharField(max_length=50, default="UTC")
    preferred_currency = models.CharField(max_length=10, default="USD")

    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)

    created_at = models.DateTimeField(default=timezone.now)

    objects = UserManager()

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["full_name"]

    def deactivate(self):
        self.is_active = False
        self.save(update_fields=["is_active"])

    def __str__(self):
        return self.email