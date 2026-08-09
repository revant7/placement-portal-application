import json
import os
import traceback
from datetime import datetime

from celery import Celery, Task
from celery.result import AsyncResult
from celery.schedules import crontab
from config import Config
from flask import Flask, jsonify, request, send_from_directory, session
from flask_admin import Admin
from flask_admin.contrib.sqla import ModelView
from flask_cors import CORS
from flask_migrate import Migrate, migrate, upgrade
from models import (
    AdminReport,
    Application,
    CompanyProfile,
    PlacementDrive,
    StudentProfile,
    User,
    db,
)
from tasks import (
    create_monthly_report,
    send_daily_reminders,
    send_drive_applications,
    send_monthly_report,
    send_student_applications,
)
from utils import (
    drive_eligibility,
    isoformat_or_none,
    parse_date,
    parse_datetime,
    save_student_file,
    student_graduation_year,
    verify_api,
)


def create_celery_app(flask_app):
    class FlaskTask(Task):
        def __call__(self, *args: list, **kwargs: dict) -> object:
            with flask_app.app_context():
                return self.run(*args, **kwargs)

    celery_app = Celery(flask_app.name, task_cls=FlaskTask)
    celery_app.config_from_object(flask_app.config["CELERY"])
    celery_app.set_default()
    flask_app.extensions["celery"] = celery_app
    return celery_app
    
def create_app():
    app = Flask(__name__)
    app.config.from_mapping(
    CELERY={
        "broker_url": "redis://localhost:6379/0",
        "result_backend": "redis://localhost:6379/0",
    })
    app.config.from_object(Config)
    app.config.setdefault("UPLOAD_FOLDER", os.path.abspath("uploads"))

    db.init_app(app)
    
    CORS(
        app,
        supports_credentials=True,
        origins=["http://localhost:5173"]
    )
    
    # Migrate(app, db)
    celery_app = create_celery_app(app)
    celery_app.conf.enable_utc = False
    celery_app.conf.timezone = 'Asia/Kolkata'
    celery_app.conf.beat_schedule = {
        "daily-placement-reminders": {
            "task": "send_daily_reminders",
            "schedule": crontab(hour=8, minute=0),
        },
        "monthly-placement-report": {
            "task": "send_monthly_report",
            "schedule": crontab(day_of_month=1, hour=1, minute=0),
        },
    }

    admin = Admin(app, name="Placement Portal")
    admin.add_view(ModelView(User, db))
    admin.add_view(ModelView(StudentProfile, db))
    admin.add_view(ModelView(CompanyProfile, db))
    admin.add_view(ModelView(PlacementDrive, db))
    admin.add_view(ModelView(Application, db))
    admin.add_view(ModelView(AdminReport, db))

    with app.app_context():
        # migrate(message="Automated migration script")
        # upgrade()
        db.create_all()

    return app, celery_app

app, celery_app = create_app()
with app.app_context():
    db.engine.dispose()

