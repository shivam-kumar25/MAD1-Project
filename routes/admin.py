from flask import Blueprint, render_template, redirect, url_for, flash, request , session
from models import Doctor,Patient, db, users, Admin , Appointment


admin_bp = Blueprint("admin", __name__)







@admin_bp.route("/dashboard/<string:admin_username>", methods=["GET"])
def admin_dashboard(admin_username):

       # --- Authentication check --- 
       if session.get("current_user") != admin_username:
              flash("Please log in to access the admin dashboard.", "danger")
              return redirect(url_for("auth.login"))
       
       
       # --- Fetch admin user ---
       current_user = db.session.query(Admin).filter_by(username=admin_username).first()
       if not current_user:
              flash("User not found.", "danger")
              return redirect(url_for("auth.login"))
       
              
       # --- Handle search query ---
       search_query = request.args.get("search_query", "").strip()

              
       if search_query:
              doctors = db.session.query(Doctor).filter(Doctor.username.ilike(f"%{search_query}%")).all() + db.session.query(Doctor).filter(Doctor.department_name.ilike(f"%{search_query}%")).all()
              patients = db.session.query(Patient).filter(Patient.username.ilike(f"%{search_query}%")).all()
              
       else:
              doctors = db.session.query(Doctor).all()
              patients = db.session.query(Patient).all()

       all_appointments = db.session.query(Appointment).filter(Appointment.status=="Upcoming").all()
       
       return render_template("admin/admin_dashboard.html", current_user=current_user, doctors=doctors, patients=patients , search_query=search_query, all_appointments=all_appointments)



@admin_bp.route("/search", methods=["GET"])
def search():
       
       search_query = request.args.get("search_query", "")
       doctors_finded = db.session.query(Doctor).filter(Doctor.username.contains(search_query)).all()
       patients_finded = db.session.query(Patient).filter(Patient.username.contains(search_query)).all()


       return redirect(url_for("admin.admin_dashboard" , admin_username="admin" , searched_doctors=doctors_finded , searched_patients=patients_finded))





@admin_bp.route("/add_doctor", methods=["GET", "POST"])
def add_doctor():    
       
       if session.get("current_user") != "admin":
              flash("Please log in to access the admin dashboard.", "danger")
              return redirect(url_for("auth.login"))    
       
       if request.method == "POST":
              username = request.form.get("username")
              full_name = request.form.get("full_name")
              email = request.form.get("email")
              password = request.form.get("password")
              specialization = request.form.get("specialization")
              department_name = request.form.get("department_name")
              experience = request.form.get("experience")
              
              all_doctors = db.session.query(Doctor).all()
              all_usernames = [doctor.username for doctor in all_doctors]
              all_emails = [doctor.email for doctor in all_doctors]

              if username in all_usernames:
                   flash("Username already exists. Please choose a different username.", "danger")
                   return redirect(url_for("admin.add_doctor"))

              if email in all_emails:
                   flash("Email already exists. Please choose a different email.", "danger")
                   return redirect(url_for("admin.add_doctor"))



              new_doctor = Doctor(username=username, full_name=full_name, email=email, password=password, specialization=specialization, department_name=department_name, experience=experience)
              
              db.session.add(new_doctor)
              db.session.commit()

              flash("Doctor added successfully!", "success")
              return redirect(url_for("admin.admin_dashboard" , current_user_username="admin"  , admin_username="admin"))


       if request.method == "GET":        
              current_user = session.get("current_user")      
              return render_template("admin/add_doctor.html" , current_user=current_user)
       



###############################################################################
###############################################################################
###############################################################################
###############################################################################
###############################################################################
###############################################################################
###############################################################################
###############################################################################
""" Actions on the doctors  """ 

@admin_bp.route("/edit_doctor/<string:doctor_username>", methods=["GET", "POST"])
def edit_doctor(doctor_username): 
       doctor_in_focus = db.session.query(Doctor).filter_by(username=doctor_username).first()
       # Check if the admin is logged in
       current_user_username = session.get("current_user" , "not_admin")  

       if session.get("role") != "admin":
              flash("Only admins can perform this action.", "danger")
              return redirect(url_for("auth.login"))
       
       if request.method == "POST":
              # Handle the form submission for editing doctor details
              doctor_in_focus.full_name = request.form.get("full_name")
              doctor_in_focus.email = request.form.get("email")
              doctor_in_focus.specialization = request.form.get("specialization")
              doctor_in_focus.department_name = request.form.get("department_name")
              doctor_in_focus.experience = request.form.get("experience")
              db.session.commit()
              flash("Doctor details updated successfully!", "success")
              return redirect(url_for("admin.admin_dashboard", admin_username= current_user_username , current_user =current_user_username))
       return render_template("admin/edit_doctor.html", admin_username=current_user_username  , current_user=current_user_username ,  doctor=doctor_in_focus)



