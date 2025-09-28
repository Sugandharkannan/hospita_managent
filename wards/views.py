from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from .models import Ward, Bed
from .forms import WardForm, BedForm

# ---------------- WARD VIEWS ----------------

@login_required
def ward_list(request):
    """List all wards with search and filter"""
    search_query = request.GET.get('search', '')
    ward_type_filter = request.GET.get('ward_type', '')
    
    wards = Ward.objects.all()
    if search_query:
        wards = wards.filter(Q(name__icontains=search_query) | Q(description__icontains=search_query))
    if ward_type_filter:
        wards = wards.filter(ward_type=ward_type_filter)
    
    paginator = Paginator(wards, 20)
    page_number = request.GET.get('page')
    wards = paginator.get_page(page_number)
    
    context = {
        'wards': wards,
        'search_query': search_query,
        'ward_type_filter': ward_type_filter,
        'ward_types': Ward.WARD_TYPES,
    }
    return render(request, 'wards/ward_list.html', context)


@login_required
def ward_detail(request, pk):
    """View details of a specific ward"""
    ward = get_object_or_404(Ward, pk=pk)
    beds = ward.beds.all()
    
    context = {'ward': ward, 'beds': beds}
    return render(request, 'wards/ward_detail.html', context)


@login_required
def ward_create(request):
    """Create a new ward"""
    if request.method == 'POST':
        form = WardForm(request.POST)
        if form.is_valid():
            ward = form.save()
            messages.success(request, f'Ward "{ward.name}" created successfully!')
            return redirect('wards:ward_detail', pk=ward.pk)
    else:
        form = WardForm()
    
    return render(request, 'wards/ward_form.html', {'form': form})


@login_required
def ward_update(request, pk):
    """Update an existing ward"""
    ward = get_object_or_404(Ward, pk=pk)
    if request.method == 'POST':
        form = WardForm(request.POST, instance=ward)
        if form.is_valid():
            form.save()
            messages.success(request, f'Ward "{ward.name}" updated successfully!')
            return redirect('wards:ward_detail', pk=ward.pk)
    else:
        form = WardForm(instance=ward)
    
    return render(request, 'wards/ward_form.html', {'form': form, 'ward': ward})


@login_required
def ward_delete(request, pk):
    """Delete a ward"""
    ward = get_object_or_404(Ward, pk=pk)
    if request.method == 'POST':
        ward_name = ward.name
        ward.delete()
        messages.success(request, f'Ward "{ward_name}" deleted successfully!')
        return redirect('wards:ward_list')
    
    return render(request, 'wards/ward_confirm_delete.html', {'ward': ward})

# ---------------- BED VIEWS ----------------

@login_required
def bed_list(request):
    """List all beds with search and filter"""
    search_query = request.GET.get('search', '')
    ward_filter = request.GET.get('ward', '')
    status_filter = request.GET.get('status', '')
    
    beds = Bed.objects.select_related('ward').all()
    if search_query:
        beds = beds.filter(Q(bed_number__icontains=search_query) | Q(ward__name__icontains=search_query))
    if ward_filter:
        beds = beds.filter(ward_id=ward_filter)
    if status_filter == 'occupied':
        beds = beds.filter(is_occupied=True)
    elif status_filter == 'available':
        beds = beds.filter(is_occupied=False)
    
    paginator = Paginator(beds, 20)
    page_number = request.GET.get('page')
    beds = paginator.get_page(page_number)
    
    context = {
        'beds': beds,
        'search_query': search_query,
        'ward_filter': ward_filter,
        'status_filter': status_filter,
        'wards': Ward.objects.all(),
    }
    return render(request, 'wards/bed_list.html', context)


@login_required
def bed_create(request):
    """Create a new bed"""
    if request.method == 'POST':
        form = BedForm(request.POST)
        if form.is_valid():
            bed = form.save()
            messages.success(request, f'Bed "{bed.bed_number}" created successfully!')
            return redirect('wards:bed_list')
    else:
        form = BedForm()
    
    return render(request, 'wards/bed_form.html', {'form': form})


@login_required
def bed_update(request, pk):
    """Update an existing bed"""
    bed = get_object_or_404(Bed, pk=pk)
    if request.method == 'POST':
        form = BedForm(request.POST, instance=bed)
        if form.is_valid():
            form.save()
            messages.success(request, f'Bed "{bed.bed_number}" updated successfully!')
            return redirect('wards:bed_list')
    else:
        form = BedForm(instance=bed)
    
    return render(request, 'wards/bed_form.html', {'form': form, 'bed': bed})


@login_required
def bed_delete(request, pk):
    """Delete a bed"""
    bed = get_object_or_404(Bed, pk=pk)
    if request.method == 'POST':
        bed_number = bed.bed_number
        bed.delete()
        messages.success(request, f'Bed "{bed_number}" deleted successfully!')
        return redirect('wards:bed_list')
    
    return render(request, 'wards/bed_confirm_delete.html', {'bed': bed})
