from datetime import date, datetime

import json
import os
import traceback

from flask import Flask, jsonify, request, session
from flask_cors import CORS
from flask_migrate import Migrate
from werkzeug.utils import secure_filename

from .config import Config
from .models import db, Application, CompanyProfile, PlacementDrive, StudentProfile, User
from .utils import verify_api

from flask_admin import Admin
from flask_admin.contrib.sqla import ModelView

def create_app():
    app = Flask(__name__)

    app.config.from_object(Config)

    db.init_app(app)
    CORS(
        app,
        supports_credentials=True,
        origins=["http://localhost:5173"]
    )
    
    Migrate(app, db)

    # Admin View
    admin = Admin(app, name="Placement Portal")
    admin.add_view(ModelView(User, db.session))
    admin.add_view(ModelView(StudentProfile, db.session))
    admin.add_view(ModelView(CompanyProfile, db.session))
    admin.add_view(ModelView(PlacementDrive, db.session))
    admin.add_view(ModelView(Application, db.session))

    # with app.app_context():
    #     print("Connecting to the database...")
    #     try:
    #         db.create_all()
    #         print("Successfully created all database tables!")
            
    #     except Exception as e:
    #         print(f"Error creating database tables: {e}")

    return app

app = create_app()

@app.route("/login", methods=["POST"])
def login():
    if not verify_api(request):
        return {"type":"invalid", "message":"Invalid request."}, 401
    data = request.get_json()
    email = data.get("email")
    password = data.get("password")
    try:
        user = User.query.filter_by(email=email,password=password).first()
        if not user:    
            return {"type":"fail", "message":"Invalid email or password."}, 401
        session['user_id'] = user.id
        session['role'] = user.role
        user_data = {
            "id":user.id,
            "role":user.role,
            "email":user.email
        }
        return jsonify({"type":"success", "message":"Login successful.", "user":user_data}), 200
    except Exception as e:
        return {"type":"invalid", "message":"Invalid request."}, 400


@app.route("/register", methods=["POST"])
def register():
    if not verify_api(request):
        return {"type":"invalid", "message":"Invalid request."}, 401
    data = json.loads(request.form.get("data"))
    email = data.get("email")
    password = data.get("password")
    role = data.get("role")
    try:
        user = User.query.filter_by(email=email).first()
        if not user:
            user = User(email=email, password=password, role=role)
            db.session.add(user)
            db.session.commit()
            if role == "student":
                student = data.get("student")
                fname = student.get("firstName")
                lname = student.get("lastName")
                phone = student.get("phoneNo")
                address = student.get("address")
                bio = student.get("bio")
                branch = student.get("branch")
                cgpa = student.get("cgpa")
                course = student.get("course")
                dateOfBirth = datetime.strptime(student.get("dateOfBirth"),"%Y-%m-%d").date()
                expectedGraduation = datetime.strptime(student.get("expectedGraduation"),"%Y-%m-%d").date()
                gender = student.get("gender")
                resume = request.files.get("resume")
                resume_filename = None
                if resume and resume.filename:
                    resume_filename = secure_filename(resume.filename)
                    resume.save(f'./uploads/{resume_filename}')
                student_obj = StudentProfile(user_id=user.id, first_name=fname, last_name=lname, bio=bio, cgpa=cgpa, phone=phone, branch=branch, graduation_year=expectedGraduation, gender=gender, address=address, course=course, date_of_birth=dateOfBirth, resume_file_path=resume_filename)
                db.session.add(student_obj)
                db.session.commit()
            elif role == "company":
                print("Company is made")
                company = data.get("company")
                address = company.get("address")
                companyName = company.get("companyName")
                hrName = company.get("hrName")
                hrContact = company.get("hrContact")
                description = company.get("description")
                website = company.get("website")
                company_obj = CompanyProfile(user_id=user.id, company_name=companyName, hr_name=hrName, hr_contact=hrContact, description=description, website=website, address=address)
                print(company_obj)
                db.session.add(company_obj)
                db.session.commit()

            return {"type":"success", "message":"User registered successfully. Please login."}, 200
        else:
            return {"type":"error", "message":"Email already registered. Please login."}, 200
        #return {"type":"invalid", "message":"Invalid request."}, 400
    except Exception as e:
        print(e)
        traceback.print_exc()
        return {"type":"invalid", "message":"Invalid request."}, 400


