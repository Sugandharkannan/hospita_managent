from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q, Sum
from django.http import HttpResponse
from django.template.loader import render_to_string
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from io import BytesIO

from .models import Bill, Payment
from .forms import BillForm, PaymentForm


@login_required
def bill_list(request):
    """List all bills with search, filters, and pagination."""
    search_query = request.GET.get('search', '').strip()
    status_filter = request.GET.get('status', '')
    bill_type_filter = request.GET.get('bill_type', '')

    bills = Bill.objects.select_related('patient', 'appointment', 'created_by').all()

    # Apply search filter
    if search_query:
        bills = bills.filter(
            Q(patient__first_name__icontains=search_query) |
            Q(patient__last_name__icontains=search_query) |
            Q(bill_id__icontains=search_query) |
            Q(description__icontains=search_query)
        )

    # Apply status filter
    if status_filter:
        bills = bills.filter(status=status_filter)

    # Apply bill type filter
    if bill_type_filter:
        bills = bills.filter(bill_type=bill_type_filter)

    # Pagination
    paginator = Paginator(bills, 20)
    page_number = request.GET.get('page')
    bills_page = paginator.get_page(page_number)

    # Totals
    total_amount = bills.aggregate(total=Sum('amount'))['total'] or 0
    paid_amount = bills.filter(status='paid').aggregate(total=Sum('amount'))['total'] or 0
    pending_amount = bills.filter(status='pending').aggregate(total=Sum('amount'))['total'] or 0

    context = {
        'bills': bills_page,
        'search_query': search_query,
        'status_filter': status_filter,
        'bill_type_filter': bill_type_filter,
        'status_choices': Bill.STATUS_CHOICES,
        'bill_type_choices': Bill.BILL_TYPES,
        'total_amount': total_amount,
        'paid_amount': paid_amount,
        'pending_amount': pending_amount,
    }
    return render(request, 'billing/bill_list.html', context)


@login_required
def bill_detail(request, pk):
    """View details of a specific bill."""
    bill = get_object_or_404(Bill, pk=pk)
    payments = bill.payments.all()

    total_paid = payments.aggregate(total=Sum('amount'))['total'] or 0
    remaining_amount = bill.amount - total_paid

    context = {
        'bill': bill,
        'payments': payments,
        'total_paid': total_paid,
        'remaining_amount': remaining_amount,
    }
    return render(request, 'billing/bill_detail.html', context)


@login_required
def bill_create(request):
    """Create a new bill."""
    if request.method == 'POST':
        form = BillForm(request.POST)
        if form.is_valid():
            bill = form.save(commit=False)
            bill.created_by = request.user
            bill.save()
            messages.success(request, f'✅ Bill "{bill.bill_id}" created successfully!')
            return redirect('billing:bill_detail', pk=bill.pk)
    else:
        form = BillForm()

    return render(request, 'billing/bill_form.html', {'form': form})


@login_required
def bill_edit(request, pk):
    """Edit an existing bill."""
    bill = get_object_or_404(Bill, pk=pk)

    if request.method == 'POST':
        form = BillForm(request.POST, instance=bill)
        if form.is_valid():
            form.save()
            messages.success(request, f'✅ Bill "{bill.bill_id}" updated successfully!')
            return redirect('billing:bill_detail', pk=bill.pk)
    else:
        form = BillForm(instance=bill)

    return render(request, 'billing/bill_form.html', {'form': form, 'bill': bill})


@login_required
def bill_delete(request, pk):
    """Delete a bill."""
    bill = get_object_or_404(Bill, pk=pk)

    if request.method == 'POST':
        bill_id = bill.bill_id
        bill.delete()
        messages.success(request, f'🗑️ Bill "{bill_id}" deleted successfully!')
        return redirect('billing:bill_list')

    return render(request, 'billing/bill_confirm_delete.html', {'bill': bill})


@login_required
def payment_create(request, pk):
    """Create a payment for a bill and update its status."""
    bill = get_object_or_404(Bill, pk=pk)

    if request.method == 'POST':
        form = PaymentForm(request.POST)
        if form.is_valid():
            payment = form.save(commit=False)
            payment.bill = bill
            payment.created_by = request.user
            payment.save()

            # Update bill status based on total paid
            total_paid = bill.payments.aggregate(total=Sum('amount'))['total'] or 0
            if total_paid >= bill.amount:
                bill.status = 'paid'
            elif total_paid > 0:
                bill.status = 'partial'
            else:
                bill.status = 'pending'
            bill.save()

            messages.success(request, f'💰 Payment of ₹{payment.amount} recorded successfully!')
            return redirect('billing:bill_detail', pk=bill.pk)
    else:
        form = PaymentForm()

    return render(request, 'billing/payment_form.html', {'form': form, 'bill': bill})


@login_required
def bill_pdf(request, pk):
    """Generate a PDF invoice for a bill."""
    bill = get_object_or_404(Bill, pk=pk)
    payments = bill.payments.all()
    total_paid = payments.aggregate(total=Sum('amount'))['total'] or 0
    remaining = bill.amount - total_paid

    buffer = BytesIO()
    p = canvas.Canvas(buffer, pagesize=letter)
    width, height = letter

    # Header
    p.setFont("Helvetica-Bold", 16)
    p.drawString(150, height - 80, "HOSPITAL MANAGEMENT SYSTEM")
    p.setFont("Helvetica", 12)
    p.drawString(150, height - 100, "Bill Invoice")

    # Bill details
    y = height - 140
    p.setFont("Helvetica-Bold", 12)
    p.drawString(100, y, f"Bill ID: {bill.bill_id}")
    y -= 20

    p.setFont("Helvetica", 11)
    p.drawString(100, y, f"Patient: {bill.patient.full_name}")
    y -= 15
    p.drawString(100, y, f"Date: {bill.created_at.strftime('%Y-%m-%d')}")
    y -= 15
    p.drawString(100, y, f"Description: {bill.description}")
    y -= 15
    p.drawString(100, y, f"Amount: ₹{bill.amount}")
    y -= 15
    p.drawString(100, y, f"Status: {bill.get_status_display()}")
    y -= 15
    p.drawString(100, y, f"Total Paid: ₹{total_paid}")
    y -= 15
    p.drawString(100, y, f"Remaining: ₹{remaining}")

    p.showPage()
    p.save()

    buffer.seek(0)
    response = HttpResponse(buffer, content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="bill_{bill.bill_id}.pdf"'
    return response
