from django.contrib import admin
from .models import Bill, Payment


class PaymentInline(admin.TabularInline):
    model = Payment
    extra = 0
    readonly_fields = ('payment_date',)


@admin.register(Bill)
class BillAdmin(admin.ModelAdmin):
    list_display = ('bill_id', 'patient', 'bill_type', 'amount', 'status', 'created_at')
    list_filter = ('bill_type', 'status', 'created_at')
    search_fields = ('bill_id', 'patient__first_name', 'patient__last_name')
    readonly_fields = ('bill_id', 'created_at', 'updated_at')
    inlines = [PaymentInline]
    
    fieldsets = (
        ('Bill Information', {
            'fields': ('bill_id', 'patient', 'appointment', 'bill_type', 'description', 'amount', 'status')
        }),
        ('System Information', {
            'fields': ('created_by', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('patient', 'appointment', 'created_by')


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('bill', 'amount', 'payment_method', 'payment_date', 'created_by')
    list_filter = ('payment_method', 'payment_date')
    search_fields = ('bill__bill_id', 'bill__patient__first_name', 'bill__patient__last_name')
    readonly_fields = ('payment_date',)
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('bill__patient', 'created_by')