from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views
from .viewsets import DoctorViewSet

app_name = "doctors"

# DRF router for API endpoints
router = DefaultRouter()
router.register(r"doctors", DoctorViewSet, basename="doctor")

urlpatterns = [
    # Django template-based views
    path("", views.doctor_list, name="doctor_list"),
    path("create/", views.doctor_create, name="doctor_create"),
    path("<int:pk>/", views.doctor_detail, name="doctor_detail"),
    path("<int:pk>/edit/", views.doctor_edit, name="doctor_edit"),
    path("<int:pk>/delete/", views.doctor_delete, name="doctor_delete"),

    # API routes
    path("api/", include(router.urls)),
]
