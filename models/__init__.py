from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

# Import all models so they are registered with SQLAlchemy
from .users import Admin , Doctor , Patient
from .appointments import Appointment
from .departments import Department
from .medical_records import MedicalRecord

