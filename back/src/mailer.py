"""Minimal SMTP sender. Without SMTP_HOST the message is not sent (logged without its content)."""
import logging
import os
import smtplib
from email.message import EmailMessage

logger = logging.getLogger("mailer")


def smtp_configured() -> bool:
    return bool(os.getenv("SMTP_HOST"))


def send_mail(to: str, subject: str, body: str) -> bool:
    if not smtp_configured():
        logger.warning("SMTP_HOST is not set: mail %r was not sent", subject)
        return False
    msg = EmailMessage()
    msg["From"] = os.getenv("SMTP_FROM", "MyLinks <no-reply@mylinks.fun>")
    msg["To"] = to
    msg["Subject"] = subject
    msg.set_content(body)
    try:
        with smtplib.SMTP(os.environ["SMTP_HOST"], int(os.getenv("SMTP_PORT", "587")), timeout=15) as smtp:
            smtp.starttls()
            if os.getenv("SMTP_USER"):
                smtp.login(os.environ["SMTP_USER"], os.getenv("SMTP_PASSWORD", ""))
            smtp.send_message(msg)
        return True
    except (OSError, smtplib.SMTPException):
        logger.exception("Could not send mail %r", subject)
        return False
