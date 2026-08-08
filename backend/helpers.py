import calendar
from datetime import datetime, timedelta, timezone

from flask import current_app
from mailer import send_email
from models import (
    AdminReport,
    Application,
    CompanyProfile,
    PlacementDrive,
    StudentProfile,
    User,
    db,
)
from utils import isoformat_or_none


def cmr(month, year):
    months = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
    if type(month) == str:
        month = months.index(month) + 1
    year = int(year)
    start_date = datetime(year, month, 1, 0, 0, 0)
    _, last_day = calendar.monthrange(year, month)
    end_date = datetime(year, month, last_day, 23, 59, 59)
    admin_report = AdminReport(month=month, year=year, status='Pending')
    db.session.add(admin_report)
    db.session.commit()
    report_id = admin_report.id
    total_drives = PlacementDrive.query.count()
    total_applications = Application.query.count()
    drives_this_month = PlacementDrive.query.filter(PlacementDrive.created_at >= start_date, PlacementDrive.created_at <= end_date).all()
    applications_this_month = Application.query.filter(Application.application_date >= start_date, Application.application_date <= end_date).all()
    selected_applications_this_month = Application.query.filter(Application.application_date >= start_date, Application.application_date <= end_date, Application.status.in_(["Selected", "Offered"])).all()
    shortlisted_applications_this_month = Application.query.filter(Application.application_date >= start_date, Application.application_date <= end_date, Application.status=="Shortlisted").all()
    active_companies = CompanyProfile.query.filter(CompanyProfile.approval_status=="Approved").count()
    active_students = StudentProfile.query.join(User, StudentProfile.user_id==User.id).filter(User.is_active==True).count()
    students_joined = StudentProfile.query.join(User, StudentProfile.user_id==User.id).filter(User.created_at >= start_date, User.created_at <= end_date).all()
    companies_joined = CompanyProfile.query.join(User, CompanyProfile.user_id==User.id).filter(User.created_at >= start_date, User.created_at <= end_date).all()
    summary = {
        "summary_metrics": {
            "total_drives": total_drives,
            "drives_this_month": len(drives_this_month),
            "total_applications": total_applications,
            "applications_this_month": len(applications_this_month),
            "total_selected_or_offered": len(selected_applications_this_month),
            "total_shortlisted": len(shortlisted_applications_this_month),
            "new_students_count": len(students_joined),
            "new_companies_count": len(companies_joined),
            "total_active_students": active_students, 
            "total_active_companies": active_companies, 
        },
        "all_applications": [
            {
                "id": app.id,
                "status": app.status,
                "application_date": app.application_date.isoformat() if app.application_date else None,
                "student_name": f"{app.student.first_name} {app.student.last_name or ''}".strip(),
                "job_title": app.drive.job_title,
                "company_name": app.drive.company.company_name
            } for app in applications_this_month
        ],
        "selected_or_offered_applications": [
            {
                "id": app.id,
                "status": app.status,
                "application_date": app.application_date.isoformat() if app.application_date else None,
                "student_id": app.student_id,
                "student_name": f"{app.student.first_name} {app.student.last_name or ''}".strip(),
                "job_title": app.drive.job_title,
                "company_name": app.drive.company.company_name,
                "ctc": app.drive.ctc
            } for app in selected_applications_this_month
        ],
        "shortlisted_applications": [
            {
                "id": app.id,
                "status": app.status,
                "application_date": app.application_date.isoformat() if app.application_date else None,
                "student_name": f"{app.student.first_name} {app.student.last_name or ''}".strip(),
                "job_title": app.drive.job_title,
                "company_name": app.drive.company.company_name,
                "interview_at": app.interview_at.isoformat() if app.interview_at else None
            } for app in shortlisted_applications_this_month
        ],
        "placement_drives": [
            {
                "id": drive.id,
                "job_title": drive.job_title,
                "company_name": drive.company.company_name,
                "job_type": drive.job_type,
                "ctc": drive.ctc
            } for drive in drives_this_month
        ],
        "new_students": [
            {
                "id": student.id,
                "first_name": student.first_name,
                "last_name": student.last_name,
                "course": student.course,
                "branch": student.branch
            } for student in students_joined
        ],
        "new_companies": [
            {
                "id": comp.id,
                "company_name": comp.company_name,
                "hr_name": comp.hr_name
            } for comp in companies_joined
        ]
    }

    html = f"""
    <html>
        <head><title>Monthly Activity Report</title></head>
        <body style="font-family: Arial, sans-serif; padding: 24px; color: #1f2937;">
            <h2>Placement Portal Monthly Activity Report</h2>
            <p>Generated on {datetime.now(timezone.utc).strftime('%d %b %Y, %H:%M UTC')}</p>
            
            <table border="1" cellpadding="10" cellspacing="0" style="border-collapse: collapse; width: 100%; max-width: 640px;">
                <tr style="background-color: #f3f4f6;"><th align="left">Metric</th><th align="left">Count</th></tr>
                <tr><td>Total Platform Drives</td><td>{total_drives}</td></tr>
                <tr><td>Drives This Month</td><td>{len(drives_this_month)}</td></tr>
                <tr><td>Total Platform Applications</td><td>{total_applications}</td></tr>
                <tr><td>Applications This Month</td><td>{len(applications_this_month)}</td></tr>
                <tr><td>Shortlisted This Month</td><td>{len(shortlisted_applications_this_month)}</td></tr>
                <tr><td>Selected/Offered This Month</td><td>{len(selected_applications_this_month)}</td></tr>
                <tr><td>New Students Joined</td><td>{len(students_joined)}</td></tr>
                <tr><td>New Companies Joined</td><td>{len(companies_joined)}</td></tr>
                <tr><td>Total Active Students</td><td>{active_students}</td></tr>
                <tr><td>Total Approved Companies</td><td>{active_companies}</td></tr>
            </table>
        </body>
    </html>
    """
    summary["html"] = html
    report_to_update = db.session.get(AdminReport, report_id)
    report_to_update.summary = summary
    report_to_update.status = 'Completed'
    report_to_update.generated_at = datetime.utcnow()
    db.session.commit()
    db.session.remove()

    return {
        "generatedAt": isoformat_or_none(datetime.now(timezone.utc)),
        "summary": summary,
        "html": html,
        "report_id": report_id,
    }

