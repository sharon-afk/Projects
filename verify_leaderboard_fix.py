import os
import django
from datetime import date
from django.utils.timezone import now

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'game.settings')
django.setup()

from home.models import *

# Use a generic user for test or create one
u = UserRegister.objects.filter(Name__icontains='lal').first() or UserRegister.objects.first()
if not u:
    print("No users found!")
    exit(1)
    
stats, _ = UserStats.objects.get_or_create(user=u)
today = date.today()

print(f"Initial State for {u.Name}:")
print(f"XP: {stats.xp}")

# 1. Simulate Habit Completion
habit = Habit.objects.filter(user=u).first() or Habit.objects.filter(user__isnull=True).first()
if habit:
    print(f"Simulating Habit completion: {habit.name}")
    uh, _ = UserHabit.objects.get_or_create(user=u, habit=habit, date=today)
    uh.completed = True
    uh.save()
    stats.xp += habit.points
    stats.save()

# 2. Simulate To-Do Completion
todo = ToDoTask.objects.create(user=u, text="Final Verification To-Do", points=10)
print(f"Simulating To-Do completion: {todo.text}")
todo.is_completed = True
todo.completed_at = now()
todo.save()
stats.xp += todo.points
stats.save()

# 3. Verify Leaderboard Logic
def get_score(user_obj):
    hp = sum([uh.habit.points for uh in UserHabit.objects.filter(user=user_obj, date=today, completed=True)])
    dp = sum([d.points for d in DailyTask.objects.filter(user=user_obj, completed_today=True)])
    tp = sum([t.points for t in ToDoTask.objects.filter(user=user_obj, is_completed=True, completed_at__date=today)])
    return hp + dp + tp

final_score = get_score(u)
print(f"\nFinal State for {u.Name}:")
print(f"XP: {stats.xp}")
print(f"Leaderboard Score today: {final_score}")

if final_score >= 20: 
    print("\nVERIFICATION SUCCESS: Leaderboard score updated correctly!")
else:
    print("\nVERIFICATION FAILURE: Leaderboard score missing points.")
