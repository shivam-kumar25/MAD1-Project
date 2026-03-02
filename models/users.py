from . import db
from datetime import datetime




#############################
#############################
#############################
#############################
class Admin(db.Model):
    """Admin model - hospital staff with full access."""
    __tablename__ = "admins"
    
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False)
    role = db.Column(db.String(50), default="admin")  # "admin" , "patient", "doctor"
    username = db.Column(db.String(20))
    password = db.Column(db.String(200), nullable=False)




#############################
#############################
#############################
#############################
class Patient(db.Model):
    """Patient model with profile details."""
    __tablename__ = "patients"

    username = db.Column(db.String(20), primary_key=True)    # will be unique
    password = db.Column(db.String(200), nullable=False)
    role = db.Column(db.String(50), default="patient")  # "admin" , "patient", "doctor"
    full_name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    age = db.Column(db.Integer)
    gender = db.Column(db.String(10))
    contact = db.Column(db.String(20))
    address = db.Column(db.String(255))
    description = db.Column(db.String(255))
    is_blacklisted = db.Column(db.Boolean, default=False)
    
    
    





#############################
#############################
#############################
#############################
class Doctor(db.Model):
    """Doctor model with specialization and availability."""
    __tablename__ = "doctors"
    
    
    username = db.Column(db.String(20), primary_key=True)    # will be unique
    password = db.Column(db.String(200), nullable=False)
    role = db.Column(db.String(50), default="doctor")  # "admin" , "patient", "doctor"
    full_name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    specialization = db.Column(db.String(100), nullable=False)
    department_name = db.Column(db.String(100), db.ForeignKey("departments.name"), nullable=False)
    experience = db.Column(db.String(50))  
    description = db.Column(db.String(255)) 
    contact = db.Column(db.String(20))
    availabilities_slots = db.Column(db.String(255))  # e.g., ["sun_9_10", "sat_10_11", "thu_2_3", ...]
    booked_slots = db.Column(db.String(255))  # e.g., ["sun_9_10", "sat_10_11", "thu_1_2", ...]
    is_blacklisted = db.Column(db.Boolean, default=False)
    
    

    
    