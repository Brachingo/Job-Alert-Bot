# Send email alerts

import smtplib
from email.mime.text import MIMEText
from dotenv import load_dotenv
import os

load_dotenv()

def send_email(new_jobs):
    sender = os.getenv("EMAIL_SENDER")
    receiver = os.getenv("EMAIL_RECEIVER")
    password = os.getenv("EMAIL_PASSWORD")

    body = "\n".join([f"{j['title']} - {j['link']}" for j in new_jobs])
    msg = MIMEText(body)
    msg["Subject"] = f"New Job Updates ({len(new_jobs)})"
    msg["From"] = sender
    msg["To"] = receiver

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(sender, password)
        server.send_message(msg)

    print(f"📨 Email sent to {receiver} with {len(new_jobs)} new jobs.")
