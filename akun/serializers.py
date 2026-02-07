from rest_framework import serializers
from .models import AkunPengguna


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = AkunPengguna
        fields = ["email", "nama", "password"]

    def create(self, validated_data):
        return AkunPengguna.objects.create_user(
            email=validated_data["email"],
            password=validated_data["password"],
        )
