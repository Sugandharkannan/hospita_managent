from django import forms
from django.contrib.auth import get_user_model
from .models import Doctor

User = get_user_model()


class DoctorForm(forms.ModelForm):
    """Doctor form"""
    
    # Add fields for doctor name and ID
    doctor_id = forms.CharField(max_length=20, required=True, label="Doctor ID")
    first_name = forms.CharField(max_length=30, required=True, label="First Name")
    last_name = forms.CharField(max_length=30, required=True, label="Last Name")
    
    class Meta:
        model = Doctor
        fields = [
            "doctor_id", "first_name", "last_name", "specialization", "license_number", 
            "experience_years", "consultation_fee", "is_available", "bio"
        ]
        widgets = {
            "bio": forms.Textarea(attrs={"rows": 3}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # Populate name fields if editing existing doctor
        if self.instance and self.instance.pk:
            self.fields['doctor_id'].initial = getattr(self.instance, 'doctor_id', '')
            self.fields['first_name'].initial = self.instance.user.first_name
            self.fields['last_name'].initial = self.instance.user.last_name

        # Add Bootstrap classes to form fields
        for field_name, field in self.fields.items():
            if isinstance(field.widget, forms.TextInput) or isinstance(field.widget, forms.NumberInput):
                field.widget.attrs.update({"class": "form-control"})
            elif isinstance(field.widget, forms.Textarea):
                field.widget.attrs.update({"class": "form-control"})
            elif isinstance(field.widget, forms.Select):
                field.widget.attrs.update({"class": "form-select"})
            elif isinstance(field.widget, forms.CheckboxInput):
                field.widget.attrs.update({"class": "form-check-input"})
    
    def save(self, commit=True):
        doctor = super().save(commit=False)
        
        # Get form data
        doctor_id = self.cleaned_data.get('doctor_id')
        first_name = self.cleaned_data.get('first_name')
        last_name = self.cleaned_data.get('last_name')
        
        if not doctor.pk:  # Creating new doctor
            # Create linked user account with unique username
            import uuid
            base_username = f"dr_{doctor_id.lower()}"
            username = base_username
            counter = 1
            
            # Ensure username is unique
            while User.objects.filter(username=username).exists():
                username = f"{base_username}_{counter}"
                counter += 1
            
            email = f"dr.{doctor_id.lower()}@hospital.com"
            
            user = User.objects.create_user(
                username=username,
                email=email,
                password="password123",  # default password
                first_name=first_name,
                last_name=last_name,
            )
            doctor.user = user
            doctor.doctor_id = doctor_id
        else:  # Updating existing doctor
            # Update user information
            doctor.user.first_name = first_name
            doctor.user.last_name = last_name
            doctor.user.save()
            doctor.doctor_id = doctor_id
        
        if commit:
            doctor.save()
        return doctor
