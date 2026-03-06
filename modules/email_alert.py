
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

def send_email(receiver_email, risk_level):

    sender_email = "ishwarisabankar@gmail.com"
    app_password = "qwvw jscn rqtq yobr"

    subject = "⚠️ MedSafe AI Alert"
    
    body = f"""
Hello,

MedSafe AI detected a HIGH risk of medicine side effects.

Risk Level: {risk_level}

Please consult a doctor immediately if symptoms worsen.

Stay Safe,
MedSafe AI
"""

    msg = MIMEMultipart()
    msg["From"] = sender_email
    msg["To"] = receiver_email
    msg["Subject"] = subject

    msg.attach(MIMEText(body, "plain"))

    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(sender_email, app_password)

        server.sendmail(sender_email, receiver_email, msg.as_string())
        server.quit()

        print("Email sent successfully")

    except Exception as e:
        print("Email failed:", e)