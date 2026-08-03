from flask import Flask, request, redirect, url_for, session, Response, jsonify
from flask_cors import CORS
from models import db, User, StudentProfile, CompanyProfile, PlacementDrive, Application
from utils import verify_api


def create_app():
    app = Flask(__name__)

    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///site.db'
    app.config['SECRET_KEY'] = 'your-secret-key'
    app.config['DEBUG'] = True

    db.init_app(app)
    CORS(app)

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
    print(data)
    email = data.get("email")
    password = data.get("password")
    try:
        user = User.query.filter_by(email=email,password=password).first()
        if not user:    
            return {"type":"fail", "message":"Invalid email or password."}, 401
        
        data = {'firstName': user.first_name,
                'lastName': user.last_name, 
                'email': user.email, 
                'phoneNo': user.phone, 
                'password': 'gfds', 
                'role': 'company'
                }
    except Exception as e:
        return {"type":"invalid", "message":"Invalid request."}, 400

    

@app.route("/admin")
def admin():
    return "Hello Admin"



@app.route("/register", methods=["POST"])
def register():
    if not verify_api(request):
        return {"type":"invalid", "message":"Invalid request."}, 401
    data = request.get_json()
    print(data)
    fname = data.get("firstName")
    lname = data.get("lastName")
    email = data.get("email")
    phone = data.get("phoneNo")
    password = data.get("password")
    role = data.get("role")
    try:
        user = User.query.filter_by(email=email).first()
        if not user:
            user = User(email=email, phone=phone, password=password, role=role)
            db.session.add(user)
            db.session.commit()
            if role == "student":
                student = StudentProfile(user_id=user.id, first_name=fname, last_name=lname, bio="", cgpa="", )
            return {"type":"success", "message":"User registered successfully. Please login."}, 200
        else:
            return {"type":"error", "message":"Email already registered. Please login."}, 200
        return {"type":"invalid", "message":"Invalid request."}, 400
    except Exception as e:
        return {"type":"invalid", "message":"Invalid request."}, 400



@app.route("/submit", methods=["GET", "POST"])
def submit():
    if request.method == "POST":
        return "You Sent Data!"
    return "You Are Viewing The Form."
    

if __name__ == "__main__":
    app.run(debug=True)