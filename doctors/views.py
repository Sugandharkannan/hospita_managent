from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from .models import Doctor
from .forms import DoctorForm


@login_required
def doctor_list(request):
    """List all doctors with search and pagination"""
    search_query = request.GET.get('search', '')
    specialization_filter = request.GET.get('specialization', '')
    
    doctors = Doctor.objects.select_related('user').all()
    
    if search_query:
        doctors = doctors.filter(
            Q(user__first_name__icontains=search_query) |
            Q(user__last_name__icontains=search_query) |
            Q(license_number__icontains=search_query) |
            Q(user__phone__icontains=search_query)
        )
    
    if specialization_filter:
        doctors = doctors.filter(specialization=specialization_filter)
    
    paginator = Paginator(doctors, 20)
    page_number = request.GET.get('page')
    doctors = paginator.get_page(page_number)
    
    context = {
        'doctors': doctors,
        'search_query': search_query,
        'specialization_filter': specialization_filter,
        'specializations': Doctor.SPECIALIZATIONS,
    }
    return render(request, 'doctors/doctor_list.html', context)


@login_required
def doctor_detail(request, pk):
    """View doctor details"""
    doctor = get_object_or_404(Doctor, pk=pk)
    context = {'doctor': doctor}
    return render(request, 'doctors/doctor_detail.html', context)


@login_required
def doctor_create(request):
    """Create a new doctor"""
    if request.method == 'POST':
        form = DoctorForm(request.POST)
        if form.is_valid():
            doctor = form.save()
            messages.success(request, f'Doctor {doctor.full_name} created successfully!')
            return redirect('doctors:doctor_detail', pk=doctor.pk)
    else:
        form = DoctorForm()
    
    context = {'form': form}
    return render(request, 'doctors/doctor_form.html', context)


@login_required
def doctor_edit(request, pk):
    """Edit doctor details"""
    doctor = get_object_or_404(Doctor, pk=pk)
    
    if request.method == 'POST':
        form = DoctorForm(request.POST, instance=doctor)
        if form.is_valid():
            form.save()
            messages.success(request, f'Doctor {doctor.full_name} updated successfully!')
            return redirect('doctors:doctor_detail', pk=doctor.pk)
    else:
        form = DoctorForm(instance=doctor)
    
    context = {'form': form, 'doctor': doctor}
    return render(request, 'doctors/doctor_form.html', context)


@login_required
def doctor_delete(request, pk):
    """Delete a doctor"""
    doctor = get_object_or_404(Doctor, pk=pk)
    
    if request.method == 'POST':
        doctor_name = doctor.full_name
        doctor.user.delete()  # This will also delete the doctor profile
        messages.success(request, f'Doctor {doctor_name} deleted successfully!')
        return redirect('doctors:doctor_list')
    
    context = {'doctor': doctor}
    return render(request, 'doctors/doctor_confirm_delete.html', context)