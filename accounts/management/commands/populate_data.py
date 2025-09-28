from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from doctors.models import Doctor
from wards.models import Ward, Bed
from patients.models import Patient
from appointments.models import Appointment
from billing.models import Bill
from datetime import date, datetime, timedelta
import random

User = get_user_model()


class Command(BaseCommand):
    help = 'Populate the database with sample data'

    def handle(self, *args, **options):
        self.stdout.write('Creating sample data...')
        
        # Create users
        self.create_users()
        
        # Create wards and beds
        self.create_wards_and_beds()
        
        # Create doctors
        self.create_doctors()
        
        # Create patients
        self.create_patients()
        
        # Create appointments
        self.create_appointments()
        
        # Create bills
        self.create_bills()
        
        self.stdout.write(
            self.style.SUCCESS('Successfully created sample data!')
        )

    def create_users(self):
        """Create sample users"""
        users_data = [
            {
                'username': 'admin',
                'email': 'admin@hospital.com',
                'first_name': 'Admin',
                'last_name': 'User',
                'role': 'admin',
                'phone': '+1234567890',
                'address': '123 Admin Street, City',
            },
            {
                'username': 'patient1',
                'email': 'reception@hospital.com',
                'first_name': 'Jane',
                'last_name': 'Smith',
                'role': 'patient',
                'phone': '+1234567891',
                'address': '456 Reception Ave, City',
            },
        ]
        
        for user_data in users_data:
            user, created = User.objects.get_or_create(
                username=user_data['username'],
                defaults=user_data
            )
            if created:
                user.set_password('password123')
                user.save()
                self.stdout.write(f'Created user: {user.username}')

    def create_wards_and_beds(self):
        """Create sample wards and beds"""
        wards_data = [
            {'name': 'General Ward A', 'ward_type': 'general', 'capacity': 20},
            {'name': 'General Ward B', 'ward_type': 'general', 'capacity': 15},
            {'name': 'ICU Unit', 'ward_type': 'icu', 'capacity': 8},
            {'name': 'Private Rooms', 'ward_type': 'private', 'capacity': 10},
            {'name': 'Emergency Ward', 'ward_type': 'emergency', 'capacity': 12},
        ]
        
        for ward_data in wards_data:
            ward, created = Ward.objects.get_or_create(
                name=ward_data['name'],
                defaults=ward_data
            )
            if created:
                self.stdout.write(f'Created ward: {ward.name}')
                
                # Create beds for this ward
                for i in range(1, ward.capacity + 1):
                    bed, bed_created = Bed.objects.get_or_create(
                        ward=ward,
                        bed_number=f'{ward.name[:3].upper()}-{i:02d}',
                        defaults={'is_occupied': random.choice([True, False])}
                    )
                    if bed_created:
                        self.stdout.write(f'Created bed: {bed.bed_number}')

    def create_doctors(self):
        """Create sample doctors"""
        doctors_data = [
            {
                'username': 'dr_smith',
                'email': 'dr.smith@hospital.com',
                'first_name': 'John',
                'last_name': 'Smith',
                'role': 'doctor',
                'phone': '+1234567892',
                'address': '789 Doctor Lane, City',
                'specialization': 'cardiology',
                'license_number': 'DOC001',
                'experience_years': 10,
                'consultation_fee': 500.00,
            },
            {
                'username': 'dr_johnson',
                'email': 'dr.johnson@hospital.com',
                'first_name': 'Sarah',
                'last_name': 'Johnson',
                'role': 'doctor',
                'phone': '+1234567893',
                'address': '321 Medical Ave, City',
                'specialization': 'neurology',
                'license_number': 'DOC002',
                'experience_years': 8,
                'consultation_fee': 600.00,
            },
            {
                'username': 'dr_williams',
                'email': 'dr.williams@hospital.com',
                'first_name': 'Michael',
                'last_name': 'Williams',
                'role': 'doctor',
                'phone': '+1234567894',
                'address': '654 Health St, City',
                'specialization': 'orthopedics',
                'license_number': 'DOC003',
                'experience_years': 12,
                'consultation_fee': 550.00,
            },
        ]
        
        for doctor_data in doctors_data:
            user, created = User.objects.get_or_create(
                username=doctor_data['username'],
                defaults={k: v for k, v in doctor_data.items() if k not in ['specialization', 'license_number', 'experience_years', 'consultation_fee']}
            )
            if created:
                user.set_password('password123')
                user.save()
                
                doctor, doctor_created = Doctor.objects.get_or_create(
                    user=user,
                    defaults={
                        'specialization': doctor_data['specialization'],
                        'license_number': doctor_data['license_number'],
                        'experience_years': doctor_data['experience_years'],
                        'consultation_fee': doctor_data['consultation_fee'],
                    }
                )
                if doctor_created:
                    self.stdout.write(f'Created doctor: Dr. {doctor.full_name}')

    def create_patients(self):
        """Create sample patients"""
        patients_data = [
            {
                'first_name': 'Alice',
                'last_name': 'Brown',
                'date_of_birth': date(1985, 5, 15),
                'gender': 'female',
                'blood_group': 'A+',
                'phone': '+1234567895',
                'email': 'alice.brown@email.com',
                'address': '123 Patient St, City',
                'emergency_contact_name': 'Bob Brown',
                'emergency_contact_phone': '+1234567896',
                'medical_history': 'Hypertension, Diabetes',
                'allergies': 'Penicillin',
            },
            {
                'first_name': 'Charlie',
                'last_name': 'Davis',
                'date_of_birth': date(1978, 8, 22),
                'gender': 'male',
                'blood_group': 'O+',
                'phone': '+1234567897',
                'email': 'charlie.davis@email.com',
                'address': '456 Health Ave, City',
                'emergency_contact_name': 'Diana Davis',
                'emergency_contact_phone': '+1234567898',
                'medical_history': 'Asthma',
                'allergies': 'None',
            },
            {
                'first_name': 'Eva',
                'last_name': 'Wilson',
                'date_of_birth': date(1992, 3, 10),
                'gender': 'female',
                'blood_group': 'B+',
                'phone': '+1234567899',
                'email': 'eva.wilson@email.com',
                'address': '789 Care Blvd, City',
                'emergency_contact_name': 'Frank Wilson',
                'emergency_contact_phone': '+1234567900',
                'medical_history': 'None',
                'allergies': 'Shellfish',
            },
        ]
        
        doctors = list(Doctor.objects.all())
        wards = list(Ward.objects.all())
        
        for patient_data in patients_data:
            patient, created = Patient.objects.get_or_create(
                first_name=patient_data['first_name'],
                last_name=patient_data['last_name'],
                defaults={
                    **patient_data,
                    'assigned_doctor': random.choice(doctors) if doctors else None,
                    'ward': random.choice(wards) if wards else None,
                    'is_admitted': random.choice([True, False]),
                    'created_by': User.objects.filter(role='patient').first(),
                }
            )
            if created:
                self.stdout.write(f'Created patient: {patient.full_name}')

    def create_appointments(self):
        """Create sample appointments"""
        patients = list(Patient.objects.all())
        doctors = list(Doctor.objects.all())
        
        if not patients or not doctors:
            return
            
        for i in range(10):
            appointment_date = date.today() + timedelta(days=random.randint(-5, 15))
            appointment_time = datetime.strptime(f"{random.randint(9, 17):02d}:00", "%H:%M").time()
            
            appointment, created = Appointment.objects.get_or_create(
                patient=random.choice(patients),
                doctor=random.choice(doctors),
                appointment_date=appointment_date,
                appointment_time=appointment_time,
                defaults={
                    'appointment_type': random.choice(['consultation', 'follow_up', 'routine_checkup']),
                    'status': random.choice(['scheduled', 'completed', 'cancelled']),
                    'notes': f'Sample appointment notes {i+1}',
                    'created_by': User.objects.filter(role='patient').first(),
                }
            )
            if created:
                self.stdout.write(f'Created appointment: {appointment}')

    def create_bills(self):
        """Create sample bills"""
        patients = list(Patient.objects.all())
        appointments = list(Appointment.objects.all())
        
        if not patients:
            return
            
        bill_types = ['consultation', 'ward_charges', 'medicines', 'lab_tests']
        
        for i in range(15):
            bill, created = Bill.objects.get_or_create(
                patient=random.choice(patients),
                bill_type=random.choice(bill_types),
                description=f'Sample {random.choice(bill_types)} bill {i+1}',
                defaults={
                    'amount': random.uniform(100, 2000),
                    'status': random.choice(['pending', 'paid', 'partial']),
                    'appointment': random.choice(appointments) if appointments else None,
                    'created_by': User.objects.filter(role='patient').first(),
                }
            )
            if created:
                self.stdout.write(f'Created bill: {bill}')
