from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy, reverse
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.db.models import Q

from .models import Appointment
from .forms import AppointmentForm


class AppointmentListView(LoginRequiredMixin, ListView):
    model = Appointment
    template_name = "appointments/appointment_list.html"
    context_object_name = "appointments"
    paginate_by = 20

    def get_queryset(self):
        queryset = Appointment.objects.select_related("patient", "doctor__user").all()
        search_query = self.request.GET.get("search", "")
        status_filter = self.request.GET.get("status", "")
        date_filter = self.request.GET.get("date", "")

        if search_query:
            queryset = queryset.filter(
                Q(patient__first_name__icontains=search_query)
                | Q(patient__last_name__icontains=search_query)
                | Q(doctor__user__first_name__icontains=search_query)
                | Q(doctor__user__last_name__icontains=search_query)
                | Q(appointment_id__icontains=search_query)
            )

        if status_filter:
            queryset = queryset.filter(status=status_filter)

        if date_filter:
            queryset = queryset.filter(appointment_date=date_filter)

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["search_query"] = self.request.GET.get("search", "")
        context["status_filter"] = self.request.GET.get("status", "")
        context["date_filter"] = self.request.GET.get("date", "")
        context["status_choices"] = Appointment.STATUS_CHOICES
        return context


class AppointmentDetailView(LoginRequiredMixin, DetailView):
    model = Appointment
    template_name = "appointments/appointment_detail.html"
    context_object_name = "appointment"


class AppointmentCreateView(LoginRequiredMixin, CreateView):
    model = Appointment
    form_class = AppointmentForm
    template_name = "appointments/appointment_form.html"

    def form_valid(self, form):
        appointment = form.save(commit=False)
        appointment.created_by = self.request.user
        appointment.save()
        messages.success(self.request, f"Appointment {appointment.appointment_id} created successfully!")
        return super().form_valid(form)

    def get_success_url(self):
        return reverse("appointments:appointment_detail", kwargs={"pk": self.object.pk})


class AppointmentUpdateView(LoginRequiredMixin, UpdateView):
    model = Appointment
    form_class = AppointmentForm
    template_name = "appointments/appointment_form.html"

    def form_valid(self, form):
        messages.success(self.request, f"Appointment {self.object.appointment_id} updated successfully!")
        return super().form_valid(form)

    def get_success_url(self):
        return reverse("appointments:appointment_detail", kwargs={"pk": self.object.pk})


class AppointmentDeleteView(LoginRequiredMixin, DeleteView):
    model = Appointment
    template_name = "appointments/appointment_confirm_delete.html"

    def delete(self, request, *args, **kwargs):
        self.object = self.get_object()
        appointment_id = self.object.appointment_id
        messages.success(request, f"Appointment {appointment_id} deleted successfully!")
        return super().delete(request, *args, **kwargs)

    def get_success_url(self):
        return reverse_lazy("appointments:appointment_list")
