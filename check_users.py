import os
import django
import sys

sys.path.append(r'c:\game')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'game.settings')
django.setup()

from home.models import UserRegister

print(f"Total Users: {UserRegister.objects.count()}")
for u in UserRegister.objects.all():
    print(f"ID: {u.user_id}, Name: {u.Name}, Email: {u.Email}")
