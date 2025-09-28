from django.db import models
from django.contrib.auth import get_user_model
from patients.models import Patient
from appointments.models import Appointment

User = get_user_model()


class Bill(models.Model):
    """Bill model for patient billing"""
    BILL_TYPES = [
        ('consultation', 'Consultation Fee'),
        ('ward_charges', 'Ward Charges'),
        ('medicines', 'Medicines'),
        ('lab_tests', 'Lab Tests'),
        ('procedures', 'Procedures'),
        ('other', 'Other'),
    ]
    
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('paid', 'Paid'),
        ('partial', 'Partially Paid'),
        ('cancelled', 'Cancelled'),
    ]
    
    bill_id = models.CharField(max_length=20, unique=True)
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='bills')
    appointment = models.ForeignKey(Appointment, on_delete=models.SET_NULL, null=True, blank=True, related_name='bills')
    bill_type = models.CharField(max_length=20, choices=BILL_TYPES)
    description = models.TextField()
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='created_bills')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Bill {self.bill_id} - {self.patient.full_name} ({self.get_bill_type_display()})"
    
    def save(self, *args, **kwargs):
        if not self.bill_id:
            # Generate bill ID
            import uuid
            self.bill_id = f"BILL{str(uuid.uuid4())[:8].upper()}"
        super().save(*args, **kwargs)


class Payment(models.Model):
    """Payment model for tracking payments"""
    PAYMENT_METHODS = [
        ('cash', 'Cash'),
        ('card', 'Card'),
        ('bank_transfer', 'Bank Transfer'),
        ('upi', 'UPI'),
        ('cheque', 'Cheque'),
    ]
    
    bill = models.ForeignKey(Bill, on_delete=models.CASCADE, related_name='payments')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_method = models.CharField(max_length=20, choices=PAYMENT_METHODS)
    payment_date = models.DateTimeField(auto_now_add=True)
    notes = models.TextField(blank=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='created_payments')
    
    class Meta:
        ordering = ['-payment_date']
    
    def __str__(self):
        return f"Payment of ₹{self.amount} for {self.bill}"