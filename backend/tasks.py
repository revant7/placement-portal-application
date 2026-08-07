from celery import shared_task
from .helpers import send_daily_reminders as sdr, send_monthly_report as smr


@shared_task(name="send_daily_reminders")
def send_daily_reminders():
    sdr()
    return {"message": "All daily reminders sent successfully"}

@shared_task(name="send_monthly_report")
def send_monthly_report():
    smr()
    return {"message": "Monthly report generated", "file_url": "/reports/october.pdf"}