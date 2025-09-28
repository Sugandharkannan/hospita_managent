from rest_framework import serializers
from .models import Bill, Payment
from patients.models import Patient
from appointments.models import Appointment


class PaymentSerializer(serializers.ModelSerializer):
    """Serializer for Payment model"""
    
    class Meta:
        model = Payment
        fields = [
            'id', 'amount', 'payment_method', 'payment_date', 'notes', 'created_by'
        ]
        read_only_fields = ['id', 'payment_date']


class BillSerializer(serializers.ModelSerializer):
    """Serializer for Bill model"""
    patient_name = serializers.CharField(source='patient.full_name', read_only=True)
    payments = PaymentSerializer(many=True, read_only=True)
    total_paid = serializers.SerializerMethodField()
    remaining_amount = serializers.SerializerMethodField()
    
    class Meta:
        model = Bill
        fields = [
            'id', 'bill_id', 'patient', 'patient_name', 'appointment', 'bill_type',
            'description', 'amount', 'status', 'payments', 'total_paid', 'remaining_amount',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'bill_id', 'created_at', 'updated_at']
    
    def get_total_paid(self, obj):
        return sum(payment.amount for payment in obj.payments.all())
    
    def get_remaining_amount(self, obj):
        total_paid = self.get_total_paid(obj)
        return obj.amount - total_paid
