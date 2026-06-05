import os
import django
import sys

sys.path.append(r'c:\game')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'game.settings')
django.setup()

from home.models import DailyTask

def check_all_dailies():
    print("All Dailies in DB:")
    for d in DailyTask.objects.all():
        print(f"ID: {d.id} | UserID: {d.user_id} | Text: {d.text}")

if __name__ == "__main__":
    check_all_dailies()
