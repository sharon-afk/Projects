import os
import django
import time
from django.conf import settings

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'game.settings')
django.setup()

def verify_async_speed():
    from home.utils import send_otp_email
    print("Testing send_otp_email execution speed (Async)...")
    start_time = time.time()
    
    # We call send_otp_email which should now return almost immediately
    success, message = send_otp_email(settings.EMAIL_HOST_USER, "registration")
    
    end_time = time.time()
    duration = end_time - start_time
    
    print(f"Success: {success}")
    print(f"Message: {message}")
    print(f"Execution took: {duration:.4f} seconds")
    
    if duration < 1.0:
        print("VERIFICATION SUCCESS: Function returned in less than 1 second.")
    else:
        print("VERIFICATION FAILURE: Function took too long to return.")

if __name__ == "__main__":
    verify_async_speed()