import tasks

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
                profile_photo = request.files.get("profilePhoto")
                student_obj = StudentProfile(user_id=user.id, first_name=fname, last_name=lname, bio=bio, cgpa=cgpa, phone=phone, branch=branch, graduation_year=expectedGraduation, gender=gender, address=address, course=course, date_of_birth=dateOfBirth)
                db.session.add(student_obj)
                db.session.commit()
                student_obj.resume_file_path = save_student_file(resume, student_obj.id, app.config["UPLOAD_FOLDER"])
                student_obj.profile_photo_path = save_student_file(profile_photo, student_obj.id, app.config["UPLOAD_FOLDER"], "profile_photo")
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
            "id": student_profile.id,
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
            "resumeFilePath": student_profile.resume_file_path,
            "profilePhotoPath": student_profile.profile_photo_path,
            "profilePhotoUrl": f"/student/profile/photo/{student_profile.id}/{student_profile.profile_photo_path}" if student_profile.profile_photo_path else None,
            "email": student_profile.user.email
        }
        return {"type":"success", "message":"Student profile data retrieved.", "profile": profile_data}, 200
    elif request.method == "POST":
        if request.content_type and request.content_type.startswith("multipart/form-data"):
            data = json.loads(request.form.get("data", "{}"))
            resume = request.files.get("resume")
            profile_photo = request.files.get("profilePhoto")
        else:
            data = request.get_json()
            resume = None
            profile_photo = None

        student_profile.first_name = data.get("firstName", student_profile.first_name)
        student_profile.last_name = data.get("lastName", student_profile.last_name)
        student_profile.bio = data.get("bio", student_profile.bio)
        student_profile.cgpa = data.get("cgpa", student_profile.cgpa)
        student_profile.phone = data.get("phoneNo", student_profile.phone)
        student_profile.branch = data.get("branch", student_profile.branch)
        student_profile.graduation_year = parse_date(data.get("graduationYear")) or student_profile.graduation_year
        student_profile.gender = data.get("gender", student_profile.gender)
        student_profile.address = data.get("address", student_profile.address)
        student_profile.course = data.get("course", student_profile.course)
        student_profile.date_of_birth = parse_date(data.get("dateOfBirth")) or student_profile.date_of_birth
        if resume and resume.filename:
            student_profile.resume_file_path = save_student_file(resume, student_profile.id, app.config["UPLOAD_FOLDER"])
        if profile_photo and profile_photo.filename:
            student_profile.profile_photo_path = save_student_file(profile_photo, student_profile.id, app.config["UPLOAD_FOLDER"], "profile_photo")
        db.session.commit()
        return {"type":"success", "message":"Student profile updated successfully."}, 200
    elif request.method == "DELETE":
        db.session.delete(student_profile)
        db.session.commit()
        return {"type":"success", "message":"Student profile deleted successfully."}, 200


@app.route("/student/profile/resume/<int:student_id>", methods=["GET"])
def student_resume(student_id):
    if "user_id" not in session:
        return {"type":"error", "message":"Unauthorized access."}, 401
    student_profile = StudentProfile.query.filter_by(id=student_id).first()
    if not student_profile or not student_profile.resume_file_path:
        return {"type":"error", "message":"Resume not found."}, 404
    return send_from_directory(app.config["UPLOAD_FOLDER"], student_profile.resume_file_path, as_attachment=True)


@app.route("/student/profile/photo/<int:student_id>/<path:filename>", methods=["GET"])
def student_profile_photo(student_id, filename):
    if "user_id" not in session:
        return {"type":"error", "message":"Unauthorized access."}, 401
    student_profile = StudentProfile.query.filter_by(id=student_id).first()
    if not student_profile or filename != student_profile.profile_photo_path:
        return {"type":"error", "message":"Profile photo not found."}, 404
    return send_from_directory(app.config["UPLOAD_FOLDER"], filename)
    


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
            "address": company_profile.address,
            "approvalStatus": company_profile.approval_status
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


