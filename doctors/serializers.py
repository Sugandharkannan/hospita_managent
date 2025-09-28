from rest_framework import serializers
from .models import Doctor


class DoctorSerializer(serializers.ModelSerializer):
    full_name = serializers.ReadOnlyField()
    email = serializers.ReadOnlyField()
    phone = serializers.ReadOnlyField()

    class Meta:
        model = Doctor
        fields = [
            "id",
            "user",
            "full_name",
            "email",
            "phone",
            "specialization",
            "license_number",
            "experience_years",
            "consultation_fee",
            "is_available",
            "bio",
            "created_at",
            "updated_at",
        ]
        read_only_fields = [
            "id",
            "created_at",
            "updated_at",
            "full_name",
            "email",
            "phone",
        ]
