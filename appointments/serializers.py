from rest_framework import serializers
from .models import Appointment
from patients.models import Patient
from doctors.models import Doctor


class AppointmentSerializer(serializers.ModelSerializer):
    """Serializer for Appointment model"""
    patient_name = serializers.CharField(source='patient.full_name', read_only=True)
    doctor_name = serializers.CharField(source='doctor.full_name', read_only=True)
    
    class Meta:
        model = Appointment
        fields = [
            'id', 'appointment_id', 'patient', 'patient_name', 'doctor', 'doctor_name',
            'appointment_type', 'appointment_date', 'appointment_time', 'status',
            'notes', 'diagnosis', 'prescription', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'appointment_id', 'created_at', 'updated_at']