@app.route("/logout", methods=["POST"])
def logout():
    if not verify_api(request):
        return {"type":"invalid", "message":"Invalid request."}, 401
    session.clear()
    return {"type":"success", "message":"Logged out successfully."}, 200


@app.route('/check-login', methods=["GET"])
def check_login():
    if "user_id" in session:
        return { "loggedIn":True, "role": session["role"] }, 200
    return { "loggedIn":False }, 401


@app.route("/student/profile", methods=["GET", "POST", "PUT", "DELETE", "PATCH"])
def student_profile():
    if "user_id" not in session or session.get("role") != "student":
        return {"type":"error", "message":"Unauthorized access."}, 401
    user_id = session["user_id"]
    student_profile = StudentProfile.query.filter_by(user_id=user_id).first()
    if not student_profile:
        return {"type":"error", "message":"Student profile not found."}, 404
    if request.method == "GET":
        profile_data = {
            "firstName": student_profile.first_name,
            "lastName": student_profile.last_name,
            "bio": student_profile.bio,
            "cgpa": student_profile.cgpa,
            "phoneNo": student_profile.phone,
            "branch": student_profile.branch,
            "graduationYear": student_profile.graduation_year,
            "gender" : student_profile.gender,
            "address": student_profile.address,
            "course": student_profile.course,
            "dateOfBirth": student_profile.date_of_birth,
            "resumeFilePath": student_profile.resume_file_path
        }
        return {"type":"success", "message":"Student dashboard data retrieved.", "profile": profile_data}, 200
    elif request.method == "POST":
        data = request.get_json()
        student_profile.first_name = data.get("firstName", student_profile.first_name)
        student_profile.last_name = data.get("lastName", student_profile.last_name)
        student_profile.bio = data.get("bio", student_profile.bio)
        student_profile.cgpa = data.get("cgpa", student_profile.cgpa)
        student_profile.phone = data.get("phoneNo", student_profile.phone)
        student_profile.branch = data.get("branch", student_profile.branch)
        student_profile.graduation_year = data.get("graduationYear", student_profile.graduation_year)
        student_profile.gender = data.get("gender", student_profile.gender)
        student_profile.address = data.get("address", student_profile.address)
        student_profile.course = data.get("course", student_profile.course)
        student_profile.date_of_birth = data.get("dateOfBirth", student_profile.date_of_birth)
        db.session.commit()
        return {"type":"success", "message":"Student profile updated successfully."}, 200
    elif request.method == "DELETE":
        db.session.delete(student_profile)
        db.session.commit()
        return {"type":"success", "message":"Student profile deleted successfully."}, 200
    


@app.route("/company/profile", methods=["GET", "POST", "PUT", "DELETE", "PATCH"])
def company_profile():
    if "user_id" not in session or session.get("role") != "company":
        return {"type":"error", "message":"Unauthorized access."}, 401
    user_id = session["user_id"]
    company_profile = CompanyProfile.query.filter_by(user_id=user_id).first()
    if not company_profile:
        return {"type":"error", "message":"Company profile not found."}, 404
    if request.method == "GET":
        profile_data = {
            "companyName": company_profile.company_name,
            "hrName": company_profile.hr_name,
            "hrContact": company_profile.hr_contact,
            "description": company_profile.description,
            "website": company_profile.website,
            "address": company_profile.address
        }
        return {"type":"success", "message":"Company dashboard data retrieved.", "profile": profile_data}, 200
    elif request.method == "POST":
        data = request.get_json()
        company_profile.company_name = data.get("companyName", company_profile.company_name)
        company_profile.hr_name = data.get("hrName", company_profile.hr_name)
        company_profile.hr_contact = data.get("hrContact", company_profile.hr_contact)
        company_profile.description = data.get("description", company_profile.description)
        company_profile.website = data.get("website", company_profile.website)
        company_profile.address = data.get("address", company_profile.address)
        db.session.commit()
        return {"type":"success", "message":"Company profile updated successfully."}, 200
    elif request.method == "DELETE":
        db.session.delete(company_profile)
        db.session.commit()
        return {"type":"success", "message":"Company profile deleted successfully."}, 200


