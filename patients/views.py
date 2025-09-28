from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from .models import Patient
from .forms import PatientForm


@login_required
def patient_list(request):
    """List all patients with search and pagination"""
    search_query = request.GET.get('search', '')
    patients = Patient.objects.all()
    
    if search_query:
        patients = patients.filter(
            Q(first_name__icontains=search_query) |
            Q(last_name__icontains=search_query) |
            Q(patient_id__icontains=search_query) |
            Q(phone__icontains=search_query)
        )
    
    paginator = Paginator(patients, 20)
    page_number = request.GET.get('page')
    patients = paginator.get_page(page_number)
    
    context = {
        'patients': patients,
        'search_query': search_query,
    }
    return render(request, 'patients/patient_list.html', context)


@login_required
def patient_detail(request, pk):
    """View patient details"""
    patient = get_object_or_404(Patient, pk=pk)
    context = {'patient': patient}
    return render(request, 'patients/patient_detail.html', context)


@login_required
def patient_create(request):
    """Create a new patient"""
    if request.method == 'POST':
        form = PatientForm(request.POST)
        if form.is_valid():
            patient = form.save(commit=False)
            patient.created_by = request.user
            patient.save()
            messages.success(request, f'Patient {patient.full_name} created successfully!')
            return redirect('patients:patient_detail', pk=patient.pk)
    else:
        form = PatientForm()
    
    context = {'form': form}
    return render(request, 'patients/patient_form.html', context)


@login_required
def patient_edit(request, pk):
    """Edit patient details"""
    patient = get_object_or_404(Patient, pk=pk)
    
    if request.method == 'POST':
        form = PatientForm(request.POST, instance=patient)
        if form.is_valid():
            form.save()
            messages.success(request, f'Patient {patient.full_name} updated successfully!')
            return redirect('patients:patient_detail', pk=patient.pk)
    else:
        form = PatientForm(instance=patient)
    
    context = {'form': form, 'patient': patient}
    return render(request, 'patients/patient_form.html', context)


@login_required
def patient_delete(request, pk):
    """Delete a patient"""
    patient = get_object_or_404(Patient, pk=pk)
    
    if request.method == 'POST':
        patient_name = patient.full_name
        patient.delete()
        messages.success(request, f'Patient {patient_name} deleted successfully!')
        return redirect('patients:patient_list')
    
    context = {'patient': patient}
    return render(request, 'patients/patient_confirm_delete.html', context)