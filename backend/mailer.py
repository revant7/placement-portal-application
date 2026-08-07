import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText


def send_email(subject, html_body, recipients, text_body=None, flask_app=None):
    source = flask_app.config
    config = {
        "server": source.get("MAIL_SERVER"),
        "port": int(source.get("MAIL_PORT", 25)),
        "use_tls": bool(source.get("MAIL_USE_TLS")),
        "use_ssl": bool(source.get("MAIL_USE_SSL")),
        "username": source.get("MAIL_USERNAME"),
        "password": source.get("MAIL_PASSWORD"),
        "sender": source.get("MAIL_DEFAULT_SENDER"),
    }
    recipients = [recipient for recipient in recipients if recipient]
    if not recipients:
        return False, "No email recipients configured."
    if not config["server"] or not config["sender"]:
        return False, "Mail server or sender is not configured."

    message = MIMEMultipart("alternative")
    message["Subject"] = subject
    message["From"] = config["sender"]
    message["To"] = ", ".join(recipients)

    if text_body:
        message.attach(MIMEText(text_body, "plain"))
    message.attach(MIMEText(html_body, "html"))

    smtp_class = smtplib.SMTP_SSL if config["use_ssl"] else smtplib.SMTP
    with smtp_class(config["server"], config["port"], timeout=10) as smtp:
        if config["use_tls"] and not config["use_ssl"]:
            smtp.starttls()
        if config["username"]:
            smtp.login(config["username"], config["password"] or "")
        smtp.sendmail(config["sender"], recipients, message.as_string())
    return True, f"Email sent to {len(recipients)} recipient(s)."
