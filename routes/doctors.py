from flask import Blueprint, render_template, redirect, url_for, flash, request, session



doctor_bp = Blueprint("doctor", __name__)





@doctor_bp.route("/dashboard/<string:doctor_username>")
def doctor_dashboard(doctor_username):

    
    if request.method == "GET":
            
        from models import Doctor, Patient, Admin, Appointment
        
        current_user_username = session.get("username")
        doctor_in_focus = Doctor.query.filter_by(username=doctor_username).first()
        
    
        current_user_username = session.get("username")
        doctor_in_focus = Doctor.query.filter_by(username=doctor_username).first()
        
        if not current_user_username:
            flash("You need to be logged in to access the dashboard.", "warning")
            return redirect(url_for("auth.login", current_user=None))
        
        if not doctor_in_focus or session.get("role") != "doctor" or session.get("username") != doctor_username:
            flash("You need to be logged in as the correct doctor to access this dashboard.", "warning")
            return redirect(url_for("auth.login", current_user=None))

        # assigned patients
        assigned_patients = Appointment.query.filter_by(doctor_username=doctor_in_focus.username).all()
        unique_patient_usernames_and_object = set()
        for appointment in assigned_patients:
            unique_patient_usernames_and_object.add(Patient.query.filter_by(username=appointment.patient_username).first())
        assigned_patients = list(unique_patient_usernames_and_object)  
            
        
        
        
        
        
        # upcoming appointments 
        all_appointments = Appointment.query.filter_by(doctor_username=doctor_in_focus.username).all()
        active_appointments = [appt for appt in all_appointments if appt.status == "Upcoming"]
        
        
        
        
        
        return render_template("doctor/doctor_dashboard.html" , current_user=doctor_in_focus, doctor_username=doctor_in_focus.username ,doctor=doctor_in_focus, assigned_patients=assigned_patients, upcoming_appointments=active_appointments,total_appointments=len(all_appointments))








@doctor_bp.route("/view_profile/<string:doctor_username>")
def view_profile(doctor_username):
    
    if request.method == "GET":
            
        from models import Doctor, Patient, Admin
        
        
        profile_to_view = Doctor.query.filter_by(username=doctor_username).first()
        
        current_user_username = session.get("username")
        if not current_user_username :
            flash("You need to be logged in to view profiles.", "warning")
            return redirect(url_for("auth.login", current_user=None))
        
        elif Patient.query.filter_by(username=current_user_username).first() : 
            from models import Patient
            current_user = Patient.query.filter_by(username=current_user_username).first()
        
        elif Doctor.query.filter_by(username=current_user_username).first():
            from models import Doctor
            current_user = Doctor.query.filter_by(username=current_user_username).first()   

        elif Admin.query.filter_by(username=current_user_username).first():
            from models import Admin
            current_user = Admin.query.filter_by(username=current_user_username).first()

            

        return render_template("doctor/view_profile.html", current_user=current_user, doctor=profile_to_view)

    if request.method == "POST":
        # Logic to handle profile updates can be added here
        pass


 
 
    
#########################################################################################
#########################################################################################
#########################################################################################
#########################################################################################
#########################################################################################
""" Availability Management """
#########################################################################################
#########################################################################################
#########################################################################################
#########################################################################################
#########################################################################################


@doctor_bp.route("/check_availability/<string:doctor_username>")
def check_availability(doctor_username):

    if request.method == "POST":
        return redirect(url_for("doctor.check_availability", doctor_username=doctor_username))
        
    
    if request.method == "GET":
        from models import Doctor, Patient, Admin
            
        current_user_username = session.get("username")
        if not current_user_username:
            flash("You need to be logged in to view availability.", "warning")
            return redirect(url_for("auth.login", current_user=None))   
        
        elif Doctor.query.filter_by(username=current_user_username).first():
            from models import Doctor
            current_user = Doctor.query.filter_by(username=current_user_username).first()   
            
        elif Patient.query.filter_by(username=current_user_username).first(): 
            from models import Patient
            current_user = Patient.query.filter_by(username=current_user_username).first()
            
        elif Admin.query.filter_by(username=current_user_username).first():
            from models import Admin
            current_user = Admin.query.filter_by(username=current_user_username).first()
        
        
        doctor_to_view = Doctor.query.filter_by(username=doctor_username).first()

        availability_slots = doctor_to_view.availabilities_slots
        list_of_availability_slots = eval(availability_slots) if availability_slots else []

        booked_slots = doctor_to_view.booked_slots
        list_of_booked_slots = eval(booked_slots) if booked_slots else []



        return render_template("doctor/check_availability.html", current_user=current_user, doctor=doctor_to_view, availability=list_of_availability_slots, booked=list_of_booked_slots)

    






