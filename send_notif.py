import smtplib
import os # Import the os module
from dotenv import load_dotenv

load_dotenv()

def send_email_alert(message, user_email):
    # Retrieve credentials from environment variables
    # If a variable is not found, get() returns None, which will cause a clear error later.
    sender_email = os.environ.get("SENDER_EMAIL")
    password = os.environ.get("EMAIL_PASSWORD") 

    receiver_email = user_email
    
    # Optional: Basic check to ensure variables are loaded
    if not sender_email or not password:
        raise ValueError("Email credentials not set in environment variables.")

    # ... rest of the code remains the same ...
    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()

    server.login(sender_email, password) # Use the variables

    server.sendmail(
        sender_email,
        receiver_email,
        f"Subject: Medical Store Alert\n\n{message}"
    )

    server.quit()