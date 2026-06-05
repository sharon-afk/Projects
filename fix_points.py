import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'game.settings')
django.setup()

from home.models import DailyTask, ToDoTask, Habit

def fix_points():
    print("Standardizing points to 10 XP for all tasks...")
    
    # 1. Update Habits
    h_count = Habit.objects.all().update(points=10)
    print(f"Updated {h_count} Habits.")
    
    # 2. Update Dailies
    d_count = DailyTask.objects.all().update(points=10)
    print(f"Updated {d_count} Dailies.")
    
    # 3. Update To-Dos
    t_count = ToDoTask.objects.all().update(points=10)
    print(f"Updated {t_count} To-Dos.")
    
    print("Done!")

if __name__ == "__main__":
    fix_points()
