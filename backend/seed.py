from datetime import date, datetime, timedelta

from app import app, db
from models import Application, CompanyProfile, PlacementDrive, StudentProfile, User


def seed_database():
    with app.app_context():
        # db.drop_all()
        db.create_all()

        print("Creating Admin...")
        admin = User(email='admin@gmail.com', password='password123', role='admin')
        db.session.add(admin)

        print("Creating Companies...")
        companies = []
        for i in range(1, 6):
            user = User(email=f'company{i}@gmail.com', password='password123', role='company')
            db.session.add(user)
            db.session.flush()
            
            profile = CompanyProfile(
                user_id=user.id,
                company_name=f'Company {i} Solutions',
                hr_name=f'HR Manager {i}',
                hr_contact=f'987654321{i}'[:10],
                description=f'This is a leading tech company known as Company {i}.',
                website=f'https://company{i}.com',
                address=f'Tech Park, Building {i}, Cyber City',
                approval_status='Approved'
            )
            db.session.add(profile)
            companies.append(profile)

        print("Creating Students...")
        students = []
        for i in range(1, 6):
            user = User(email=f'student{i}@gmail.com', password='password123', role='student')
            db.session.add(user)
            db.session.flush()
            
            profile = StudentProfile(
                user_id=user.id,
                first_name='Student',
                last_name=str(i),
                phone=f'998877665{i}'[:10],
                date_of_birth=date(2000 + i, 1, 15),
                bio=f'Enthusiastic computer science student number {i}.',
                course='B.Tech',
                branch='Computer Science',
                cgpa=7.0 + (i * 0.5),
                gender='Male' if i % 2 == 0 else 'Female',
                graduation_year=date(2025, 6, 1),
                address=f'Hostel Block {i}, University Campus'
            )
            db.session.add(profile)
            students.append(profile)

        print("Creating Placement Drives...")
        drives = []
        for i in range(1, 6):
            drive = PlacementDrive(
                company_id=companies[i-1].id,
                job_title=f'Software Engineer {i}',
                job_description=f'Looking for talented developers to join Company {i}.',
                eligible_branches='Computer Science, Information Technology',
                min_cgpa=7.0 + (i * 0.2),
                eligible_year=2025,
                locations='Remote, City Center',
                job_type='Full-Time',
                ctc=8.0 + i, 
                application_deadline=datetime.utcnow() + timedelta(days=15 + i),
                status='Approved'
            )
            db.session.add(drive)
            drives.append(drive)
            
            if i == 1:
                extra_drive = PlacementDrive(
                    company_id=companies[0].id,
                    job_title='Data Analyst Intern',
                    job_description='6-month internship focused on data pipelines.',
                    eligible_branches='Computer Science, Data Science',
                    min_cgpa=7.5,
                    eligible_year=2025,
                    locations='On-Site',
                    job_type='Internship',
                    ctc=4.5,
                    application_deadline=datetime.utcnow() + timedelta(days=7),
                    status='Approved'
                )
                db.session.add(extra_drive)
                drives.append(extra_drive)

        db.session.flush()

        print("Creating Applications...")
        
        application_mappings = [
            (students[0], drives[0]), 
            (students[0], drives[1]), 
            (students[0], drives[2]), 
            (students[1], drives[0]), 
            (students[1], drives[3]), 
            (students[2], drives[4]), 
            (students[3], drives[1]), 
            (students[4], drives[2]),
        ]
        
        for student, drive in application_mappings:
            app_entry = Application(
                student_id=student.id,
                drive_id=drive.id,
                status='Applied',
                application_date=datetime.utcnow() - timedelta(days=1)
            )
            db.session.add(app_entry)

        db.session.commit()
        print("Database seeded successfully! You can now log in to the demo accounts.")

if __name__ == '__main__':
    seed_database()