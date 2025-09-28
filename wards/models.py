from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()


class Ward(models.Model):
    """Ward model for hospital wards"""
    WARD_TYPES = [
        ('general', 'General Ward'),
        ('icu', 'ICU'),
        ('private', 'Private Room'),
        ('emergency', 'Emergency'),
        ('maternity', 'Maternity'),
        ('pediatric', 'Pediatric'),
    ]
    
    name = models.CharField(max_length=100)
    ward_type = models.CharField(max_length=20, choices=WARD_TYPES)
    capacity = models.PositiveIntegerField()
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['name']
    
    def __str__(self):
        return f"{self.name} ({self.get_ward_type_display()})"
    
    @property
    def occupied_beds(self):
        return self.beds.filter(is_occupied=True).count()
    
    @property
    def available_beds(self):
        return self.capacity - self.occupied_beds


class Bed(models.Model):
    """Bed model for hospital beds"""
    ward = models.ForeignKey(Ward, on_delete=models.CASCADE, related_name='beds')
    bed_number = models.CharField(max_length=10)
    is_occupied = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        unique_together = ['ward', 'bed_number']
        ordering = ['ward', 'bed_number']
    
    def __str__(self):
        return f"{self.ward.name} - Bed {self.bed_number}"