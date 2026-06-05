import os
import django

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'game.settings')
django.setup()

from home.utils import send_otp_email

def test_fallback():
    print("Testing OTP Fallback...")
    email = "test@example.com"
    purpose = "registration"
    
    # This should trigger the fallback because .env has invalid credentials
    success, message = send_otp_email(email, purpose)
    
    print(f"Success: {success}")
    print(f"Message: {message}")
    
    if success and "TERMINAL" in message:
        print("\nVERIFICATION PASSED: System successfully fell back to Console Backend.")
    else:
        print("\nVERIFICATION FAILED: Did not detect terminal fallback.")

if __name__ == "__main__":
    test_fallback()