@app.route("/student/dashboard", methods=["GET", "POST"])
def student_dashboard():
    if "user_id" not in session or session.get("role") != "student":
        return {"type":"error", "message":"Unauthorized access."}, 401
    user_id = session["user_id"]
    student_profile = StudentProfile.query.filter_by(user_id=user_id).first()
    if not student_profile:
        print("Student profile not found for user_id:", user_id)
        return {"type":"error", "message":"Student profile not found."}, 404
    if request.method == "GET":
        applications = Application.query.filter_by(student_id=student_profile.id).all()
        applications_data = []
        for application in applications:
            drive = PlacementDrive.query.get(application.drive_id)
            application_data = {
                "id": application.id,
                "companyName": drive.company.company_name,
                "jobTitle": drive.job_title,
                "status": application.status,
                "appliedAt": application.applied_at.isoformat()
            }
            applications_data.append(application_data)
        
        drives = PlacementDrive.query.all()
        drives_data = []
        for drive in drives:
            drive_data = {
                "id": drive.id,
                "companyName": drive.company.company_name,
                "jobTitle": drive.job_title,
                "jobDescription": drive.job_description,
                "eligibleBranches": drive.eligible_branches,
                "minCgpa": drive.min_cgpa,
                "eligibleYear": drive.eligible_year,
                "locations": drive.locations,
                "jobType": drive.job_type,
                "ctc": drive.ctc,
                "applicationDeadline": drive.application_deadline.isoformat(),
                "status": drive.status
            }
            drives_data.append(drive_data)
        return jsonify({"type":"success", "message":"Student dashboard data retrieved.", "applications": applications_data, "drives": drives_data}), 200

    elif request.method == "POST":
        data = request.get_json()
        drive_id = data.get("driveId")
        drive = PlacementDrive.query.get(drive_id)
        if not drive:
            return {"type":"error", "message":"Placement drive not found."}, 404
        application = Application(student_id=student_profile.id, drive_id=drive.id)
        db.session.add(application)
        db.session.commit()
        return {"type":"success", "message":"Application submitted successfully."}, 200

    elif request.method == "DELETE":
        data = request.get_json()
        application_id = data.get("applicationId")
        application = Application.query.get(application_id)
        if not application:
            return {"type":"error", "message":"Application not found."}, 404
        db.session.delete(application)
        db.session.commit()
        return {"type":"success", "message":"Application withdrawn successfully."}, 200


@app.route("/company/dashboard", methods=["GET", "POST"])
def company_dashboard():
    if "user_id" not in session or session.get("role") != "company":
        return {"type":"error", "message":"Unauthorized access."}, 401
    user_id = session["user_id"]
    company_profile = CompanyProfile.query.filter_by(user_id=user_id).first()
    if not company_profile:
        return {"type":"error", "message":"Company profile not found."}, 404
    if request.method == "GET":
        drives = PlacementDrive.query.filter_by(company_id=company_profile.id).all()
        drives_data = []
        for drive in drives:
            drive_data = {
                "id": drive.id,
                "title": drive.title,
                "description": drive.description,
                "date": drive.date.isoformat(),
                "location": drive.locations,
                "job_type": drive.job_type,
                "application_deadline": drive.application_deadline.isoformat(),
                "status": drive.status,
                "eligible_branches": drive.eligible_branches,
                "min_cgpa": drive.min_cgpa,
                "eligible_year": drive.eligible_year,
                "created_at": drive.created_at.isoformat(),
                "applications": len(drive.applications),
            }
            drives_data.append(drive_data)
        return {"type":"success", "message":"Company dashboard data retrieved.", "drives": drives_data}, 200
    elif request.method == "POST":
        data = request.get_json()
        job_title = data.get("jobTitle")
        job_description = data.get("jobDescription")
        eligible_branches = data.get("eligibleBranches")
        min_cgpa = data.get("minCgpa")
        eligible_year = data.get("eligibleYear")
        locations = data.get("locations")
        job_type = data.get("jobType")
        application_deadline = data.get("applicationDeadline")
        status = data.get("status", "Pending")
        new_drive = PlacementDrive(company_id=company_profile.id, job_title=job_title, job_description=job_description, eligible_branches=eligible_branches, min_cgpa=min_cgpa, eligible_year=eligible_year, locations=locations, job_type=job_type, application_deadline=application_deadline, status=status)
        db.session.add(new_drive)
        db.session.commit()
        return {"type":"success", "message":"Placement drive created successfully."}, 200



if __name__ == "__main__":
    app.run(debug=True)