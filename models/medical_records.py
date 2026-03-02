from . import db


class MedicalRecord(db.Model):
    """Stores medical record details for patients."""
    __tablename__ = "medical_records"

    id = db.Column(db.Integer, primary_key=True)
    patient_username = db.Column(db.String(20), db.ForeignKey("patients.username"))
    doctor_username = db.Column(db.String(20), db.ForeignKey("doctors.username"))
    tests_conducted = db.Column(db.String(255))
    notes = db.Column(db.String(500))
    treatment = db.Column(db.String(255))
    prescriptions = db.Column(db.String(255))
    record_date = db.Column(db.DateTime)
    

    # Relationships




