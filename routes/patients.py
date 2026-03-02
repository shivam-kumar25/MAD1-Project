from flask import Blueprint, render_template, redirect, session, url_for, flash, request


patient_bp = Blueprint("patients", __name__)



@patient_bp.route("/dashboard/<string:patient_username>")
def patient_dashboard( patient_username):
    from models import db, Doctor, Patient, Department, Appointment
    current_user_username = session.get("username")
    all_doctors = Doctor.query.all()    

    if current_user_username != patient_username:
        flash("Please log in to access the patient dashboard.", "danger")
        return redirect(url_for("auth.login", current_user=None))


    if request.method == "POST":
        return redirect(url_for("patients.patient_dashboard", patient_username=patient_username))


    if request.method == "GET":
        patient_in_focus = Patient.query.filter_by(username=patient_username).first()
        all_departments = Department.query.all()
        
        patients_appointments = Appointment.query.filter_by(patient_username=patient_in_focus.username).all()

        return render_template("patient/patient_dashboard.html", current_user=patient_in_focus, departments=all_departments, patient_in_focus=patient_in_focus , appointments=patients_appointments , all_doctors=all_doctors)







# edit profile
@patient_bp.route("/edit_profile/<string:patient_username>", methods=["GET", "POST"])
def edit_profile(patient_username):
    from models import db, Doctor, Patient, Department

    
    if request.method == "POST":
            
        patient_in_focus = db.session.query(Patient).filter_by(username=patient_username).first()
        current_user = session.get("username")
        
        
        if current_user != patient_in_focus.username:
            flash("You are not authorized to edit this profile.", "danger")
            return redirect(url_for("auth.login", current_user=None))
    
        patient_in_focus.full_name = request.form.get("full_name")
        patient_in_focus.email = request.form.get("email")
        patient_in_focus.age = request.form.get("age")
        patient_in_focus.gender = request.form.get("gender")
        patient_in_focus.contact = request.form.get("contact")
        patient_in_focus.address = request.form.get("address")
        patient_in_focus.description = request.form.get("description")
        db.session.commit()
        
        flash("Profile updated successfully!", "success")
        return redirect(url_for("patients.patient_dashboard", patient_username=patient_in_focus.username))

    if request.method == "GET":
        patient_in_focus = db.session.query(Patient).filter_by(username=patient_username).first()
        if not patient_in_focus:
            flash("Patient not found.", "danger")
            return redirect(url_for("auth.login", current_user=None))
        return render_template("patient/edit_profile.html",current_user = patient_in_focus, patient=patient_in_focus)




@patient_bp.route("/view_department/<int:department_id>")
def view_department(department_id):
    from models import db, Doctor, Patient, Department

    
    current_user = session.get("username")
    user_in_focus = Patient.query.filter_by(username=current_user).first() if current_user else None
    
    if not session.get("username"):
        flash("Please log in to access the department details.", "warning")
        return redirect(url_for("auth.login", current_user=None))
    
    
    if request.method == "GET":
        
        department = Department.query.get(department_id)    

        Doctors_in_department = Doctor.query.filter_by(department_name=department.name).all()

        return render_template("patient/view_department.html", current_user=user_in_focus, department=department, doctors=Doctors_in_department)









#########################################################################################
#########################################################################################
#########################################################################################
#########################################################################################
#########################################################################################
""" Appointment Management """
#########################################################################################
#########################################################################################
#########################################################################################
#########################################################################################
#########################################################################################
    


@patient_bp.route("/book_appointment/<string:doctor_username>", methods=["GET", "POST"])
def book_appointment(doctor_username):  
    from models import db, Doctor, Patient, Appointment
    
    
    if request.method == "POST":
        current_user_username = session.get("username")
        doctor_to_book = Doctor.query.filter_by(username=doctor_username).first()
        selected_slot = request.form.get("selected_slot")
        
        
        if selected_slot is None:
            flash("Please select a time slot to book an appointment.", "warning")
            return redirect(url_for("doctor.check_availability", doctor_username=doctor_username))
        
        
        if not current_user_username or session.get("role") != "patient":
            flash("You need to be logged in as a patient to book an appointment.", "warning")
            return redirect(url_for("auth.login", current_user=None))
        
        patient_in_focus = Patient.query.filter_by(username=current_user_username).first()
    
    
        return render_template("patient/book_appointment.html", current_user=patient_in_focus, doctor=doctor_to_book, selected_slot=selected_slot)





