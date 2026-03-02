from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from config import Config
from models import db

from datetime import datetime






def create_app():
    
    app = Flask(__name__, template_folder='templates')

    app.config.from_object(Config)

    db.init_app(app)



    # Register blueprints (routes)
    from routes.__init__ import general_bp, auth_bp, admin_bp, doctor_bp, patient_bp
    app.register_blueprint(general_bp)
    app.register_blueprint(auth_bp  , url_prefix="/auth")
    app.register_blueprint(patient_bp, url_prefix="/patients")   
    app.register_blueprint(admin_bp , url_prefix="/admin")
    app.register_blueprint(doctor_bp, url_prefix="/doctor")    
    
    
    # Create database tables
    with app.app_context():
        db.create_all()
        
    # set the admin credentials
    with app.app_context():
        from models import Admin
        admins = Admin.query.all()
        
        
        if not admins: 
            admin_input = Admin(username="admin", password="admin123", email="admin@example.com")  
            db.session.add(admin_input)
            db.session.commit()
    
    
    
    # add departments  
    with app.app_context():
        from models import Department
        if not Department.query.first():
            departments = [
                Department(name="Cardiology", description="Heart-related treatments. Treatments include angioplasty, heart surgery, and management of heart diseases. Includes cardiac rehabilitation and preventive care. Work closely with other specialists for comprehensive care. Its a dynamic field with ongoing research and advancements."),
                Department(name="Neurology", description="Brain and nervous system treatments including stroke, epilepsy, and multiple sclerosis. Use advanced diagnostic tools like MRI and EEG. Treatments include medication, physical therapy, and sometimes surgery. Focus on both acute care and long-term management of chronic neurological conditions."),
                Department(name="Pediatrics", description="Child healthcare from infancy to adolescence. Provide preventive care, vaccinations, and treatment for common childhood illnesses. Monitor growth and development, and offer guidance on nutrition and safety. Work closely with parents to ensure the well-being of children."),
                Department(name="Orthopedics", description="Bone and muscle treatments including fractures, joint replacements, and sports injuries. Use both surgical and non-surgical methods to treat musculoskeletal issues. Focus on restoring mobility and function through physical therapy and rehabilitation."),
                Department(name="Dermatology", description="Skin-related treatments including acne, eczema, and skin cancer. Provide both medical and surgical interventions. Focus on improving skin health and appearance. Offer cosmetic procedures like laser therapy and chemical peels."),
            ]
            db.session.bulk_save_objects(departments)
            db.session.commit()
            
            
            
    # add some doctors
    with app.app_context():
        from models import Doctor
        if not Doctor.query.first():
            doctors = [
                Doctor(username="d", password="d", role="doctor", full_name="d", email ="d@d", specialization="Cardiologist", department_name="Cardiology", experience="10 years", description="Expert in heart diseases.", contact="123-456-7890", availabilities_slots  ='["mon_9_10","mon_10_11","mon_12_1",  "mon_1_2", "mon_2_3", "mon_3_4", "tue_9_10", "tue_11_12", "tue_12_1", "tue_1_2", "tue_3_4", "tue_4_5", "wed_9_10", "wed_10_11", "wed_11_12", "wed_12_1", "wed_1_2", "wed_2_3","thu_4_5", "fri_9_10", "fri_10_11", "fri_11_12", "fri_12_1", "fri_3_4", "sat_1_2", "sat_2_3", "sat_3_4", "sat_4_5", "sun_9_10", "sun_10_11", "sun_11_12", "sun_12_1", "sun_2_3", "sun_3_4", "sun_4_5"]', booked_slots='["mon_10_11" ,"sun_9_10", "sat_10_11"]'),
 
                Doctor(username="alice", password="al", role="doctor", full_name="Dr. Alice Smith", email ="alice.smith@example.com" , specialization="Cardiologist", department_name="Cardiology", experience="10 years", description="Expert in heart diseases." , contact="123-456-7890", availabilities_slots  ='["mon_9_10","mon_10_11", "mon_11_12", "mon_12_1", "mon_1_2", "mon_2_3", "mon_3_4", "mon_4_5", "tue_9_10", "tue_10_11", "tue_11_12", "tue_12_1", "tue_1_2", "tue_2_3", "tue_3_4", "tue_4_5", "wed_9_10", "wed_10_11", "wed_12_1", "wed_1_2", "wed_2_3", "wed_3_4", "wed_4_5", "thu_9_10", "thu_10_11", "thu_11_12", "thu_12_1", "thu_1_2", "thu_2_3", "thu_3_4", "thu_4_5", "fri_9_10", "fri_10_11", "fri_11_12", "fri_12_1", "fri_1_2", "fri_2_3", "fri_4_5", "sat_9_10", "sat_10_11", "sat_11_12", "sat_12_1", "sat_1_2", "sat_2_3", "sat_3_4", "sat_4_5", "sun_9_10", "sun_10_11", "sun_11_12", "sun_12_1", "sun_1_2", "sun_2_3", "sun_3_4", "sun_4_5"]', booked_slots='["sun_9_10", "sat_10_11"]'),

                Doctor(username="bob", password="bo", role="doctor", full_name="Dr. Bob Johnson", email ="bob.johnson@example.com" , specialization="Neurologist", department_name="Neurology", experience="8 years", description="Specialist in brain disorders." , contact="234-567-8901", availabilities_slots ='["mon_9_10","mon_10_11", "mon_11_12", "mon_12_1", "mon_1_2", "mon_2_3", "mon_3_4", "mon_4_5", "tue_9_10", "tue_10_11", "tue_11_12", "tue_12_1", "tue_1_2", "tue_2_3", "tue_3_4", "tue_4_5", "wed_9_10", "wed_10_11", "wed_11_12", "wed_12_1", "wed_1_2", "wed_2_3", "wed_3_4", "thu_9_10", "thu_10_11", "thu_11_12", "thu_12_1", "thu_1_2", "thu_2_3", "thu_3_4", "thu_4_5", "fri_9_10", "fri_10_11", "fri_11_12", "fri_12_1", "fri_1_2", "fri_2_3", "fri_3_4", "fri_4_5", "sat_9_10", "sat_10_11", "sat_11_12", "sat_12_1", "sat_1_2", "sat_2_3", "sat_3_4", "sat_4_5", "sun_9_10", "sun_10_11", "sun_11_12", "sun_12_1", "sun_1_2", "sun_2_3", "sun_3_4", "sun_4_5"]', booked_slots='["thu_10_11", "mon_1_2"]'),

                Doctor(username="carol", password="ca", role="doctor", full_name="Dr. Carol Williams", email ="carol.williams@example.com" , specialization="Pediatrician", department_name="Pediatrics", experience="5 years", description="Child healthcare specialist." , contact="345-678-9012", availabilities_slots ='["mon_9_10","mon_10_11", "mon_11_12", "mon_12_1", "mon_1_2", "mon_2_3", "mon_3_4", "mon_4_5", "tue_9_10", "tue_10_11", "tue_11_12", "tue_12_1", "tue_1_2", "tue_2_3", "tue_3_4", "tue_4_5", "wed_9_10", "wed_10_11", "wed_11_12", "wed_12_1", "wed_1_2", "wed_2_3", "wed_3_4", "wed_4_5", "thu_9_10", "thu_10_11", "thu_11_12", "thu_12_1", "thu_1_2", "thu_2_3", "thu_3_4", "thu_4_5", "fri_9_10", "fri_10_11", "fri_11_12", "fri_12_1", "fri_1_2", "fri_2_3", "fri_3_4", "fri_4_5", "sat_9_10", "sat_10_11", "sat_11_12", "sat_12_1", "sat_1_2", "sat_2_3", "sat_3_4", "sat_4_5", "sun_9_10", "sun_10_11", "sun_11_12", "sun_12_1", "sun_1_2", "sun_2_3", "sun_3_4", "sun_4_5"]', booked_slots='["wed_12_1", "fri_9_10"]'),

                Doctor(username="david", password="da", role="doctor", full_name="Dr. David Brown", email ="david.brown@example.com" , specialization="Orthopedic Surgeon", department_name="Orthopedics", experience="12 years", description="Bone and joint expert." , contact="456-789-0123", availabilities_slots ='["mon_9_10","mon_10_11", "mon_11_12", "mon_12_1", "mon_1_2", "mon_2_3", "mon_3_4", "mon_4_5", "tue_9_10", "tue_10_11", "tue_11_12", "tue_12_1", "tue_1_2", "tue_2_3", "tue_3_4", "tue_4_5", "wed_9_10", "wed_10_11", "wed_11_12", "wed_12_1", "wed_1_2", "wed_2_3", "wed_3_4", "wed_4_5", "thu_10_11", "thu_11_12", "thu_12_1", "thu_1_2", "thu_2_3", "thu_3_4", "thu_4_5", "fri_9_10", "fri_10_11", "fri_11_12", "fri_12_1", "fri_1_2", "fri_2_3", "fri_3_4", "fri_4_5", "sat_9_10", "sat_10_11", "sat_11_12", "sat_12_1", "sat_1_2", "sat_2_3", "sat_3_4", "sat_4_5", "sun_9_10", "sun_10_11", "sun_11_12", "sun_12_1", "sun_1_2", "sun_2_3", "sun_3_4", "sun_4_5"]', booked_slots='["tue_3_4", "fri_4_5"]'),

                Doctor(username="eva", password="ev", role="doctor", full_name="Dr. Eva Davis", email ="eva.davis@example.com" , specialization="Dermatologist", department_name="Dermatology", experience="7 years", description="Skin care and treatment specialist." , contact="567-890-1234", availabilities_slots ='["mon_9_10","mon_10_11", "mon_11_12", "mon_12_1", "mon_1_2", "mon_2_3", "mon_3_4", "mon_4_5", "tue_9_10", "tue_10_11", "tue_11_12", "tue_12_1", "tue_1_2", "tue_2_3", "tue_3_4", "tue_4_5", "wed_9_10", "wed_10_11", "wed_11_12", "wed_12_1", "wed_1_2", "wed_2_3", "wed_3_4", "wed_4_5", "thu_9_10", "thu_10_11", "thu_11_12", "thu_12_1", "thu_1_2", "thu_2_3", "thu_3_4", "thu_4_5", "fri_9_10", "fri_10_11", "fri_11_12", "fri_12_1", "fri_1_2", "fri_2_3", "fri_3_4", "fri_4_5", "sat_9_10", "sat_10_11", "sat_11_12", "sat_12_1", "sat_1_2", "sat_2_3", "sat_3_4", "sat_4_5", "sun_9_10", "sun_10_11", "sun_11_12", "sun_12_1", "sun_1_2", "sun_2_3", "sun_3_4", "sun_4_5"]', booked_slots='["sat_3_4", "wed_11_12"]'),

                # Doctor(username="Dr. Frank Miller", password="doctor123", role="doctor", full_name="Dr. Frank Miller", email ="frank.miller@example.com" , specialization="Cardiology", department_name="General Medicine", experience="15 years", description="Expert in general medicine." , contact="678-901-2345", availabilities_slots ='["mon_9_10","mon_10_11", "mon_11_12", "mon_12_1", "mon_1_2", "mon_2_3", "mon_3_4", "mon_4_5", "tue_9_10", "tue_10_11", "tue_11_12", "tue_12_1", "tue_1_2", "tue_2_3", "tue_3_4", "tue_4_5", "wed_9_10", "wed_10_11", "wed_11_12", "wed_12_1", "wed_1_2", "wed_2_3", "wed_3_4", "wed_4_5", "thu_9_10", "thu_10_11", "thu_11_12", "thu_12_1", "thu_1_2", "thu_2_3", "thu_3_4", "thu_4_5", "fri_9_10", "fri_10_11", "fri_11_12", "fri_12_1", "fri_1_2", "fri_2_3", "fri_3_4", "fri_4_5", "sat_9_10", "sat_10_11", "sat_11_12", "sat_12_1", "sat_1_2", "sat_2_3", "sat_3_4", "sat_4_5", "sun_9_10", "sun_10_11", "sun_11_12", "sun_12_1", "sun_1_2", "sun_2_3", "sun_3_4", "sun_4_5"]', booked_slots='["sun_11_12", "mon_10_11"]'),

                # Doctor(username="Dr. Grace Wilson", password="doctor123", role="doctor", full_name="Dr. Grace Wilson", email ="grace.wilson@example.com" , specialization="Cardiology", department_name="Pediatrics", experience="10 years", description="Child healthcare specialist." , contact="789-012-3456", availabilities_slots ='["mon_9_10","mon_10_11", "mon_11_12", "mon_12_1", "mon_1_2", "mon_2_3", "mon_3_4", "mon_4_5", "tue_9_10", "tue_10_11", "tue_11_12", "tue_12_1", "tue_1_2", "tue_2_3", "tue_3_4", "tue_4_5", "wed_9_10", "wed_10_11", "wed_11_12", "wed_12_1", "wed_1_2", "wed_2_3", "wed_3_4", "wed_4_5", "thu_9_10", "thu_10_11", "thu_11_12", "thu_12_1", "thu_1_2", "thu_2_3", "thu_3_4", "thu_4_5", "fri_9_10", "fri_10_11", "fri_11_12", "fri_12_1", "fri_1_2", "fri_2_3", "fri_3_4", "fri_4_5", "sat_9_10", "sat_10_11", "sat_11_12", "sat_12_1", "sat_1_2", "sat_2_3", "sat_3_4", "sat_4_5", "sun_9_10", "sun_10_11", "sun_11_12", "sun_12_1", "sun_1_2", "sun_2_3", "sun_3_4", "sun_4_5"]', booked_slots='["wed_12_1", "fri_9_10"]'),

            ]
            db.session.bulk_save_objects(doctors)
            db.session.commit()
            
            


    
    # add some patients
    with app.app_context():
        from models import Patient
        if not Patient.query.first():
            patients = [
                Patient(username="p", password="p", full_name="p", email="p@p", age=28, gender="Male", contact="123-456-7890", address="123 Main St, City", description="No known allergies."),
                Patient(username="Shivam", password="sh",  full_name="Shivam Gupta", email="shivam@example.com" , age=25, gender="Male", contact="987-654-3210", address="123 Main St, City", description="No known allergies."),
                Patient(username="Nisha", password="ni", full_name="Nisha Singh", email="nisha@example.com", age=25, gender="Female", contact="876-543-2109", address="456 Elm St, City", description="No known allergies."),
                Patient(username="Rahul", password="ra", full_name="Rahul Verma", email="rahul@example.com", age=22, gender="Male", contact="765-432-1098", address="789 Oak St, City", description="Diabetic."),
                Patient(username="Sneha", password="sn", full_name="Sneha Gupta", email="sneha@example.com", age=28, gender="Female", contact="654-321-0987", address="321 Pine St, City", description="No known allergies."),
                Patient(username="Vikram", password="vi", full_name="Vikram Singh", email="vikram@example.com", age=35, gender="Male", contact="543-210-9876", address="654 Maple St, City", description="Hypertension."),
                Patient(username="Anjali", password="an", full_name="Anjali Mehta", email="anjali@example.com", age=27, gender="Female", contact="432-109-8765", address="987 Cedar St, City", description="No known allergies."),
            ]
            db.session.bulk_save_objects(patients)
            db.session.commit()

    # add some medical records
    with app.app_context():
        from models import MedicalRecord
        if not MedicalRecord.query.first():
            medical_records = [
                MedicalRecord( patient_username="p", doctor_username="d" , tests_conducted="Blood Test, ECG" , notes="Patient is in good health." , treatment="Regular exercise and balanced diet." , prescriptions="Vitamin D supplements" , record_date=datetime.utcnow()),
                MedicalRecord( patient_username="Shivam", doctor_username="alice" , tests_conducted="MRI Scan" , notes="Mild concussion observed." , treatment="Rest and avoid screen time." , prescriptions="Pain relievers" , record_date=datetime.utcnow()),
                MedicalRecord( patient_username="Vikram", doctor_username="alice" , tests_conducted="Blood Pressure Monitoring" , notes="Elevated blood pressure levels." , treatment="Lifestyle modifications advised." , prescriptions="Antihypertensive medication" , record_date=datetime.utcnow()),
                MedicalRecord( patient_username="Shivam", doctor_username="alice" , tests_conducted="CBC, Throat Swab" , notes="Signs of viral infection." , treatment="Hydration and rest." , prescriptions="Paracetamol" , record_date=datetime.utcnow()),
                MedicalRecord( patient_username="Vikram", doctor_username="bob" , tests_conducted="Allergy Test" , notes="Allergic reaction to pollen." , treatment="Avoid allergens." , prescriptions="Antihistamines" , record_date=datetime.utcnow()),
                MedicalRecord( patient_username="Shivam", doctor_username="carol" , tests_conducted="X-Ray" , notes="Minor fracture in left arm." , treatment="Arm cast for 6 weeks." , prescriptions="Pain management medication" , record_date=datetime.utcnow()),
                MedicalRecord( patient_username="Nisha", doctor_username="alice" , tests_conducted="Skin Biopsy" , notes="Benign skin lesion." , treatment="No further treatment needed." , prescriptions="Topical ointment" , record_date=datetime.utcnow()),
            ]
            db.session.bulk_save_objects(medical_records)
            db.session.commit()



    # add some appointments
    with app.app_context():
        from models import Appointment
        if not Appointment.query.first():
            appointments = [
                Appointment( patient_username="p", doctor_username="d" , appointment_timeslot="mon_10_11", reason_for_visit="Regular check-up" , status="Upcoming" , booking_time=datetime.utcnow()),
                Appointment( patient_username="Shivam", doctor_username="alice" , appointment_timeslot="tue_11_12", reason_for_visit="Headache and dizziness" , status="Upcoming" , booking_time=datetime.utcnow()),
                Appointment( patient_username="Nisha", doctor_username="bob" , appointment_timeslot="wed_12_1", reason_for_visit="Child fever and cough" , status="Upcoming" , booking_time=datetime.utcnow()),
                Appointment( patient_username="Rahul", doctor_username="carol" , appointment_timeslot="thu_2_3", reason_for_visit="Knee pain after injury" , status="Upcoming" , booking_time=datetime.utcnow()),
                Appointment( patient_username="Sneha", doctor_username="d" , appointment_timeslot="fri_9_10", reason_for_visit="Skin rash and irritation" , status="Upcoming" , booking_time=datetime.utcnow()),
                Appointment( patient_username="Vikram", doctor_username="alice" , appointment_timeslot="sat_3_4", reason_for_visit="General health check-up" , status="Upcoming" , booking_time=datetime.utcnow())
            ]
            db.session.bulk_save_objects(appointments)
            db.session.commit()
    return app




if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
