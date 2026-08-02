from flask import Flask, request, redirect, url_for, session, Response
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

def create_app():
    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///site.db'
    db.init_app(app)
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
    
    return "Login Page"

@app.route("/admin")
def admin():
    return "Hello Admin"



@app.route("/register", methods=["POST"])
def register():
    return "Register Here!"

    

@app.route("/submit", methods=["GET", "POST"])
def submit():
    if request.method == "POST":
        return "You Sent Data!"
    return "You Are Viewing The Form."
    