@app.route("/student/dashboard", methods=["GET", "POST", "DELETE"])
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
        applied_drive_ids = set()
        for application in applications:
            drive = db.session.get(PlacementDrive, application.drive_id)
            if not drive:
                continue
            applied_drive_ids.add(drive.id)
            application_data = {
                "id": application.id,
                "driveId": drive.id,
                "companyName": drive.company.company_name,
                "jobTitle": drive.job_title,
                "status": application.status,
                "appliedAt": isoformat_or_none(application.application_date),
                "interviewAt": isoformat_or_none(application.interview_at),
                "interviewNotes": application.interview_notes,
            }
            applications_data.append(application_data)
        
        drives = PlacementDrive.query.filter_by(status="Approved").all()
        drives_data = []
        for drive in drives:
            eligibility = drive_eligibility(student_profile, drive)
            already_applied = drive.id in applied_drive_ids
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
                "applicationDeadline": isoformat_or_none(drive.application_deadline),
                "status": drive.status,
                "eligibility": eligibility,
                "isEligible": eligibility["isEligible"],
                "eligibilityReasons": eligibility["reasons"],
                "alreadyApplied": already_applied,
                "canApply": eligibility["isEligible"] and not already_applied
            }
            drives_data.append(drive_data)
        student_data = {
            "firstName": student_profile.first_name,
            "lastName": student_profile.last_name,
            "branch": student_profile.branch,
            "cgpa": student_profile.cgpa,
            "graduationYear": student_graduation_year(student_profile),
            "course": student_profile.course
        }
        return jsonify({"type":"success", "message":"Student dashboard data retrieved.", "student": student_data, "applications": applications_data, "drives": drives_data}), 200

    elif request.method == "POST":
        data = request.get_json()
        drive_id = data.get("driveId")
        drive = db.session.get(PlacementDrive, drive_id)
        if not drive:
            return {"type":"error", "message":"Placement drive not found."}, 404
        existing_application = Application.query.filter_by(student_id=student_profile.id, drive_id=drive.id).first()
        if existing_application:
            return {"type":"error", "message":"You have already applied to this drive."}, 409
        eligibility = drive_eligibility(student_profile, drive)
        if not eligibility["isEligible"]:
            return {"type":"error", "message":"You are not eligible for this drive.", "reasons": eligibility["reasons"]}, 403
        application = Application(student_id=student_profile.id, drive_id=drive.id)
        db.session.add(application)
        db.session.commit()
        return {"type":"success", "message":"Application submitted successfully."}, 200

    elif request.method == "DELETE":
        data = request.get_json()
        application_id = data.get("applicationId")
        application = Application.query.filter_by(id=application_id, student_id=student_profile.id).first()
        if not application:
            return {"type":"error", "message":"Application not found."}, 404
        db.session.delete(application)
        db.session.commit()
        return {"type":"success", "message":"Application withdrawn successfully."}, 200


@app.route("/company/dashboard", methods=["GET"])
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
            shortlisted_count = Application.query.filter_by(drive_id=drive.id, status="Shortlisted").count()
            drive_data = {
                "id": drive.id,
                "title": drive.job_title,
                "description": drive.job_description,
                "locations": drive.locations,
                "job_type": drive.job_type,
                "ctc": drive.ctc,
                "application_deadline": drive.application_deadline.isoformat(),
                "status": drive.status,
                "eligible_branches": drive.eligible_branches,
                "min_cgpa": drive.min_cgpa,
                "eligible_year": drive.eligible_year,
                "created_at": drive.created_at.isoformat(),
                "applications": len(drive.applications),
                "shortlistedApplications": shortlisted_count,
            }
            drives_data.append(drive_data)
        company_data = {
            "companyName": company_profile.company_name,
            "approvalStatus": company_profile.approval_status
        }
        return {"type":"success", "message":"Company dashboard data retrieved.", "company": company_data, "drives": drives_data}, 200
    


@app.route("/company/create-drive", methods=["POST", "PATCH"])
def company_create_drive():
    if "user_id" not in session or session.get("role") != "company":
        return {"type":"error", "message":"Unauthorized access."}, 401
    user_id = session["user_id"]
    company_profile = CompanyProfile.query.filter_by(user_id=user_id).first()
    if not company_profile:
        return {"type":"error", "message":"Company profile not found."}, 404
    if company_profile.approval_status != "Approved":
        return {"type":"error", "message":"Company profile is not approved yet."}, 403

    if request.method == "POST":
        try:
            data = request.get_json()
            job_title = data.get("jobTitle")
            job_description = data.get("jobDescription")
            eligible_branches = data.get("eligibleBranches")
            min_cgpa = data.get("minimumCgpa")
            eligible_year = data.get("targetGraduationYear")
            locations = data.get("locations")
            job_type = data.get("jobType")
            ctc = data.get("ctc")
            application_deadline = datetime.strptime(data.get("applicationDeadline"), "%Y-%m-%dT%H:%M")
            status = data.get("status", "Pending")
            new_drive = PlacementDrive(company_id=company_profile.id, job_title=job_title, job_description=job_description, eligible_branches=eligible_branches, min_cgpa=min_cgpa, eligible_year=eligible_year, locations=locations, job_type=job_type, application_deadline=application_deadline, status=status, ctc=ctc)
            db.session.add(new_drive)
            db.session.commit()
            return {"type":"success", "message":"Placement drive created successfully."}, 200
        except Exception as e:
            traceback.print_exc()
            print(e)
            return {"Error":"Error"}, 400 


