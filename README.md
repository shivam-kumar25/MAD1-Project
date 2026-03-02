# Hospital Management System

A web-based hospital management system built with Flask and Python for managing patients, doctors, appointments, and medical records.



## Features

### Patient Features
- User registration and login
- View available departments
- View doctor profiles and availability
- Book appointments with doctors
- View appointment history
- Update personal profile
- View medical records and history

### Doctor Features
- User login
- View patient information
- Update availability (by time slots)
- Update patient medical history
- View booked appointments
- View patient records

### Admin Features
- Dashboard to manage system
- Add new doctors
- Edit doctor information
- Edit patient information
- View all appointments

## Tech Stack

- **Backend:** Flask (Python)
- **Database:** SQLite / SQLAlchemy ORM
- **Frontend:** HTML5
- **Authentication:** Session-based authentication

## Project Structure

```
hospital-management-system/
├── app.py                 # Main application entry point
├── config.py              # Configuration settings
├── requirements.txt       # Python dependencies
├── models/                # Database models
│   ├── users.py          # User model (Patient, Doctor, Admin)
│   ├── appointments.py    # Appointment model
│   ├── departments.py     # Department model
│   └── medical_records.py # Medical records model
├── routes/                # Application routes
│   ├── auth.py           # Authentication routes
│   ├── patients.py       # Patient routes
│   ├── doctors.py        # Doctor routes
│   ├── admin.py          # Admin routes
│   └── general.py        # General routes
├── static/                # Static files
│   └── global.css        # Global CSS styling
└── templates/             # HTML templates
    ├── base.html
    ├── landing_page.html
    ├── authentication/    # Login & Register pages
    ├── patient/           # Patient pages
    ├── doctor/            # Doctor pages
    └── admin/             # Admin pages
```

## Installation

### Prerequisites
- Python 3.7+
- pip (Python package manager)

### Steps

1. **Clone or download the project**
   ```bash
   cd hospital-management-system
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   python app.py
   ```

4. **Access the application**
   Open your browser and go to `http://localhost:5000`

## Usage

### For Patients
1. Register a new account
2. Login with your credentials
3. Explore departments and view available doctors
4. Book appointments based on doctor availability
5. View your medical history and records

### For Doctors
1. Login with your credentials
2. View your dashboard
3. Update your availability for different time slots
4. View patient information
5. Update patient medical history after consultations

### For Admins
1. Login with admin credentials
2. Access admin dashboard
3. Add/edit doctors and patients
4. Manage system data






