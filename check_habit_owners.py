import os
import django
import sys

# Add project root to path
sys.path.append(r'c:\game')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'game.settings')
django.setup()

from home.models import Habit, UserRegister

def check_habits():
    print("Checking All Habits:")
    all_habits = Habit.objects.all()
    for h in all_habits:
        user_name = h.user.Name if h.user else "GLOBAL"
        print(f"ID: {h.id}, Name: {h.name}, Owner: {user_name}")

if __name__ == "__main__":
    check_habits()