@app.route("/company/review-drive/<int:drive_id>", methods=["GET", "POST", "PATCH"])
def company_review_drive(drive_id):
    if "user_id" not in session or session.get("role") != "company":
        return {"type":"error", "message":"Unauthorized access."}, 401
    user_id = session["user_id"]
    company_profile = CompanyProfile.query.filter_by(user_id=user_id).first()
    if not company_profile:
        return {"type":"error", "message":"Company profile not found."}, 404

    drive = PlacementDrive.query.filter_by(id=drive_id, company_id=company_profile.id).first()
    if not drive:
        return {"type":"error", "message":"Placement drive not found."}, 404
    if request.method in ["POST", "PATCH"]:
        data = request.get_json()
        action = data.get("action", "update-status")
        application_id = data.get("applicationId")
        application = Application.query.filter_by(id=application_id, drive_id=drive.id).first()
        if not application:
            return {"type":"error", "message":"Application not found."}, 404
        if action == "schedule-interview":
            interview_at = parse_datetime(data.get("interviewAt"))
            if not interview_at:
                return {"type":"error", "message":"Interview date and time are required."}, 400
            application.interview_at = interview_at
            application.interview_notes = data.get("interviewNotes", "")
            if application.status == "Applied":
                application.status = "Shortlisted"
            db.session.commit()
            return {"type":"success", "message":"Interview scheduled successfully."}, 200

        status = data.get("status")
        allowed_status = ["Applied", "Shortlisted", "Selected", "Rejected"]
        if status not in allowed_status:
            return {"type":"error", "message":"Invalid application status."}, 400
        application.status = status
        db.session.commit()
        return {"type":"success", "message":"Application status updated successfully."}, 200

    applications = Application.query.filter_by(drive_id=drive.id).all()
    applications_data = []
    for application in applications:
        student = db.session.get(StudentProfile, application.student_id)
        user = db.session.get(User, student.user_id)
        student_data = {
            "id": student.id,
            "userId": student.user_id,
            "firstName": student.first_name,
            "lastName": student.last_name,
            "phone": student.phone,
            "dob": student.date_of_birth.isoformat() if student.date_of_birth else None,
            "bio": student.bio,
            "gender": student.gender,
            "resume": student.resume_file_path,
            "profilePhoto": student.profile_photo_path,
            "address": student.address,
            "email": user.email,
            "isActive": user.is_active,
            "createdAt": isoformat_or_none(user.created_at),
            "branch": student.branch,
            "year": student_graduation_year(student),
            "cgpa": student.cgpa,
            "course": student.course,
            "graduationYear": student.graduation_year.isoformat() if student.graduation_year else None,
            "interviewAt": isoformat_or_none(application.interview_at),
            "interviewNotes": application.interview_notes,
        }

        application_data = {
            "id": application.id,
            "student": student_data,
            "status": application.status,
            "appliedAt": isoformat_or_none(application.application_date)
        }
        applications_data.append(application_data)
    drive_data = {
        "id": drive.id,
        "title": drive.job_title,
        "description": drive.job_description,
        "locations": drive.locations,
        "job_type": drive.job_type,
        "ctc": drive.ctc,
        "application_deadline": drive.application_deadline.isoformat(),
        "status": drive.status,
        "eligible_branches": drive.eligible_branches,
        "min_cgpa": drive.min_cgpa,
        "eligible_year": drive.eligible_year,
        "created_at": drive.created_at.isoformat(),
        "applications": applications_data,
    }

    return {"type":"success", "message":"Placement drive data retrieved.", "drive": drive_data}, 200



@app.route("/admin/jobs/daily-reminders", methods=["POST"])
def admin_daily_reminders():
    if "user_id" not in session or session.get("role") != "admin":
        return {"type":"error", "message":"Unauthorized access."}, 401
    task = send_daily_reminders.delay()
    return {"type":"success", "message":"Daily reminder job started.", "taskId": task.id}, 200


