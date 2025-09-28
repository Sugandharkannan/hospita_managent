from django.contrib import admin
from .models import Appointment


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('appointment_id', 'patient', 'doctor', 'appointment_date', 'appointment_time', 'status')
    list_filter = ('status', 'appointment_type', 'appointment_date', 'doctor')
    search_fields = ('appointment_id', 'patient__first_name', 'patient__last_name', 'doctor__user__first_name')
    readonly_fields = ('appointment_id', 'created_at', 'updated_at')
    
    fieldsets = (
        ('Appointment Details', {
            'fields': ('appointment_id', 'patient', 'doctor', 'appointment_type', 'appointment_date', 'appointment_time', 'status')
        }),
        ('Medical Information', {
            'fields': ('notes', 'diagnosis', 'prescription')
        }),
        ('System Information', {
            'fields': ('created_by', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('patient', 'doctor__user', 'created_by')