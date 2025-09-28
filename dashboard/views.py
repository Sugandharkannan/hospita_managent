from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.db.models import Count, Sum
from patients.models import Patient
from doctors.models import Doctor
from appointments.models import Appointment
from billing.models import Bill
from wards.models import Ward, Bed
from datetime import datetime, timedelta


# @login_required
def dashboard_view(request):
    """Main dashboard view with statistics"""
    # Get basic statistics
    total_patients = Patient.objects.count()
    total_doctors = Doctor.objects.count()
    total_appointments = Appointment.objects.count()
    total_beds = Bed.objects.count()
    occupied_beds = Bed.objects.filter(is_occupied=True).count()
    free_beds = total_beds - occupied_beds
    
    # Billing summary
    total_bills = Bill.objects.count()
    pending_bills = Bill.objects.filter(status='pending').count()
    paid_bills = Bill.objects.filter(status='paid').count()
    total_revenue = Bill.objects.filter(status='paid').aggregate(total=Sum('amount'))['total'] or 0
    
    # Recent activities
    recent_patients = Patient.objects.order_by('-created_at')[:5]
    upcoming_appointments = Appointment.objects.filter(
        appointment_date__gte=datetime.now().date(),
        status='scheduled'
    ).order_by('appointment_date', 'appointment_time')[:5]
    
    # Ward statistics
    ward_stats = []
    for ward in Ward.objects.all():
        ward_stats.append({
            'ward': ward,
            'occupied': ward.occupied_beds,
            'available': ward.available_beds,
            'capacity': ward.capacity
        })
    
    context = {
        'total_patients': total_patients,
        'total_doctors': total_doctors,
        'total_appointments': total_appointments,
        'total_beds': total_beds,
        'occupied_beds': occupied_beds,
        'free_beds': free_beds,
        'total_bills': total_bills,
        'pending_bills': pending_bills,
        'paid_bills': paid_bills,
        'total_revenue': total_revenue,
        'recent_patients': recent_patients,
        'upcoming_appointments': upcoming_appointments,
        'ward_stats': ward_stats,
    }
    
    return render(request, 'dashboard/dashboard.html', context)