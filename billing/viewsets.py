from rest_framework import viewsets, permissions, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Sum
from .models import Bill, Payment
from .serializers import BillSerializer, PaymentSerializer


class BillViewSet(viewsets.ModelViewSet):
    """ViewSet for Bill model"""
    queryset = Bill.objects.select_related('patient', 'appointment').all()
    serializer_class = BillSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['patient__first_name', 'patient__last_name', 'bill_id', 'description']
    filterset_fields = ['status', 'bill_type', 'patient']
    ordering_fields = ['created_at', 'amount']
    ordering = ['-created_at']
    
    @action(detail=True, methods=['post'])
    def add_payment(self, request, pk=None):
        """Add a payment to a bill"""
        bill = self.get_object()
        serializer = PaymentSerializer(data=request.data)
        if serializer.is_valid():
            payment = serializer.save(bill=bill, created_by=request.user)
            
            # Update bill status based on payment
            total_paid = bill.payments.aggregate(total=Sum('amount'))['total'] or 0
            if total_paid >= bill.amount:
                bill.status = 'paid'
            elif total_paid > 0:
                bill.status = 'partial'
            bill.save()
            
            return Response(PaymentSerializer(payment).data, status=201)
        return Response(serializer.errors, status=400)
    
    @action(detail=False, methods=['get'])
    def pending(self, request):
        """Get all pending bills"""
        pending_bills = self.get_queryset().filter(status='pending')
        serializer = self.get_serializer(pending_bills, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def paid(self, request):
        """Get all paid bills"""
        paid_bills = self.get_queryset().filter(status='paid')
        serializer = self.get_serializer(paid_bills, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def revenue_summary(self, request):
        """Get revenue summary"""
        total_revenue = self.get_queryset().filter(status='paid').aggregate(
            total=Sum('amount')
        )['total'] or 0
        
        pending_amount = self.get_queryset().filter(status='pending').aggregate(
            total=Sum('amount')
        )['total'] or 0
        
        return Response({
            'total_revenue': total_revenue,
            'pending_amount': pending_amount,
            'total_bills': self.get_queryset().count(),
            'paid_bills': self.get_queryset().filter(status='paid').count(),
            'pending_bills': self.get_queryset().filter(status='pending').count(),
        })


class PaymentViewSet(viewsets.ModelViewSet):
    """ViewSet for Payment model"""
    queryset = Payment.objects.select_related('bill__patient', 'created_by').all()
    serializer_class = PaymentSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['bill__patient__first_name', 'bill__patient__last_name', 'bill__bill_id']
    filterset_fields = ['payment_method', 'bill']
    ordering_fields = ['payment_date', 'amount']
    ordering = ['-payment_date']
