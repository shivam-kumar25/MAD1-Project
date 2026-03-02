from . import db
from datetime import datetime





class Appointment(db.Model):
    """Stores appointment details between a patient and doctor."""
    __tablename__ = "appointments"

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    patient_username = db.Column(db.String(20), db.ForeignKey("patients.username"))
    doctor_username = db.Column(db.String(20), db.ForeignKey("doctors.username"))
    appointment_timeslot = db.Column(db.String(50))  # "mon_9_10"
    reason_for_visit = db.Column(db.String(200), nullable=False)
    

    status = db.Column(db.String(20), default="Upcoming")  # Upcoming, Completed, Cancelled
    booking_time = db.Column(db.DateTime, default=datetime.utcnow)




