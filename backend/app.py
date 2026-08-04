from flask import Flask, request, redirect, url_for, session, Response, jsonify
from flask_cors import CORS
from models import db, User, StudentProfile, CompanyProfile, PlacementDrive, Application
from utils import verify_api
import json


def create_app():
    app = Flask(__name__)

    app.secret_key = "qwertfxcvbnmfdefgnmjytedfbnkutrdvbhgfrtyhbdcvbnjuytr"
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///site.db'
    app.config['SECRET_KEY'] = 'your-secret-key'
    app.config['DEBUG'] = True

    db.init_app(app)
    CORS(
        app,
        supports_credentials=True,
        origins=["http://localhost:5173"]
    )

    with app.app_context():
        print("Connecting to the database...")
        try:
            db.create_all()
            print("Successfully created all database tables!")
            
        except Exception as e:
            print(f"Error creating database tables: {e}")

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
        print(session)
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
                fname = data.student.get("firstName")
                lname = data.student.get("lastName")
                phone = data.student.get("phoneNo")
                address = data.student.get("address")
                bio = data.student.get("bio")
                branch = data.student.get("branch")
                cgpa = data.student.get("cgpa")
                course = data.student.get("course")
                dateOfBirth = data.student.get("dateOfBirth")
                expectedGraduation = data.student.get("expectedGraduation")
                gender = data.student.get("gender")
                resume = request.files.get("resume")
                student = StudentProfile(user_id=user.id, first_name=fname, last_name=lname, bio=bio, cgpa=cgpa, phone=phone, branch=branch, graduation_year=expectedGraduation, gender=gender, address=address, course=course, date_of_birth=dateOfBirth, resume_file_path=resume.filename)
                db.session.add(student)
                db.session.commit()
                resume.save(f"uploads/{resume.filename}")
            elif role == "company":
                address = data.company.get("address")
                companyName = data.company.get("companyName")
                hrName = data.company.get("hrName")
                hrContact = data.company.get("hrContact")
                description = data.company.get("description")
                website = data.company.get("website")
                company = CompanyProfile(user_id=user.id, company_name=companyName, hr_name=hrName, hr_contact=hrContact, description=description, website=website)
                db.session.add(company)
                db.session.commit()

            return {"type":"success", "message":"User registered successfully. Please login."}, 200
        else:
            return {"type":"error", "message":"Email already registered. Please login."}, 200
        return {"type":"invalid", "message":"Invalid request."}, 400
    except Exception as e:
        return {"type":"invalid", "message":"Invalid request."}, 400


@app.route("/logout", methods=["POST"])
def logout():
    if not verify_api(request):
        return {"type":"invalid", "message":"Invalid request."}, 401
    session.clear()
    return {"type":"success", "message":"Logged out successfully."}, 200


@app.route('/check-login', methods=["GET"])
def check_login():
    print(session)
    if "user_id" in session:
        return { "loggedIn":True }, 200
    return { "loggedIn":False }, 401


@app.route("/admin")
def admin():
    return "Hello Admin"


if __name__ == "__main__":
    app.run(debug=True)