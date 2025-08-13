# src/send_email.py
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
from email.mime.text import MIMEText
import os
from dotenv import load_dotenv

load_dotenv()

SMTP_SERVER = os.getenv("SMTP_SERVER")  # ex : smtp.gmail.com
SMTP_PORT = int(os.getenv("SMTP_PORT", 587))
EMAIL_USER = os.getenv("EMAIL_USER")
EMAIL_PASS = os.getenv("EMAIL_PASS")

def send_email_with_pdf(to_email, subject, body, pdf_path):
    msg = MIMEMultipart()
    msg["From"] = EMAIL_USER
    msg["To"] = to_email
    msg["Subject"] = subject

    msg.attach(MIMEText(body, "plain"))

    # Pièce jointe
    with open(pdf_path, "rb") as attachment:
        part = MIMEBase("application", "octet-stream")
        part.set_payload(attachment.read())
    encoders.encode_base64(part)
    part.add_header("Content-Disposition", f"attachment; filename={os.path.basename(pdf_path)}")
    msg.attach(part)

    # Envoi
    with smtplib.SMTP_SSL(SMTP_SERVER, SMTP_PORT, local_hostname="localhost") as server:
        server.login(EMAIL_USER, EMAIL_PASS)
        server.send_message(msg)


    print(f"📧 Email envoyé à {to_email}")
