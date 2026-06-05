import os
import django
import sys

sys.path.append(r'c:\game')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'game.settings')
django.setup()

from home.models import Login, UserRegister

def check_logins():
    print("Checking Logins...")
    for l in Login.objects.all():
        try:
            u = UserRegister.objects.get(login=l)
            print(f"Login: {l.username} (ID: {l.login_id}) -> User: {u.Name}")
        except UserRegister.DoesNotExist:
            print(f"Login: {l.username} (ID: {l.login_id}) -> NO USER REGISTERED")

if __name__ == "__main__":
    check_logins()
