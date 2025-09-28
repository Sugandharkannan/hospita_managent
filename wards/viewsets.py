from rest_framework import viewsets, permissions, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from .models import Ward, Bed
from .serializers import WardSerializer, BedSerializer


class WardViewSet(viewsets.ModelViewSet):
    """ViewSet for Ward model"""
    queryset = Ward.objects.all()
    serializer_class = WardSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'description']
    filterset_fields = ['ward_type']
    ordering_fields = ['name', 'capacity']
    ordering = ['name']
    
    @action(detail=True, methods=['get'])
    def beds(self, request, pk=None):
        """Get all beds in a ward"""
        ward = self.get_object()
        beds = ward.beds.all()
        serializer = BedSerializer(beds, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['get'])
    def available_beds(self, request, pk=None):
        """Get available beds in a ward"""
        ward = self.get_object()
        available_beds = ward.beds.filter(is_occupied=False)
        serializer = BedSerializer(available_beds, many=True)
        return Response(serializer.data)


class BedViewSet(viewsets.ModelViewSet):
    """ViewSet for Bed model"""
    queryset = Bed.objects.select_related('ward').all()
    serializer_class = BedSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['bed_number', 'ward__name']
    filterset_fields = ['ward', 'is_occupied']
    ordering_fields = ['bed_number', 'ward__name']
    ordering = ['ward__name', 'bed_number']
    
    @action(detail=False, methods=['get'])
    def available(self, request):
        """Get all available beds"""
        available_beds = self.get_queryset().filter(is_occupied=False)
        serializer = self.get_serializer(available_beds, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def occupied(self, request):
        """Get all occupied beds"""
        occupied_beds = self.get_queryset().filter(is_occupied=True)
        serializer = self.get_serializer(occupied_beds, many=True)
        return Response(serializer.data)
