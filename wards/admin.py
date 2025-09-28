from django.contrib import admin
from .models import Ward, Bed


@admin.register(Ward)
class WardAdmin(admin.ModelAdmin):
    list_display = ('name', 'ward_type', 'capacity', 'occupied_beds', 'available_beds')
    list_filter = ('ward_type',)
    search_fields = ('name', 'description')
    readonly_fields = ('created_at', 'updated_at')


@admin.register(Bed)
class BedAdmin(admin.ModelAdmin):
    list_display = ('bed_number', 'ward', 'is_occupied')
    list_filter = ('ward', 'is_occupied')
    search_fields = ('bed_number', 'ward__name')
    readonly_fields = ('created_at', 'updated_at')