@patient_bp.route("/book_appointment_confirm/<string:doctor_username>", methods=["GET", "POST"])
def book_appointment_confirm(doctor_username):
    from models import db, Doctor, Patient, Appointment

    if request.method == "POST":
        current_user_username = session.get("username")
        selected_slot = request.form.get("selected_slot")
        reason_for_visit = request.form.get("reason")

        if not current_user_username or session.get("role") != "patient":
            flash("You need to be logged in as a patient to book an appointment.", "warning")
            return redirect(url_for("auth.login", current_user=None))

        patient_in_focus = Patient.query.filter_by(username=current_user_username).first()
        doctor_to_book = Doctor.query.filter_by(username=doctor_username).first()

        if not patient_in_focus:
            flash("Patient not found.", "danger")
            return redirect(url_for("auth.login", current_user=None))

        if not selected_slot:
            flash("Please select a time slot to book an appointment.", "warning")
            return redirect(url_for("doctor.check_availability", doctor_username=doctor_username))

        if not reason_for_visit:
            flash("Please provide a reason for the visit.", "warning")
            return redirect(url_for("patients.book_appointment", doctor_username=doctor_username))

        new_appointment = Appointment(
            patient_username=patient_in_focus.username,
            doctor_username=doctor_to_book.username,
            appointment_timeslot=selected_slot,
            reason_for_visit=reason_for_visit
        )
        db.session.add(new_appointment)
        
        doctor_to_book.booked_slots = str(eval(doctor_to_book.booked_slots) + [selected_slot]) if doctor_to_book.booked_slots else str([selected_slot])     
        db.session.commit()

        flash("Appointment booked successfully!", "success")
        return redirect(url_for("patients.patient_dashboard", patient_username=patient_in_focus.username))

    return redirect(url_for("patients.patient_dashboard", patient_username=session.get("username")))



# cancel appointment
@patient_bp.route("/cancel_appointment/<int:appointment_id>", methods=["POST" , "GET"])
def cancel_appointment(appointment_id): 
    from models import db, Appointment, Doctor, Patient

    current_user_username = session.get("username")
    if not current_user_username or session.get("role") != "patient":
        flash("You need to be logged in as a patient to cancel an appointment.", "warning")
        return redirect(url_for("auth.login", current_user=None))

    appointment_to_cancel = Appointment.query.filter_by(id=appointment_id).first()
    if not appointment_to_cancel or appointment_to_cancel.patient_username != current_user_username:
        flash("Appointment not found or you are not authorized to cancel this appointment.", "danger")
        return redirect(url_for("patients.patient_dashboard", patient_username=current_user_username))

    doctor_of_appointment = Doctor.query.filter_by(username=appointment_to_cancel.doctor_username).first()
    
    if doctor_of_appointment and doctor_of_appointment.booked_slots:
        booked_slots_list = eval(doctor_of_appointment.booked_slots)
        if appointment_to_cancel.appointment_timeslot in booked_slots_list:
            booked_slots_list.remove(appointment_to_cancel.appointment_timeslot)
            doctor_of_appointment.booked_slots = str(booked_slots_list)
    
    db.session.delete(appointment_to_cancel)
    db.session.commit()

    flash("Appointment canceled successfully.", "success")
    return redirect(url_for("patients.patient_dashboard", patient_username=current_user_username))




@patient_bp.route("/history/<string:patient_username>")
def patient_history(patient_username):
    
    from models import db, MedicalRecord, Patient

    current_user_username = session.get("username")
    patient_in_focus = Patient.query.filter_by(username=patient_username).first()
    # if not current_user_username or session.get("role") != "patient" or session.get("role") != "doctor":
    #     flash("You need to be logged in as a patient to view medical history.", "warning")
    #     return redirect(url_for("auth.login", current_user=None))


    medical_records = MedicalRecord.query.filter_by(patient_username=patient_username).all()
    
    if current_user_username != patient_username and session.get("role") != "doctor":
        flash("You are not authorized to view this medical history.", "danger")
        return redirect(url_for("auth.login", current_user=None))
    
    doctor_username = session.get("username") if session.get("role") == "doctor" else ""

    return render_template("patient/patient_history.html", current_user=patient_in_focus, patient_medical_records=medical_records , patient_in_focus=patient_in_focus, doctor_username=doctor_username    )
