import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

class EmailAlert:
    def __init__(self, config):
        self.sender = config.get('sender_email', '')
        self.password = config.get('sender_password', '')
        self.recipient = config.get('recipient_email', '')
        self.smtp_server = config.get('smtp_server', 'smtp.office365.com')
        self.smtp_port = config.get('smtp_port', 587)

    def send(self, subject, body):
        if not self.sender or not self.password or not self.recipient:
            print("Alert skipped: sender_email, sender_password, or recipient_email not configured.")
            return False

        try:
            msg = MIMEMultipart()
            msg['From'] = self.sender
            msg['To'] = self.recipient
            msg['Subject'] = subject
            msg.attach(MIMEText(body, 'plain'))

            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls()
                server.login(self.sender, self.password)
                server.sendmail(self.sender, self.recipient, msg.as_string())

            print(f"Alert email sent to {self.recipient}")
            return True
        except Exception as e:
            print(f"Failed to send alert email: {e}")
            return False