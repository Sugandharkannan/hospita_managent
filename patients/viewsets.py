from rest_framework import viewsets, permissions, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from .models import Patient
from .serializers import PatientSerializer


class PatientViewSet(viewsets.ModelViewSet):
    """ViewSet for Patient model"""
    queryset = Patient.objects.all()
    serializer_class = PatientSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['first_name', 'last_name', 'patient_id', 'phone', 'email']
    filterset_fields = ['gender', 'blood_group', 'is_admitted', 'assigned_doctor', 'ward']
    ordering_fields = ['created_at', 'first_name', 'last_name']
    ordering = ['-created_at']
    
    @action(detail=False, methods=['get'])
    def admitted(self, request):
        """Get all admitted patients"""
        admitted_patients = self.get_queryset().filter(is_admitted=True)
        serializer = self.get_serializer(admitted_patients, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def outpatient(self, request):
        """Get all outpatient patients"""
        outpatient_patients = self.get_queryset().filter(is_admitted=False)
        serializer = self.get_serializer(outpatient_patients, many=True)
        return Response(serializer.data)
