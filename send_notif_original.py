    # Import the built-in smtplib module to handle sending emails
import smtplib

# Function to send an email alert with the given message
def send_email_alert(message,user_email):
    # Sender and receiver email addresses
    sender_email = "sahaniamrindersingh@gmail.com"  # Replace with your Gmail address
    # receiver_email = "sahaniamrindersingh@gmail.com"  # Can be the same or different email
    receiver_email = user_email
    # Gmail App Password (generate from Google account settings, not your Gmail password)
    password = "erft ejhf tvsf pkfb"  # Make sure to keep this secure

    # Connect to Gmail's SMTP server using TLS (port 587)
    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()  # Start Transport Layer Security encryption

    # Login to the Gmail SMTP server using credentials
    server.login(sender_email, password)

    # Send the email from sender to receiver with subject and message body
    server.sendmail(
        sender_email,
        receiver_email,
        f"Subject: Medical Store Alert\n\n{message}"
    )

    # Terminate the SMTP session
    server.quit()