@app.route("/admin/jobs/monthly-report", methods=["GET","POST"])
def admin_monthly_report_job():
    if "user_id" not in session or session.get("role") != "admin":
        return {"type":"error", "message":"Unauthorized access."}, 401
    if request.method == "GET":
        reports = AdminReport.query.all()
        reports_data = []
        for report in reports:
            reports_data.append({
                "id": report.id,
                "month": report.month,
                "year": report.year,
                "generatedAt": report.generated_at,
                "status": report.status,
                "summary": report.summary
            })
        return {"type":"success", "message":"All reports fetched.", "reports": reports_data}, 200
    
    if request.method == "POST":
        data = request.get_json()
        month = data.get("month")
        year = data.get("year")
        if not month or not year:
            return {"type":"error", "message":"Month and year are required."}, 400
        task = create_monthly_report.delay(month=month, year=year)
        return {"type":"success", "message":"Monthly report job started.", "taskId": task.id}, 200


@app.route("/admin/jobs/monthly-report/<int:id>", methods=["GET"])
def admin_monthly_report_detail(id):
    if "user_id" not in session or session.get("role") != "admin":
        return {"type":"error", "message":"Unauthorized access."}, 401

    report = db.session.get(AdminReport, id)
    report_data = {
            "id": report.id,
            "month": report.month,
            "year": report.year,
            "generatedAt": report.generated_at,
            "status": report.status,
            "summary": report.summary
        }
    return {"type":"success", "message":"All reports fetched.", "reports": report_data}, 200
    
@app.route("/admin/jobs/monthly-report/send_mail", methods=["POST"])
def admin_monthly_report_send_mail():
    if "user_id" not in session or session.get("role") != "admin":
        return {"type":"error", "message":"Unauthorized access."}, 401
    data = request.get_json()
    month = data.get("month")
    year = data.get("year")
    task = send_monthly_report.delay(month=month, year=year)
    return {"type":"success", "message":"Monthly report email job started.", "taskId": task.id}, 200


@app.route("/api/student/export-applications", methods=["POST"])
def trigger_export_applications():
    if "user_id" not in session or session.get("role") != "student":
        return {"type":"error", "message":"Unauthorized access."}, 401
    student_id = session.get("user_id")
    student = StudentProfile.query.filter_by(user_id=student_id).first()
    student_email = student.user.email
    if not student_id or not student_email:
        return {"type": "error", "message": "Unauthorized"}, 401

    send_student_applications.delay(student_id, student_email)
    
    return {
        "type": "success", 
        "message": "Export started! You will receive an email with your file shortly."
    }, 200

@app.route("/api/company/drives/<int:drive_id>/export", methods=["POST"])
def trigger_drive_export(drive_id):
    if "user_id" not in session or session.get("role") != "company":
        return {"type":"error", "message":"Unauthorized access."}, 401
    user_id = session.get("user_id")
    company = CompanyProfile.query.filter_by(user_id=user_id).first()
    company_email = company.user.email
    if not user_id or not company_email:
        return {"type": "error", "message": "Unauthorized. Please log in."}, 401
        
    send_drive_applications.delay(drive_id, company_email)
    
    return {
        "type": "success", 
        "message": "Export started! We will email you the CSV file shortly."
    }, 200

@app.route("/admin/jobs/<job_id>", methods=["GET"])
def admin_job_status(job_id):
    if "user_id" not in session or session.get("role") != "admin":
        return {"type":"error", "message":"Unauthorized access."}, 401
    task_result = AsyncResult(job_id)
    
    return {
        "type": "success", 
        "job": {
            "jobId": job_id,
            "status": task_result.state,
            "payload": task_result.result if task_result.ready() else None
        }
    }, 200



@app.route("/company/review-drive/<int:drive_id>/resume/<int:application_id>", methods=["GET"])
def company_applicant_resume(drive_id, application_id):
    if "user_id" not in session or session.get("role") != "company":
        return {"type":"error", "message":"Unauthorized access."}, 401
    user_id = session["user_id"]
    company_profile = CompanyProfile.query.filter_by(user_id=user_id).first()
    if not company_profile:
        return {"type":"error", "message":"Company profile not found."}, 404
    drive = PlacementDrive.query.filter_by(id=drive_id, company_id=company_profile.id).first()
    if not drive:
        return {"type":"error", "message":"Placement drive not found."}, 404
    application = Application.query.filter_by(id=application_id, drive_id=drive.id).first()
    if not application:
        return {"type":"error", "message":"Application not found."}, 404
    student = db.session.get(StudentProfile, application.student_id)
    if not student or not student.resume_file_path:
        return {"type":"error", "message":"Resume not found."}, 404
    return send_from_directory(app.config["UPLOAD_FOLDER"], student.resume_file_path, as_attachment=True)


