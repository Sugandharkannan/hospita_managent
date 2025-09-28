from rest_framework import serializers
from .models import Ward, Bed


class BedSerializer(serializers.ModelSerializer):
    """Serializer for Bed model"""
    ward_name = serializers.CharField(source='ward.name', read_only=True)
    
    class Meta:
        model = Bed
        fields = [
            'id', 'ward', 'ward_name', 'bed_number', 'is_occupied',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']


class WardSerializer(serializers.ModelSerializer):
    """Serializer for Ward model"""
    beds = BedSerializer(many=True, read_only=True)
    occupied_beds = serializers.ReadOnlyField()
    available_beds = serializers.ReadOnlyField()
    
    class Meta:
        model = Ward
        fields = [
            'id', 'name', 'ward_type', 'capacity', 'description',
            'occupied_beds', 'available_beds', 'beds', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']
