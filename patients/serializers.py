from rest_framework import serializers
from .models import Patient
from doctors.models import Doctor
from wards.models import Ward, Bed


class PatientSerializer(serializers.ModelSerializer):
    """Serializer for Patient model"""
    assigned_doctor_name = serializers.CharField(source='assigned_doctor.full_name', read_only=True)
    ward_name = serializers.CharField(source='ward.name', read_only=True)
    bed_number = serializers.CharField(source='bed.bed_number', read_only=True)
    age = serializers.ReadOnlyField()
    
    class Meta:
        model = Patient
        fields = [
            'id', 'patient_id', 'first_name', 'last_name', 'full_name', 'age',
            'date_of_birth', 'gender', 'blood_group', 'phone', 'email', 'address',
            'emergency_contact_name', 'emergency_contact_phone', 'medical_history',
            'allergies', 'assigned_doctor', 'assigned_doctor_name', 'ward', 'ward_name',
            'bed', 'bed_number', 'admission_date', 'discharge_date', 'is_admitted',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'patient_id', 'created_at', 'updated_at']
