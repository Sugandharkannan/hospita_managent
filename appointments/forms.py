from django import forms
from datetime import date
from .models import Appointment
from patients.models import Patient
from doctors.models import Doctor


class AppointmentForm(forms.ModelForm):
    """Appointment form with Bootstrap styles and validation"""

    class Meta:
        model = Appointment
        fields = [
            'patient',
            'doctor',
            'appointment_type',
            'appointment_date',
            'appointment_time',
            'status',
            'notes',
            'diagnosis',
            'prescription',
        ]
        widgets = {
            'appointment_date': forms.DateInput(attrs={'type': 'date'}),
            'appointment_time': forms.TimeInput(attrs={'type': 'time'}),
            'notes': forms.Textarea(attrs={'rows': 3}),
            'diagnosis': forms.Textarea(attrs={'rows': 3}),
            'prescription': forms.Textarea(attrs={'rows': 3}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # Add Bootstrap classes to form fields
        for field_name, field in self.fields.items():
            if isinstance(field.widget, (forms.TextInput, forms.EmailInput, forms.DateInput, forms.TimeInput, forms.NumberInput)):
                field.widget.attrs.update({'class': 'form-control'})
            elif isinstance(field.widget, forms.Textarea):
                field.widget.attrs.update({'class': 'form-control'})
            elif isinstance(field.widget, forms.Select):
                field.widget.attrs.update({'class': 'form-select'})
            elif isinstance(field.widget, forms.CheckboxInput):
                field.widget.attrs.update({'class': 'form-check-input'})

        # Set minimum date to today (for browser date picker)
        self.fields['appointment_date'].widget.attrs['min'] = date.today().strftime("%Y-%m-%d")

    def clean_appointment_date(self):
        appointment_date = self.cleaned_data.get('appointment_date')
        if appointment_date and appointment_date < date.today():
            raise forms.ValidationError("Appointment date cannot be in the past.")
        return appointment_date
