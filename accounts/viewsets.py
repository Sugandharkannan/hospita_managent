from rest_framework import viewsets, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from django.contrib.auth import get_user_model

from .serializers import UserSerializer


User = get_user_model()


class UserViewSet(viewsets.ModelViewSet):
    """ViewSet for managing users with role filtering helpers."""

    queryset = User.objects.all().order_by("-date_joined")
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        queryset = super().get_queryset()
        role = self.request.query_params.get("role")
        if role:
            queryset = queryset.filter(role=role)
        return queryset

    @action(detail=False, methods=["get"])
    def doctors(self, request):
        doctors = self.get_queryset().filter(role="doctor")
        serializer = self.get_serializer(doctors, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=["get"])
    def patients(self, request):
        patients = self.get_queryset().filter(role="patient")
        serializer = self.get_serializer(patients, many=True)
        return Response(serializer.data)




