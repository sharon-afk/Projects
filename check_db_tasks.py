import os
import django
import sys

sys.path.append(r'c:\game')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'game.settings')
django.setup()

from home.models import UserRegister, DailyTask, ToDoTask, Habit, Reward

def check_db():
    print("Checking Database Tasks...")
    for user in UserRegister.objects.all():
        print(f"\nUser: {user.Name} (ID: {user.user_id})")
        
        dailies = DailyTask.objects.filter(user=user)
        print(f"  Dailies ({dailies.count()}):")
        for d in dailies:
            print(f"    - {d.text}")
            
        todos = ToDoTask.objects.filter(user=user)
        print(f"  To-Dos ({todos.count()}):")
        for t in todos:
            print(f"    - {t.text}")
            
        rewards = Reward.objects.filter(user=user)
        print(f"  Rewards ({rewards.count()}):")
        for r in rewards:
            print(f"    - {r.text}")

if __name__ == "__main__":
    check_db()
