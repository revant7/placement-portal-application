from datetime import datetime, timedelta, timezone

from celery import Celery
from mailer import send_email
from models import (
    Application,
    CompanyProfile,
    PlacementDrive,
    StudentProfile,
    User,
)
from utils import isoformat_or_none


def create_celery_app(flask_app):
    celery = Celery(flask_app.import_name,
                    broker="redis://localhost:6379/0",
                    backend="db+sqlite:///site.db"
                )
    celery.set_default()

    class ContextTask(celery.Task):
        def __call__(self, *args, **kwargs):
            with flask_app.app_context():
                return self.run(*args, **kwargs)

    celery.Task = ContextTask
    return celery

def create_monthly_report():
    total_drives = PlacementDrive.query.count()
    total_applications = Application.query.count()
    selected_applications = Application.query.filter(Application.status.in_(["Selected", "Offered"])).count()
    shortlisted_applications = Application.query.filter_by(status="Shortlisted").count()
    active_companies = CompanyProfile.query.filter_by(approval_status="Approved").count()
    html = f"""
    <html>
        <head><title>Monthly Activity Report</title></head>
        <body style="font-family: Arial, sans-serif; padding: 24px; color: #1f2937;">
            <h2>Placement Portal Monthly Activity Report</h2>
            <p>Generated on {datetime.now(timezone.utc).strftime('%d %b %Y, %H:%M UTC')}</p>
            <table border="1" cellpadding="10" cellspacing="0" style="border-collapse: collapse; width: 100%; max-width: 640px;">
                <tr><th align="left">Metric</th><th align="left">Count</th></tr>
                <tr><td>Total Drives</td><td>{total_drives}</td></tr>
                <tr><td>Approved Companies</td><td>{active_companies}</td></tr>
                <tr><td>Total Applications</td><td>{total_applications}</td></tr>
                <tr><td>Shortlisted</td><td>{shortlisted_applications}</td></tr>
                <tr><td>Selected</td><td>{selected_applications}</td></tr>
            </table>
        </body>
    </html>
    """
    return {
        "generatedAt": isoformat_or_none(datetime.now(timezone.utc)),
        "summary": {
            "drives": total_drives,
            "companies": active_companies,
            "applications": total_applications,
            "shortlisted": shortlisted_applications,
            "selected": selected_applications,
        },
        "html": html,
    }

def create_monthly_report_email():
    report = create_monthly_report()
    html = report["html"]
    summary = report["summary"]
    text_body = (
        "Placement Portal Monthly Activity Report\n"
        f"Drives: {summary['drives']}\n"
        f"Approved Companies: {summary['companies']}\n"
        f"Applications: {summary['applications']}\n"
        f"Shortlisted: {summary['shortlisted']}\n"
        f"Selected: {summary['selected']}"
    )
    return {
        "subject": "Placement Portal Monthly Activity Report",
        "html": html,
        "text": text_body,
        "summary": summary,
    }

def send_monthly_report():
    payload = create_monthly_report_email()
    admins = User.query.filter_by(role="admin").all()
    admin_emails = [user.email for user in admins if user.email]
    success, message = send_email(payload["subject"], payload["html"], admin_emails, payload.get("text"))
    return {
        "mailSent": success,
        "message": message,
        "recipientCount": len(admin_emails),
    }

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
    )
    return {
        "mailSent": success,
        "message": message,
        "recipientCount": len(email_message.get("student_emails", [])),
    }


