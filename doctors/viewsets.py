from rest_framework import viewsets, permissions, filters, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from .models import Doctor
from .serializers import DoctorSerializer


class DoctorViewSet(viewsets.ModelViewSet):
    """ViewSet for Doctor model"""

    queryset = Doctor.objects.select_related("user").all()
    serializer_class = DoctorSerializer
    permission_classes = [permissions.IsAuthenticated]

    # Filters, search, ordering
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    search_fields = [
        "user__first_name",
        "user__last_name",
        "license_number",
        "user__phone",
    ]
    filterset_fields = ["specialization", "is_available"]
    ordering_fields = ["created_at", "user__first_name", "user__last_name"]
    ordering = ["user__first_name", "user__last_name"]

    def perform_create(self, serializer):
        """Always link doctor to the logged-in user"""
        serializer.save(user=self.request.user)

    @action(detail=False, methods=["get"])
    def available(self, request):
        """List all available doctors"""
        available_doctors = self.get_queryset().filter(is_available=True)
        serializer = self.get_serializer(available_doctors, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    @action(detail=False, methods=["get"])
    def by_specialization(self, request):
        """List doctors by specialization"""
        specialization = request.query_params.get("specialization")
        if not specialization:
            return Response(
                {"error": "Specialization parameter is required"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        doctors = self.get_queryset().filter(specialization=specialization)
        serializer = self.get_serializer(doctors, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
