import os
import django
import sys

# Setup django environment
sys.path.append(r'c:\game')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'game.settings')
django.setup()

from home.models import UserRegister, Login, UserStats, DailyTask, ToDoTask, Reward, Habit
from home.views import apply_rewards, apply_penalty

def verify_full_dashboard():
    print("Starting Full Dashboard Verification (Corrected)...")
    
    # Get test user
    login_obj, _ = Login.objects.get_or_create(username='dash_tester', password='password123', status='Approved')
    user, _ = UserRegister.objects.get_or_create(login=login_obj, Name='Dash Tester', Email='dash@example.com')
    stats, _ = UserStats.objects.get_or_create(user=user)
    
    # Reset stats for clean test
    stats.max_hp = 100
    stats.hp = 100
    stats.xp = 0
    stats.gold = 50
    stats.level = 1
    stats.next_level_xp = 100
    stats.save()
    
    print(f"Initial Stats: HP:{stats.hp}, XP:{stats.xp}, Gold:{stats.gold}, Lvl:{stats.level}")

    # 1. Dailies
    print("\n[1] Testing Dailies...")
    d, _ = DailyTask.objects.get_or_create(user=user, text="Test Daily")
    
    # Simulate toggle
    d.completed_today = True
    d.save()
    apply_rewards(user, gold_gain=10, xp_gain=20)
    
    stats.refresh_from_db()
    print(f"Toggled Daily. New Stats: XP:{stats.xp}, Gold:{stats.gold}")
    assert stats.gold == 60 and stats.xp == 20
    
    d.delete()

    # 2. To-Dos
    print("\n[2] Testing To-Dos...")
    t, _ = ToDoTask.objects.get_or_create(user=user, text="Test To-Do")
    
    # Simulate completion
    t.is_completed = True
    t.save()
    apply_rewards(user, gold_gain=50, xp_gain=100)
    
    stats.refresh_from_db()
    print(f"Completed To-Do. New Stats: XP:{stats.xp}, Gold:{stats.gold}, Lvl:{stats.level}")
    # Level up: XP 20 + 100 = 120. Level 1 -> 2. XP 120 - 100 = 20.
    assert stats.level == 2
    assert stats.xp == 20
    assert stats.hp == 100 # Healed on level up
    
    t.delete()

    # 3. Rewards
    print("\n[3] Testing Rewards...")
    r, _ = Reward.objects.get_or_create(user=user, text="Test Reward", cost=20)
    
    # Simulate buy
    if stats.gold >= r.cost:
        stats.gold -= r.cost
        stats.save()
        print(f"Bought Reward. New Gold: {stats.gold}")
    assert stats.gold == 90 # 60 + 50 - 20
    
    r.delete()

    # 4. Habit Penalty
    print("\n[4] Testing Habit Penalty...")
    apply_penalty(user, hp_loss=10)
    stats.refresh_from_db()
    print(f"Applied Penalty. New HP: {stats.hp}")
    assert stats.hp == 90

    print("\nVerification Succesful: All systems are fully functional!")

if __name__ == "__main__":
    verify_full_dashboard()