@app.route("/admin/students", methods=["GET","POST","PATCH","DELETE"])
def admin_students():
    if "user_id" not in session or session.get("role") != "admin":
        return {"type":"error", "message":"Unauthorized access."}, 401
    if request.method == "GET":
        students = StudentProfile.query.all()
        students_data = []
        for student in students:
            user = db.session.get(User,student.user_id)
            student_data = {
                "id": student.id,
                "userId": student.user_id,
                "firstName": student.first_name,
                "lastName": student.last_name,
                "phone": student.phone,
                "dob": student.date_of_birth.isoformat() if student.date_of_birth else None,
                "bio": student.bio,
                "gender": student.gender,
                "resume": student.resume_file_path,
                "profilePhoto": student.profile_photo_path,
                "address": student.address,
                "email": user.email,
                "isActive": user.is_active,
                "createdAt": isoformat_or_none(user.created_at),
                "branch": student.branch,
                "year": student_graduation_year(student),
                "cgpa": student.cgpa,
                "course": student.course,
                "graduationYear": student.graduation_year.isoformat() if student.graduation_year else None,
            }
            students_data.append(student_data)
        return {"type":"success", "message":"Student data retrieved.", "students": students_data}, 200
    data = request.get_json() or {}
    if request.method == "POST":
        email = data.get("email")
        password = data.get("password")
        role = 'student'
        first_name = data.get("firstName")
        last_name = data.get("lastName")
        phone = data.get("phone")
        date_of_birth = parse_date(data.get("dob"))
        bio = data.get("bio")
        gender = data.get("gender")
        resume_file_path = data.get("resume")
        profile_photo_path = data.get("profilePhoto")
        branch = data.get("branch")
        cgpa = data.get("cgpa")
        course = data.get("course")
        graduation_year = parse_date(data.get("graduationYear"))
        address = data.get("address")
        user = User.query.filter(User.email == email).first()
        if user:
            return {"type":"error", "message":"User Already Exists."}, 200
        new_user = User(email=email, password=password, role=role)
        db.session.add(new_user)
        db.session.commit()
        new_student = StudentProfile(user_id=new_user.id, first_name=first_name, last_name=last_name, phone=phone, date_of_birth=date_of_birth, bio=bio, gender=gender, resume_file_path=resume_file_path, profile_photo_path=profile_photo_path, branch=branch, cgpa=cgpa, course=course, graduation_year=graduation_year, address=address)
        db.session.add(new_student)
        db.session.commit()
        return {"type":"success", "message":"Student created successfully."}, 200
    student = StudentProfile.query.get(data.get("id"))
    if not student:
        return {"type":"error", "message":"Student profile not found."}, 404
    if request.method == "PATCH":
        user = User.query.get(student.user_id)
        if data.get("email") and user:
            user.email = data.get("email")
        if "isActive" in data and user:
            user.is_active = bool(data.get("isActive"))
        student.first_name = data.get("firstName", student.first_name)
        student.last_name = data.get("lastName", student.last_name)
        student.phone = data.get("phone", student.phone)
        student.date_of_birth = parse_date(data.get("dob")) or student.date_of_birth
        student.bio = data.get("bio", student.bio)
        student.gender = data.get("gender", student.gender)
        student.resume_file_path = data.get("resume", student.resume_file_path)
        student.profile_photo_path = data.get("profilePhoto", student.profile_photo_path)
        student.branch = data.get("branch", student.branch)
        student.cgpa = data.get("cgpa", student.cgpa)
        student.course = data.get("course", student.course)
        student.graduation_year = parse_date(data.get("graduationYear")) or student.graduation_year
        student.address = data.get("address", student.address)
        db.session.commit()
        return {"type":"success", "message":"Student updated successfully."}, 200
    if request.method == "DELETE":
        user = User.query.get(student.user_id)
        db.session.delete(user or student)
        db.session.commit()
        return {"type":"success", "message":"Student deleted successfully."}, 200


