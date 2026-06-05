import smtplib
import os
from dotenv import load_dotenv

def test_smtp():
    load_dotenv()
    host = "smtp.gmail.com"
    port = 587
    user = os.getenv("EMAIL_HOST_USER")
    password = os.getenv("EMAIL_HOST_PASSWORD")

    print(f"Testing SMTP connection to {host}:{port}")
    print(f"User: {user}")
    
    try:
        server = smtplib.SMTP(host, port)
        server.set_debuglevel(1)
        server.starttls()
        print("STARTTLS successful")
        server.login(user, password)
        print("Login successful!")
        server.quit()
    except Exception as e:
        print(f"\nSMTP Error: {e}")

if __name__ == "__main__":
    test_smtp()