@admin_bp.route("/blacklist_doctor/<string:doctor_username>", methods=["POST", "GET"])
def blacklist_doctor(doctor_username):
       
       # Authentication check
       if session.get("role") != "admin":
              flash("Only admins can perform this action.", "danger")
              return redirect(url_for("auth.login"))

       current_user_username = session.get("current_user" , "not_admin")

       doctor_in_focus = db.session.query(Doctor).filter_by(username=doctor_username).first()
       doctor_in_focus.is_blacklisted = True
       db.session.commit()
       flash("Doctor has been blacklisted.", "warning")
       return redirect(url_for("admin.admin_dashboard" , admin_username=current_user_username , current_user=current_user_username))

@admin_bp.route("/unblacklist_doctor/<string:doctor_username>", methods=["POST", "GET"])
def unblacklist_doctor(doctor_username):
       # Authentication check
       if session.get("role") != "admin":
              flash("Only admins can perform this action.", "danger")
              return redirect(url_for("auth.login"))

       current_user_username = session.get("current_user" , "not_admin")

       doctor_in_focus = db.session.query(Doctor).filter_by(username=doctor_username).first()
       doctor_in_focus.is_blacklisted = False
       db.session.commit()
       flash("Doctor has been removed from blacklist.", "success")
       return redirect(url_for("admin.admin_dashboard" , admin_username=current_user_username , current_user=current_user_username))


@admin_bp.route("/delete_doctor/<string:doctor_username>", methods=["POST" , "GET"])
def delete_doctor(doctor_username):
       current_user_username = session.get("current_user" , "not_admin")

       
       # Authentication check
       if session.get("role") != "admin":
              flash("Only admins can perform this action.", "danger")
              return redirect(url_for("auth.login"))    
       doctor_in_focus = db.session.query(Doctor).filter_by(username=doctor_username).first()
       if not doctor_in_focus:
              flash("Doctor not found.", "danger")
              return redirect(url_for("admin.admin_dashboard" , admin_username=current_user_username , current_user=current_user_username))
       db.session.delete(doctor_in_focus)
       db.session.commit()
       flash("Doctor deleted successfully.", "success")

       return redirect(url_for("admin.admin_dashboard" , admin_username=current_user_username , current_user=current_user_username))











###############################################################################
###############################################################################
###############################################################################
###############################################################################
###############################################################################
###############################################################################
###############################################################################
###############################################################################
""" Actions on the patients - Edit, Blacklist, Unblacklist, Delete """ 

@admin_bp.route("/edit_patient/<string:patient_username>", methods=["GET", "POST"])
def edit_patient(patient_username): 
       patient_in_focus = db.session.query(Patient).filter_by(username=patient_username).first()
       current_user_username = session.get("current_user" , "not_admin")

       if request.method == "POST":
              # Handle the form submission for editing patient details
              patient_in_focus.full_name = request.form.get("full_name")
              patient_in_focus.email = request.form.get("email")
              patient_in_focus.age = request.form.get("age")
              patient_in_focus.gender = request.form.get("gender")
              db.session.commit()
              flash("Patient details updated successfully.", "success")
              return redirect(url_for("admin.admin_dashboard", admin_username=current_user_username, current_user=current_user_username))


       if request.method == "GET":        
              current_user = db.session.query(Admin).filter_by(username=current_user_username).first()
              return render_template("admin/edit_patient.html" , current_user=current_user , patient_in_focus=patient_in_focus)       



@admin_bp.route("/blacklist_patient/<string:patient_username>", methods=["POST" , "GET"])
def blacklist_patient(patient_username):
       # Authentication check
       if session.get("role") != "admin":
              flash("Only admins can perform this action.", "danger")
              return redirect(url_for("auth.login"))

       current_user_username = session.get("current_user" , "not_admin")  
       
       patient_in_focus = db.session.query(Patient).filter_by(username=patient_username).first()
       patient_in_focus.is_blacklisted = True
       db.session.commit()
       flash("Patient has been blacklisted.", "warning")
       return redirect(url_for("admin.admin_dashboard" , admin_username=current_user_username , current_user=current_user_username))

@admin_bp.route("/unblacklist_patient/<string:patient_username>", methods=["POST" , "GET"])
def unblacklist_patient(patient_username):
       # Authentication check
       if session.get("role") != "admin":
              flash("Only admins can perform this action.", "danger")
              return redirect(url_for("auth.login"))

       current_user_username = session.get("current_user" , "not_admin")  
       
       patient_in_focus = db.session.query(Patient).filter_by(username=patient_username).first()
       patient_in_focus.is_blacklisted = False
       db.session.commit()
       flash("Patient has been removed from blacklist.", "success")
       return redirect(url_for("admin.admin_dashboard" , admin_username=current_user_username , current_user=current_user_username))   




@admin_bp.route("/delete_patient/<string:patient_username>", methods=["POST" , "GET"])
def delete_patient(patient_username):
       current_user_username = session.get("current_user" , "not_admin")  
       patient_in_focus = db.session.query(Patient).filter_by(username=patient_username).first()
       db.session.delete(patient_in_focus)
       db.session.commit()
       return redirect(url_for("admin.admin_dashboard" , admin_username=current_user_username, current_user=current_user_username))