@app.route("/admin/companies", methods=["GET", "POST", "PATCH", "DELETE"])
def admin_companies():
    if "user_id" not in session or session.get("role") != "admin":
        return {"type":"error", "message":"Unauthorized access."}, 401
    if request.method == "GET":
        companies = CompanyProfile.query.all()
        companies_data = []
        for company in companies:
            user = db.session.get(User, company.user_id)
            company_data = {
                "id": company.id,
                "userId": company.user_id,
                "companyName": company.company_name,
                "email": user.email,
                "isActive": user.is_active,
                "createdAt": isoformat_or_none(user.created_at),
                "hrName": company.hr_name,
                "hrContact": company.hr_contact,
                "description": company.description,
                "website": company.website,
                "address": company.address,
                "approvalStatus": company.approval_status
            }
            companies_data.append(company_data)
        return {"type":"success", "message":"Company data retrieved.", "companies": companies_data}, 200
    data = request.get_json() or {}
    if request.method == "POST":
        company_name = data.get("companyName")
        company_email = data.get("email")
        company_password = data.get("password")
        hr_name = data.get("hrName")
        hr_contact = data.get("hrContact")
        description = data.get("description")
        website = data.get("website")
        address = data.get("address")
        approval_status = data.get("approvalStatus")
        role = 'company'
        user = User.query.filter(User.email==company_email).first()
        if user:
            return {"type":"error", "message":"User Already Exists."}, 200
        new_user = User(email=company_email, password=company_password, role=role)
        db.session.add(new_user)
        db.session.commit()
        new_company = CompanyProfile(user_id=new_user.id, company_name=company_name, hr_name=hr_name, hr_contact=hr_contact, description=description, website=website, address=address, approval_status=approval_status)
        db.session.add(new_company)
        db.session.commit()
        return {"type":"success", "message":"Company profile updated successfully."}, 200
    company = CompanyProfile.query.get(data.get("id"))
    if not company:
        return {"type":"error", "message":"Company profile not found."}, 404
    if request.method == "PATCH":
        user = User.query.get(company.user_id)
        if data.get("email") and user:
            user.email = data.get("email")
        if "isActive" in data and user:
            user.is_active = bool(data.get("isActive"))
        company.company_name = data.get("companyName", company.company_name)
        company.hr_name = data.get("hrName", company.hr_name)
        company.hr_contact = data.get("hrContact", company.hr_contact)
        company.description = data.get("description", company.description)
        company.website = data.get("website", company.website)
        company.address = data.get("address", company.address)
        company.approval_status = data.get("approvalStatus", company.approval_status)
        db.session.commit()
        return {"type":"success", "message":"Company updated successfully."}, 200
    if request.method == "DELETE":
        user = User.query.get(company.user_id)
        db.session.delete(user or company)
        db.session.commit()
        return {"type":"success", "message":"Company deleted successfully."}, 200