@doctor_bp.route("/edit_availability/<string:doctor_username>", methods=["GET", "POST"])
def edit_availability(doctor_username):
    from models import Doctor, db
    
    current_user_username = session.get("username")
    
    if not current_user_username:
        flash("You need to be logged in to edit availability.", "warning")
        return redirect(url_for("auth.login", current_user=None))
    
    elif Doctor.query.filter_by(username=current_user_username).first():
        from models import Doctor
        current_user = Doctor.query.filter_by(username=current_user_username).first()
    
    else:
        flash("Only doctors can edit availability.", "danger")
        return redirect(url_for("auth.login", current_user=None))
    
    
    doctor_in_focus = Doctor.query.filter_by(username=doctor_username).first() 
    booked_slots = eval(doctor_in_focus.booked_slots) if doctor_in_focus.booked_slots else []
    
    
    if request.method == "POST":
        from models import Doctor, db
        doctor_in_focus = Doctor.query.filter_by(username=doctor_username).first()
        current_user = doctor_in_focus  # Since only doctor can access this page
        list_of_availability_slots = eval(doctor_in_focus.availabilities_slots) if doctor_in_focus.availabilities_slots else []
        selected_availability = request.form.getlist("availability")
    
        if doctor_in_focus:
            doctor_in_focus.availabilities_slots = str(selected_availability)
            db.session.commit()
            flash("Availability updated successfully!", "success")
            return redirect(url_for("doctor.edit_availability", doctor_username=doctor_username))
            
        else:
            flash("Doctor not found.", "danger")
        
        return redirect(url_for("doctor.edit_availability", doctor_username=doctor_username))
    
    
    if request.method == "GET":
        from models import Doctor, db
        list_of_availability_slots = eval(doctor_in_focus.availabilities_slots) if doctor_in_focus.availabilities_slots else []


        return render_template("doctor/edit_availability.html", current_user=current_user, doctor=doctor_in_focus , availability=list_of_availability_slots, booked=booked_slots) 



    
    
    
    
    
#########################################################################################
#########################################################################################
#########################################################################################
#########################################################################################
#########################################################################################
""" Appointments and Medical Records Management Routes """
#########################################################################################
#########################################################################################
#########################################################################################
#########################################################################################
#########################################################################################
    

# update medical records routes   
@doctor_bp.route("/update_patient_history/<string:doctor_username>/<string:patient_username>", methods=["GET", "POST"])
def update_patient_history(doctor_username, patient_username):
    from models import Doctor, Patient, MedicalRecord, db
    current_user_username = session.get("username")
    
    if not current_user_username:
        flash("You need to be logged in to update medical records.", "warning")
        return redirect(url_for("auth.login", current_user=None))
    
    elif Doctor.query.filter_by(username=current_user_username).first():
        from models import Doctor
        current_user = Doctor.query.filter_by(username=current_user_username).first()
    
    else:
        flash("Only doctors can update medical records.", "danger")
        return redirect(url_for("auth.login", current_user=None))
    
    
    doctor_in_focus = Doctor.query.filter_by(username=doctor_username).first() 
    patient_in_focus = Patient.query.filter_by(username=patient_username).first()
    
    
    if request.method == "POST":
        
        
        visit_type = request.form.get("visit_type")
        tests_conducted = request.form.get("test_done")
        diagnosis = request.form.get("diagnosis")
        medicines = request.form.get("medicines")   
        note = request.form.get("note")
        
        new_record = MedicalRecord(
            patient_username=patient_in_focus.username,
            doctor_username=doctor_in_focus.username,
            tests_conducted=tests_conducted,
            notes=note,
            treatment=diagnosis,
            prescriptions=medicines,
            record_date=db.func.current_timestamp()
        )
        db.session.add(new_record)
        db.session.commit()
        
        flash("Medical record updated successfully!", "success")
        # redirect to patient's medical record page after updating
        return redirect(url_for("patients.patient_history", patient_username=patient_username , patient_in_focus=patient_in_focus))
    
    
    if request.method == "GET":
        
        
        return render_template("doctor/update_patient_history.html" , current_user=current_user, doctor=doctor_in_focus, patient=patient_in_focus)
    
    
    
# mark appointment as completed
@doctor_bp.route("/mark_appointment_completed/<int:appointment_id>", methods=["POST", "GET" ])  
def mark_appointment_completed(appointment_id):
    from models import db, Appointment

    current_user_username = session.get("username")
    if not current_user_username or session.get("role") != "doctor":
        flash("You need to be logged in as a doctor to mark appointments as completed.", "warning")
        return redirect(url_for("auth.login", current_user=None))

    appointment_to_update = Appointment.query.filter_by(id=appointment_id).first()
    if not appointment_to_update or appointment_to_update.doctor_username != current_user_username:
        flash("Appointment not found or you are not authorized to update this appointment.", "danger")
        return redirect(url_for("doctor.doctor_dashboard", doctor_username=current_user_username))

    appointment_to_update.status = "Completed"
    db.session.commit()

    flash("Appointment marked as completed.", "success")
    return redirect(url_for("doctor.doctor_dashboard", doctor_username=current_user_username))

# mark appointment as cancelled
@doctor_bp.route("/mark_appointment_cancelled/<int:appointment_id>", methods=["POST", "GET" ])  
def mark_appointment_cancelled(appointment_id): 
    from models import db, Appointment, Doctor

    current_user_username = session.get("username")
    if not current_user_username or session.get("role") != "doctor":
        flash("You need to be logged in as a doctor to cancel an appointment.", "warning")
        return redirect(url_for("auth.login", current_user=None))

    appointment_to_update = Appointment.query.filter_by(id=appointment_id).first()
    if not appointment_to_update or appointment_to_update.doctor_username != current_user_username:
        flash("Appointment not found or you are not authorized to update this appointment.", "danger")
        return redirect(url_for("doctor.doctor_dashboard", doctor_username=current_user_username))

    doctor_of_appointment = Doctor.query.filter_by(username=appointment_to_update.doctor_username).first()
    
    
    if doctor_of_appointment and doctor_of_appointment.booked_slots:
        booked_slots_list = eval(doctor_of_appointment.booked_slots)
        if appointment_to_update.appointment_timeslot in booked_slots_list:
            booked_slots_list.remove(appointment_to_update.appointment_timeslot)
            doctor_of_appointment.booked_slots = str(booked_slots_list)
    
    appointment_to_update.status = "Cancelled"
    db.session.commit()

    flash("Appointment marked as cancelled.", "success")
    return redirect(url_for("doctor.doctor_dashboard", doctor_username=current_user_username))