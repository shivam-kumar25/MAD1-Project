from flask import Blueprint, render_template, redirect, url_for, flash, request, session

from models import Admin,Patient, Doctor, db

auth_bp = Blueprint("auth", __name__)



@auth_bp.route("/register", methods=["GET", "POST"])
def register():
       if request.method == "POST":
              
              
              username = request.form.get("username")
              full_name = request.form.get("name")
              email = request.form.get("email")
              password = request.form.get("password")
              confirm_password = request.form.get("confirm_password")      
              
              
              
              
              if password != confirm_password:
                     flash("Passwords do not match!", "danger")
                     return redirect(url_for("auth.register"))
              

              # Further validation and user creation logic goes here
              all_patient_usernames = db.session.query(Patient).filter_by(username=username).all()
              all_doctor_usernames = db.session.query(Doctor).filter_by(username=username).all()
              all_admin_usernames = db.session.query(Admin).filter_by(username=username).all()


              all_patient_emails = db.session.query(Patient).filter_by(email=email).all()
              all_doctor_emails = db.session.query(Doctor).filter_by(email=email).all()
              all_admin_emails = db.session.query(Admin).filter_by(email=email).all()

              if username in all_patient_usernames or username in all_doctor_usernames or username in all_admin_usernames:
                     flash("Username already exists!", "danger")
                     return redirect(url_for("auth.register")) 
              
              if email in all_patient_emails or email in all_doctor_emails or email in all_admin_emails:
                     flash("Email already registered!", "danger")
                     return redirect(url_for("auth.register"))

              new_user = Patient(username=username, full_name=full_name, email=email, password=password)
              db.session.add(new_user)
              db.session.commit()
              flash("Registration successful! Please log in.", "success")
              return redirect(url_for("auth.login"))

       
       if request.method == "GET":
              return render_template("authentication/register.html" , current_user=None)
    

 


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
       
       if request.method == "POST":
              
              username = request.form.get("username")
              password = request.form.get("password")  


              all_patients = db.session.query(Patient).filter_by(username=username, password=password).all()
              all_doctors = db.session.query(Doctor).filter_by(username=username, password=password).all()
              admin_data = db.session.query(Admin).filter_by(username=username, password=password).all()
              
              
              if all_patients:
                     flash("Login successful!", "success")
                     patient_in_focus = db.session.query(Patient).filter_by(username=username, password=password).first()
                     
                     session["username"] = patient_in_focus.username
                     session["role"] = "patient"

                     return redirect(url_for("patients.patient_dashboard", patient_username=patient_in_focus.username))
              
              elif all_doctors:
                     flash("Login successful!", "success")
                     doctor_in_focus = db.session.query(Doctor).filter_by(username=username, password=password).first()
                     current_user = doctor_in_focus  # Since only doctor can access this page
                     
                     session["username"] = doctor_in_focus.username
                     session["role"] = "doctor"
                     
                     current_user = doctor_in_focus  # Since only doctor can access this page
                     return redirect(url_for("doctor.doctor_dashboard", doctor_username=doctor_in_focus.username , current_user = doctor_in_focus))
              
              elif admin_data:
                     flash("Login successful!", "success")
                     admin_data = db.session.query(Admin).filter_by(username=username, password=password).all()
                     current_user = admin_data[0]  # Since only admin can access this page

                     session["current_user"] = current_user.username
                     session["role"] = current_user.role

                     return redirect(url_for("admin.admin_dashboard" , admin_username= current_user.username))

                     
              else:
                     flash("Invalid credentials. Please try again.", "danger")
                     return redirect(url_for("auth.login"))    
              
              
              
       
       if request.method == "GET":
              return render_template("authentication/login.html" , current_user=None)     





@auth_bp.route("/logout")
def logout():
       
       session.clear()      
       flash("You have been logged out.", "info")
       return redirect(url_for("auth.login" , current_user=None))
