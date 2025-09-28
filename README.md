# Hospital Management System

A comprehensive Django-based Hospital Management System with role-based access control, REST API, and modern responsive UI.

## Features

### 🏥 Core Modules
- **Dashboard**: Real-time statistics and recent activities
- **Patient Management**: Complete CRUD operations for patient records
- **Doctor Management**: Doctor profiles with specializations and availability
- **Appointment Scheduling**: Book, manage, and track appointments
- **Billing System**: Generate bills, track payments, and download invoices
- **Ward & Bed Management**: Manage hospital wards and bed occupancy
- **User Management**: Role-based access control (Admin, Doctor, patient)

### 🔐 Authentication & Authorization
- Custom User model with role-based permissions
- Secure login/logout functionality
- Role-based dashboard access
- Admin, Doctor, and patient user types

### 📊 Dashboard Features
- Key statistics (patients, doctors, appointments, beds)
- Recent activities and upcoming appointments
- Billing summary with revenue tracking
- Ward occupancy status
- Real-time data visualization

### 🛠️ Technical Features
- **Backend**: Django 4.2 with Python 3
- **Database**: SQLite (easily configurable for PostgreSQL)
- **Frontend**: Bootstrap 5 with responsive design
- **API**: Django REST Framework with comprehensive endpoints
- **Reporting**: PDF invoice generation
- **Admin Panel**: Customized Django admin interface

## Installation & Setup

### Prerequisites
- Python 3.8+
- pip (Python package installer)

### Installation Steps

1. **Clone or navigate to the project directory**
   ```bash
   cd C:\Users\ACER\Desktop\djangoo
   ```

2. **Create virtual environment (optional but recommended)**
   ```bash
   python -m venv venv
   venv\Scripts\activate  # On Windows
   ```

3. **Install dependencies**
   ```bash
   pip install django djangorestframework pillow reportlab openpyxl django-filter
   ```

4. **Run migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Create superuser**
   ```bash
   python manage.py createsuperuser
   ```

6. **Populate sample data (optional)**
   ```bash
   python manage.py populate_data
   ```

7. **Run development server**
   ```bash
   python manage.py runserver
   ```

8. **Access the application**
   - Web Interface: http://127.0.0.1:8000/
   - Admin Panel: http://127.0.0.1:8000/admin/
   - API Documentation: http://127.0.0.1:8000/api/

## Default Login Credentials

After running `populate_data` command, you can use these credentials:

- **Admin**: username: `admin`, password: `password123`
- **patient**: username: `patient1`, password: `password123`
- **Doctor**: username: `dr_smith`, password: `password123`

## Project Structure

```
hospital_management/
├── accounts/                 # User management and authentication
├── patients/                # Patient management
├── doctors/                 # Doctor management
├── appointments/            # Appointment scheduling
├── billing/                 # Billing and payment system
├── wards/                   # Ward and bed management
├── dashboard/               # Dashboard and statistics
├── hospital_management/     # Main project settings
├── templates/               # HTML templates
├── static/                  # Static files (CSS, JS, images)
├── media/                   # User uploaded files
└── manage.py               # Django management script
```

## API Endpoints

The system provides comprehensive REST API endpoints:

### Authentication
- `POST /api/users/` - Create user
- `GET /api/users/` - List users
- `GET /api/users/doctors/` - List doctors
- `GET /api/users/patients/` - List patients

### Patients
- `GET /api/patients/` - List all patients
- `POST /api/patients/` - Create patient
- `GET /api/patients/{id}/` - Get patient details
- `PUT /api/patients/{id}/` - Update patient
- `DELETE /api/patients/{id}/` - Delete patient
- `GET /api/patients/admitted/` - Get admitted patients
- `GET /api/patients/outpatient/` - Get outpatient patients

### Doctors
- `GET /api/doctors/` - List all doctors
- `POST /api/doctors/` - Create doctor
- `GET /api/doctors/{id}/` - Get doctor details
- `GET /api/doctors/available/` - Get available doctors
- `GET /api/doctors/by_specialization/` - Get doctors by specialization

