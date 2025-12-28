from rest_framework import serializers
from .models import User

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = (
            "id",
            "email",
            "full_name",
            "account_tier",
            "timezone",
            "preferred_currency",
            "is_active",
        )
        read_only_fields = ("email", "account_tier")

