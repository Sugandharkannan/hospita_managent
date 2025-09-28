from django.urls import path, include
from rest_framework.routers import DefaultRouter
from accounts.viewsets import UserViewSet
from patients.viewsets import PatientViewSet
from doctors.viewsets import DoctorViewSet
from appointments.viewsets import AppointmentViewSet
from billing.viewsets import BillViewSet, PaymentViewSet
from wards.viewsets import WardViewSet, BedViewSet

# Create router and register viewsets
router = DefaultRouter()
router.register(r'users', UserViewSet)
router.register(r'patients', PatientViewSet)
router.register(r'doctors', DoctorViewSet)
router.register(r'appointments', AppointmentViewSet)
router.register(r'bills', BillViewSet)
router.register(r'payments', PaymentViewSet)
router.register(r'wards', WardViewSet)
router.register(r'beds', BedViewSet)

urlpatterns = [
    path('api/', include(router.urls)),
]