def create_monthly_report_email(month, year):
    report = cmr(month, year)
    html = report["html"]
    summary = report["summary"]
    text_body = f"""
        Placement Portal Monthly Activity Report
        Drives: {summary['placement_drives']}
        Approved Companies: {summary['new_companies']}
        Applications: {summary['all_applications']}
        Shortlisted: {summary['shortlisted_applications']}
        Selected: {summary['selected_or_offered_applications']}
    """
    return {
        "subject": "Placement Portal Monthly Activity Report",
        "html": html,
        "text": text_body,
        "summary": summary,
    }

def send_monthly_report(month=None, year=None):
    if month == None:
        month = datetime.now().month
    if year == None:
        year = datetime.now().year
    payload = create_monthly_report_email(month, year)
    admins = User.query.filter_by(role="admin").all()
    admin_emails = [user.email for user in admins if user.email]
    success, message = send_email(
    subject=payload["subject"], 
    html_body=payload["html"], 
    recipients=admin_emails, 
    text_body=payload.get("text"),
    flask_app=current_app  
    )
    out = {
        "mailSent": success,
        "message": message,
        "recipientCount": len(admin_emails),
    }
    return out

def create_daily_reminder():
    cutoff = datetime.utcnow() + timedelta(days=2)
    upcoming_drives = PlacementDrive.query.filter(
        PlacementDrive.status == "Approved",
        PlacementDrive.application_deadline.isnot(None),
        PlacementDrive.application_deadline <= cutoff,
    ).all()
    reminders = []
    for drive in upcoming_drives:
        reminders.append({
            "driveId": drive.id,
            "title": drive.job_title,
            "companyName": drive.company.company_name if drive.company else None,
            "deadline": isoformat_or_none(drive.application_deadline),
        })
    return {
        "generatedAt": isoformat_or_none(datetime.now(timezone.utc)),
        "reminders": reminders,
        "count": len(reminders),
    }

def create_daily_reminder_email():
    upcoming_drives = create_daily_reminder()["reminders"]
    if not upcoming_drives:
        return {
            "subject": "Placement Portal Reminder",
            "html": "<p>No approved placement drives are nearing deadline right now.</p>",
            "text": "No approved placement drives are nearing deadline right now.",
            "student_emails": [],
        }

    students = StudentProfile.query.join(User).all()
    student_emails = [student.user.email for student in students if student.user and student.user.email]
    rows = "".join(
        f"<tr><td>{item['title']}</td><td>{item['companyName']}</td><td>{item['deadline']}</td></tr>"
        for item in upcoming_drives
    )
    html = f"""
    <html>
        <body style="font-family: Arial, sans-serif; padding: 24px; color: #1f2937;">
            <h2>Placement Deadline Reminder</h2>
            <p>The following approved drives are approaching the application deadline:</p>
            <table border="1" cellpadding="10" cellspacing="0" style="border-collapse: collapse; width: 100%; max-width: 720px;">
                <tr><th align="left">Job Title</th><th align="left">Company</th><th align="left">Deadline</th></tr>
                {rows}
            </table>
        </body>
    </html>
    """
    text = "Approved drives approaching deadline:\n" + "\n".join(
        f"- {item['title']} at {item['companyName']} (deadline: {item['deadline']})"
        for item in upcoming_drives
    )
    return {
        "subject": "Placement Portal Deadline Reminder",
        "html": html,
        "text": text,
        "student_emails": student_emails,
    }

def send_daily_reminders():
    email_message = create_daily_reminder_email()
    success, message = send_email(
        email_message["subject"],
        email_message["html"],
        email_message.get("student_emails", []),
        email_message.get("text"),
        flask_app=current_app
    )
    return {
        "mailSent": success,
        "message": message,
        "recipientCount": len(email_message.get("student_emails", [])),
    }


