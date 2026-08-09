from celery import shared_task
from helpers import cmr, export_drive_applications, export_student_applications
from helpers import send_daily_reminders as sdr
from helpers import send_monthly_report as smr


@shared_task(name="send_daily_reminders")
def send_daily_reminders():
    sdr()
    return {"message": "All daily reminders sent successfully."}

@shared_task(name="send_monthly_report")
def send_monthly_report(month=None, year=None):
    smr(month,year)
    return {"message": "Monthly report sent on mail."}

@shared_task(name="create_monthly_report")
def create_monthly_report(month, year):
    res = cmr(month, year)
    return {"message": "Monthly report generated.", "report_id": res.report_id}

@shared_task(name="send_student_applications")
def send_student_applications(student_id, student_email):
    print(student_id, student_email)
    export_student_applications(student_id, student_email)
    return {"message": "CSV export task completed."}


@shared_task(name="send_drive_applications")
def send_drive_applications(drive_id, company_email):
    export_drive_applications(drive_id, company_email)
    return {"message": "CSV export task completed."}