@app.route("/admin/drives", methods=["GET","POST","PATCH","DELETE"])
def admin_drives():
    if "user_id" not in session or session.get("role") != "admin":
        return {"type":"error", "message":"Unauthorized access."}, 401
    if request.method == "GET":
        drives = PlacementDrive.query.all()
        drives_data = []
        for drive in drives:
            company = db.session.get(CompanyProfile, drive.company_id)
            drive_data = {
                "id": drive.id,
                "companyId": drive.company_id,
                "companyName": company.company_name if company else None,
                "jobTitle": drive.job_title,
                "jobDescription": drive.job_description,
                "eligibleBranches": drive.eligible_branches,
                "minCgpa": drive.min_cgpa,
                "eligibleYear": drive.eligible_year,
                "locations": drive.locations,
                "jobType": drive.job_type,
                "ctc": drive.ctc,
                "applicationDeadline": isoformat_or_none(drive.application_deadline),
                "status": drive.status,
                "createdAt": isoformat_or_none(drive.created_at)
            }
            drives_data.append(drive_data)
        return {"type":"success", "message":"Placement drives data retrieved.", "drives": drives_data}, 200
    data = request.get_json() or {}
    if request.method == "POST":
        company_id = data.get("companyId")
        job_title = data.get("jobTitle")
        job_description = data.get("jobDescription")
        eligible_branches = data.get("eligibleBranches")
        min_cgpa = data.get("minCgpa")
        eligible_year = data.get("eligibleYear")
        locations = data.get("locations")
        job_type = data.get("jobType")
        ctc = data.get("ctc")
        application_deadline = parse_datetime(data.get("applicationDeadline"))
        status = data.get("status")
        new_drive = PlacementDrive(company_id=company_id, job_title=job_title, job_description=job_description, eligible_branches=eligible_branches, min_cgpa=min_cgpa, eligible_year=eligible_year, locations=locations, job_type=job_type, ctc=ctc, application_deadline=application_deadline, status=status)
        db.session.add(new_drive)
        db.session.commit()
        return {"type":"success", "message":"Placement drive created successfully."}, 200
    drive = PlacementDrive.query.get(data.get("id"))
    if not drive:
        return {"type":"error", "message":"Placement drive not found."}, 404
    if request.method == "PATCH":
        drive.job_title = data.get("jobTitle", drive.job_title)
        drive.job_description = data.get("jobDescription", drive.job_description)
        drive.eligible_branches = data.get("eligibleBranches", drive.eligible_branches)
        drive.min_cgpa = data.get("minCgpa", drive.min_cgpa)
        drive.eligible_year = data.get("eligibleYear", drive.eligible_year)
        drive.locations = data.get("locations", drive.locations)
        drive.job_type = data.get("jobType", drive.job_type)
        drive.ctc = data.get("ctc", drive.ctc)
        drive.application_deadline = parse_datetime(data.get("applicationDeadline")) or drive.application_deadline
        drive.status = data.get("status", drive.status)
        db.session.commit()
        return {"type":"success", "message":"Placement drive updated successfully."}, 200
    if request.method == "DELETE":
        db.session.delete(drive)
        db.session.commit()
        return {"type":"success", "message":"Placement drive deleted successfully."}, 200

@app.route("/admin/applications", methods=["GET","POST","PATCH","DELETE"])
def admin_applications():
    if "user_id" not in session or session.get("role") != "admin":
        return {"type":"error", "message":"Unauthorized access."}, 401
    if request.method == "GET":
        applications = Application.query.all()
        applications_data = []
        for application in applications:
            student = db.session.get(StudentProfile, application.student_id)
            drive = db.session.get(PlacementDrive, application.drive_id)
            company = drive.company if drive else None
            application_data = {
                "id": application.id,
                "studentName": f"{student.first_name} {student.last_name}" if student else None,
                "studentId": student.id if student else None,
                "driveId": drive.id if drive else None,
                "companyName": company.company_name if company else None,
                "jobTitle": drive.job_title if drive else None,
                "status": application.status,
                "appliedAt": isoformat_or_none(application.application_date)
            }
            applications_data.append(application_data)
        return {"type":"success", "message":"Applications data retrieved.", "applications": applications_data}, 200
    data = request.get_json() or {}
    if request.method == "POST":
        stuId = data.get("studentId")
        driveId = data.get("driveId")
        status = data.get("status")
        application = Application.query.filter(Application.student_id == stuId, Application.drive_id == driveId).first()
        if application:
            application.status = status
            db.session.commit()
            return {"type":"success", "message":"Application already exists. Application updated successfully."}, 200
        else:
            new_application = Application(student_id=stuId, drive_id=driveId, status=status)
            db.session.add(new_application)
            db.session.commit()
            return {"type":"success", "message":"Application created successfully."}, 200

    application = Application.query.get(data.get("id"))
    if not application:
        return {"type":"error", "message":"Application not found."}, 404
    if request.method == "PATCH":
        application.status = data.get("status", application.status)
        db.session.commit()
        return {"type":"success", "message":"Application updated successfully."}, 200
    if request.method == "DELETE":
        db.session.delete(application)
        db.session.commit()
        return {"type":"success", "message":"Application deleted successfully."}, 200



if __name__ == "__main__":
    app.run(debug=True)
