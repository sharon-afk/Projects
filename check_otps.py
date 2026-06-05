import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'game.settings')
django.setup()

from home.models import OTPVerification
from django.utils.timezone import now

def check_otps():
    print("Checking OTPVerification records...")
    otps = OTPVerification.objects.all().order_by('-created_at')
    for o in otps:
        print(f"Email: {o.email}, Code: {o.otp_code}, Created: {o.created_at}, Used: {o.is_used}")

if __name__ == "__main__":
    check_otps()
