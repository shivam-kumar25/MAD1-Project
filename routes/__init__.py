
# /routes/__init__.py
from flask import Blueprint



# Import Blueprints
from .general import general_bp
from .auth import auth_bp
from .admin import admin_bp
from .doctors import doctor_bp
from .patients import patient_bp






