from datetime import datetime
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class User(db.Model):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), nullable=False) 
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    company_profile = db.relationship('CompanyProfile', backref='user', uselist=False, cascade="all, delete-orphan")
    student_profile = db.relationship('StudentProfile', backref='user', uselist=False, cascade="all, delete-orphan")

class CompanyProfile(db.Model):
    __tablename__ = 'company_profiles'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, unique=True)
    company_name = db.Column(db.String(150), nullable=False)
    hr_name = db.Column(db.String(100), nullable=False)
    hr_contact = db.Column(db.String(100), nullable=False)
    description = db.Column(db.String(1024), nullable=True)
    website = db.Column(db.String(200))
    address = db.Column(db.String(512), nullable=True)
    approval_status = db.Column(db.String(50), default='Pending') 
    drives = db.relationship('PlacementDrive', backref='company', lazy=True, cascade="all, delete-orphan")

class StudentProfile(db.Model):
    __tablename__ = 'student_profiles'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, unique=True)
    first_name = db.Column(db.String(26), nullable=False)
    last_name = db.Column(db.String(26), nullable=True)
    phone = db.Column(db.String(10), nullable=False, unique=True)
    date_of_birth = db.Column(db.Date, nullable=False)
    bio = db.Column(db.String(1024), nullable=True)
    course = db.Column(db.String(256), nullable=False)
    branch = db.Column(db.String(100), nullable=False)
    cgpa = db.Column(db.Float, nullable=False)
    gender = db.Column(db.String(26), nullable=False)
    graduation_year = db.Column(db.Date, nullable=False)
    resume_file_path = db.Column(db.String(255), nullable=True)
    profile_photo_path = db.Column(db.String(255), nullable=True)
    address = db.Column(db.String(512), nullable=True)

    applications = db.relationship('Application', backref='student', lazy=True, cascade="all, delete-orphan")

class PlacementDrive(db.Model):
    __tablename__ = 'placement_drives'
    
    id = db.Column(db.Integer, primary_key=True)
    company_id = db.Column(db.Integer, db.ForeignKey('company_profiles.id'), nullable=False)
    job_title = db.Column(db.String(150), nullable=False)
    job_description = db.Column(db.Text, nullable=False)
    
    eligible_branches = db.Column(db.String(200)) 
    min_cgpa = db.Column(db.Float, default=0.0)
    eligible_year = db.Column(db.Integer, nullable=False)
    locations = db.Column(db.String(200), nullable=False)
    job_type = db.Column(db.String(50), nullable=False)
    ctc = db.Column(db.Float, nullable=False)

    application_deadline = db.Column(db.DateTime, nullable=False)
    
    status = db.Column(db.String(50), default='Pending')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    applications = db.relationship('Application', backref='drive', lazy=True, cascade="all, delete-orphan")

class Application(db.Model):
    __tablename__ = 'applications'
    
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('student_profiles.id'), nullable=False)
    drive_id = db.Column(db.Integer, db.ForeignKey('placement_drives.id'), nullable=False)
    
    
    status = db.Column(db.String(50), default='Applied') 
    application_date = db.Column(db.DateTime, default=datetime.utcnow)
    interview_at = db.Column(db.DateTime, nullable=True)
    interview_notes = db.Column(db.String(512), nullable=True)

    __table_args__ = (
        db.UniqueConstraint('student_id', 'drive_id', name='unique_student_drive_application'),
    )

class AdminReport(db.Model):
    __tablename__ = 'reports'

    id = db.Column(db.Integer, primary_key=True)
    month = db.Column(db.Integer, db.CheckConstraint("month >= 1 AND month <= 12"), nullable=False)
    year = db.Column(db.Integer, db.CheckConstraint("year >= 2000 AND year <= 2100"), nullable=False)
    generated_at = db.Column(db.DateTime, default=datetime.utcnow)
    status = db.Column(db.String(50), default='Pending')
    summary = db.Column(db.JSON, default=dict)