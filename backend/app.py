from flask import Flask, request, redirect, url_for, session, Response, jsonify
from flask_cors import CORS
from models import db, User, StudentProfile, CompanyProfile, PlacementDrive, Application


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
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        if username == "admin" and password == "123":
            session["user"] = username
            return redirect(url_for("dashboard"))
        else:
            return Response("Invalid Credentials! Try Again.")
    return "Hello"
    

@app.route("/admin")
def admin():
    return "Hello Admin"



@app.route("/register", methods=["POST"])
def register():
    data = request.get_json()
    print(data)
    print("Hello")
    return "Register Here!"



@app.route("/submit", methods=["GET", "POST"])
def submit():
    if request.method == "POST":
        return "You Sent Data!"
    return "You Are Viewing The Form."
    

if __name__ == "__main__":
    app.run(debug=True)