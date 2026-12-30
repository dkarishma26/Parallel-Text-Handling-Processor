import smtplib
from email.message import EmailMessage
import os
from dotenv import load_dotenv
load_dotenv()


def send_email(receiver, summary):
    sender = os.getenv("EMAIL_ADDRESS")
    password = os.getenv("EMAIL_PASSWORD")

    if not sender or not password:
        return "Email configuration is missing."

    message = EmailMessage()

    message["Subject"] = "Text Processing Summary"
    message["From"] = sender
    message["To"] = receiver
    message.set_content(summary)

    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(sender, password)
        server.send_message(message)
        server.quit()
        return "Email sent successfully."

    except Exception as e:
        return "Email sending failed: " + str(e)
