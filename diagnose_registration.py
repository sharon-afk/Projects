import os
import django
from django.conf import settings

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'game.settings')
django.setup()

from home.utils import send_otp_email

def diagnose_registration_email():
    test_email = "sharonsabu63@gmail.com"
    print(f"--- Diagnosing Registration Email for {test_email} ---")
    
    # Check current Backend
    print(f"Current Backend: {settings.EMAIL_BACKEND}")
    print(f"From Email: {settings.DEFAULT_FROM_EMAIL}")
    
    success, response = send_otp_email(test_email, 'registration', {'username': 'testuser'})
    
    print(f"Success Status: {success}")
    print(f"Utility Response: {response}")
    
    if settings.EMAIL_BACKEND == 'django.core.mail.backends.console.EmailBackend':
        print("\n!!! WARNING: The system is in CONSOLE mode. !!!")
        print("This means emails are ONLY printed to the terminal/console output.")
        print("Please check your terminal where you are running the server.")

if __name__ == "__main__":
    diagnose_registration_email()