### Appointments
- `GET /api/appointments/` - List all appointments
- `POST /api/appointments/` - Create appointment
- `GET /api/appointments/today/` - Get today's appointments
- `GET /api/appointments/upcoming/` - Get upcoming appointments
- `GET /api/appointments/completed/` - Get completed appointments

### Billing
- `GET /api/bills/` - List all bills
- `POST /api/bills/` - Create bill
- `POST /api/bills/{id}/add_payment/` - Add payment to bill
- `GET /api/bills/pending/` - Get pending bills
- `GET /api/bills/revenue_summary/` - Get revenue summary

### Wards & Beds
- `GET /api/wards/` - List all wards
- `GET /api/wards/{id}/beds/` - Get beds in ward
- `GET /api/beds/available/` - Get available beds
- `GET /api/beds/occupied/` - Get occupied beds

## User Roles & Permissions

### Administrator
- Full system access
- User management
- System configuration
- All CRUD operations

### Doctor
- View assigned patients
- Manage appointments
- Update patient records
- View billing information

### patient
- Patient registration
- Appointment scheduling
- Billing management
- Ward assignment

## Key Features

### Patient Management
- Complete patient profiles with medical history
- Emergency contact information
- Blood group and allergy tracking
- Ward and bed assignment
- Admission/discharge tracking

### Doctor Management
- Specialization-based doctor profiles
- License number tracking
- Consultation fee management
- Availability status
- Experience tracking

### Appointment System
- Flexible scheduling
- Multiple appointment types
- Status tracking (scheduled, completed, cancelled)
- Doctor-patient assignment
- Notes and diagnosis tracking

### Billing System
- Multiple bill types (consultation, ward charges, medicines, lab tests)
- Payment tracking
- PDF invoice generation
- Revenue reporting
- Payment method tracking

### Ward Management
- Multiple ward types (General, ICU, Private, Emergency, Maternity, Pediatric)
- Bed occupancy tracking
- Capacity management
- Real-time availability

## Database Models

### Core Models
- **User**: Extended Django user with roles
- **Patient**: Complete patient information
- **Doctor**: Doctor profiles and specializations
- **Appointment**: Appointment scheduling and tracking
- **Bill**: Billing and invoice management
- **Payment**: Payment tracking
- **Ward**: Hospital ward management
- **Bed**: Individual bed management

## Customization

### Adding New Features
1. Create new Django app: `python manage.py startapp new_feature`
2. Add to `INSTALLED_APPS` in settings.py
3. Create models, views, forms, and templates
4. Add URL patterns
5. Create API serializers and viewsets

### Database Configuration
To use PostgreSQL instead of SQLite:

1. Install PostgreSQL adapter: `pip install psycopg2-binary`
2. Update `DATABASES` in settings.py:
   ```python
   DATABASES = {
       'default': {
           'ENGINE': 'django.db.backends.postgresql',
           'NAME': 'hospital_db',
           'USER': 'your_username',
           'PASSWORD': 'your_password',
           'HOST': 'localhost',
           'PORT': '5432',
       }
   }
   ```

## Deployment

### Production Settings
1. Set `DEBUG = False`
2. Configure `ALLOWED_HOSTS`
3. Set up static file serving
4. Configure database for production
5. Set up email backend
6. Configure logging

### Environment Variables
Create a `.env` file for sensitive settings:
```
SECRET_KEY=your-secret-key
DEBUG=False
DATABASE_URL=postgresql://user:password@localhost/hospital_db
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## License

This project is licensed under the MIT License.

## Support

For support and questions:
- Create an issue in the repository
- Contact the development team
- Check the documentation

## Future Enhancements

- [ ] Email notifications
- [ ] SMS integration
- [ ] Advanced reporting
- [ ] Mobile app
- [ ] Integration with medical devices
- [ ] Advanced analytics
- [ ] Multi-language support
- [ ] Cloud deployment options

---

**Hospital Management System** - Streamlining healthcare operations with modern technology.
