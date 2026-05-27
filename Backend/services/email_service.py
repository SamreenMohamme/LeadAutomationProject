import smtplib
from email.message import EmailMessage
import os


def send_email(receiver_email, pdf_path):

    sender_email = os.getenv("EMAIL_USER")
    app_password = os.getenv("EMAIL_PASS")

    if not sender_email or not app_password:
        raise Exception("Missing email credentials")

    msg = EmailMessage()

    msg["Subject"] = "Your Lead Audit Report"
    msg["From"] = sender_email
    msg["To"] = receiver_email

    msg.set_content(
        """
Hello,

Thank you for your interest.

Please find your personalized audit report attached.

Regards,
Lead Automation System
        """
    )

    with open(pdf_path, "rb") as f:
        file_data = f.read()

    msg.add_attachment(
        file_data,
        maintype="application",
        subtype="pdf",
        filename="lead_report.pdf"
    )

    try:

        with smtplib.SMTP_SSL(
            "smtp.gmail.com",
            465
        ) as smtp:

            smtp.login(
                sender_email,
                app_password
            )

            smtp.send_message(msg)

    except Exception as e:
        raise Exception(
            f"Email sending failed: {str(e)}"
        )