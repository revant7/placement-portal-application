from datetime import date, datetime, timedelta, timezone
import re
from werkzeug.utils import secure_filename
import os

def verify_api(request):
    return True

def save_student_file(file, student_id, upload_folder, suffix=None):
    if not file or not file.filename:
        return None

    filename = secure_filename(file.filename)
    name, extension = os.path.splitext(filename)
    saved_name = f"{name}_{student_id}{extension}" if suffix is None else f"{suffix}_{student_id}{extension}"
    os.makedirs(upload_folder, exist_ok=True)
    file.save(os.path.join(upload_folder, saved_name))
    return saved_name


def parse_date(value):
    if not value:
        return None
    if isinstance(value, date):
        return value
    return datetime.strptime(value[:10], "%Y-%m-%d").date()


def parse_datetime(value):
    if not value:
        return None
    if isinstance(value, datetime):
        return value
    return datetime.fromisoformat(value)


def normalize_text(value):
    return str(value or "").strip().lower()


def branch_matches(student_branch, eligible_branch):
    student_value = re.sub(r"[^a-z0-9]", "", normalize_text(student_branch))
    eligible_value = re.sub(r"[^a-z0-9]", "", normalize_text(eligible_branch))
    return student_value == eligible_value or student_value in eligible_value or eligible_value in student_value


def student_graduation_year(student_profile):
    if not student_profile.graduation_year:
        return None
    return student_profile.graduation_year.year


def isoformat_or_none(value):
    return value.isoformat() if value else None

def drive_eligibility(student_profile, drive):
    reasons = []
    eligible_branches = [normalize_text(item) for item in str(drive.eligible_branches or "").split(",") if item.strip()]
    student_branch = normalize_text(student_profile.branch)
    accepts_all_branches = any(branch in ("all", "*", "any") for branch in eligible_branches)

    if eligible_branches and not accepts_all_branches and not any(branch_matches(student_branch, branch) for branch in eligible_branches):
        reasons.append("Branch not eligible")

    graduation_year = student_graduation_year(student_profile)
    if drive.eligible_year and graduation_year != int(drive.eligible_year):
        reasons.append("Graduation batch not eligible")

    if drive.min_cgpa is not None and float(student_profile.cgpa or 0) < float(drive.min_cgpa):
        reasons.append("CGPA below requirement")

    if drive.application_deadline and drive.application_deadline < datetime.utcnow():
        reasons.append("Application deadline closed")

    return {
        "isEligible": len(reasons) == 0,
        "reasons": reasons,
        "criteria": {
            "branches": drive.eligible_branches,
            "graduationYear": drive.eligible_year,
            "minCgpa": drive.min_cgpa,
            "deadline": isoformat_or_none(drive.application_deadline)
        }
    }

