from app import app, db

def init_database():
    with app.app_context():
        print("Connecting to the database...")
        try:
            from models import User, StudentProfile, CompanyProfile, PlacementDrive, Application
            db.create_all()
            print("Successfully created all database tables!")
            
        except Exception as e:
            print(f"Error creating database tables: {e}")

if __name__ == "__main__":
    init_database()