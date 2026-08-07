from celery import shared_task
from helpers import create_monthly_report as cmr
from helpers import send_daily_reminders as sdr
from helpers import send_monthly_report as smr


@shared_task(name="send_daily_reminders")
def send_daily_reminders():
    sdr()
    return {"message": "All daily reminders sent successfully"}

@shared_task(name="send_monthly_report")
def send_monthly_report():
    smr()
    return {"message": "Monthly report generated", "file_url": "/reports/october.pdf"}

@shared_task(name="create_monthly_report")
def create_monthly_report():
    res = cmr()
    print(res)
    return {"message": "Monthly report generated", "file_url": "/reports/october.pdf"}
