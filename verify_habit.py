import os
import django
import sys

# Setup django environment
sys.path.append(r'c:\game')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'game.settings')
django.setup()

from home.models import Habit, UserRegister, Login, UserHabit
from datetime import date

def verify():
    print("Starting Detailed Verification...")
    
    # Get test users
    login_obj, _ = Login.objects.get_or_create(username='testuser_verify', password='password123', status='Approved')
    user, _ = UserRegister.objects.get_or_create(login=login_obj, Name='Test User Verify', Email='test@example.com')
    
    login_obj2, _ = Login.objects.get_or_create(username='testuser_verify2', password='password123', status='Approved')
    user2, _ = UserRegister.objects.get_or_create(login=login_obj2, Name='Test User Verify 2', Email='test2@example.com')

    # 1. Test Creation
    print("\n[1] Testing habit creation...")
    h = Habit.objects.create(
        user=user,
        name="Verification Habit",
        notes="Testing personal habits",
        is_positive=True,
        is_negative=True
    )
    print(f"Created: {h.name} for User 1")

    # 2. Test Privacy
    print("\n[2] Testing privacy...")
    from django.db.models import Q
    visible1 = Habit.objects.filter(Q(user=user)|Q(user__isnull=True))
    visible2 = Habit.objects.filter(Q(user=user2)|Q(user__isnull=True))
    
    print(f"User 1 sees {visible1.count()} habits (includes {h.name}: {h in visible1})")
    print(f"User 2 sees {visible2.count()} habits (includes {h.name}: {h in visible2})")
    
    if h in visible2:
        print("FAILED: User 2 sees User 1's habit!")
    else:
        print("PASSED: Privacy check successful.")

    # 3. Test Deletion
    print("\n[3] Testing habit deletion...")
    h_id = h.id
    h.delete()
    
    exists = Habit.objects.filter(id=h_id).exists()
    print(f"Habit exists after deletion: {exists}")
    
    if not exists:
        print("PASSED: Deletion successful.")
    else:
        print("FAILED: Habit still exists after deletion!")

    # 4. Test unauthorized deletion (simulating the view logic)
    print("\n[4] Testing unauthorized deletion attempt...")
    h2 = Habit.objects.create(user=user2, name="User 2 Habit")
    
    # Try to find a habit belonging to user 2 using user 1's context
    try:
        Habit.objects.get(id=h2.id, user=user)
        print("FAILED: User 1 found User 2's habit with user filter!")
    except Habit.DoesNotExist:
        print("PASSED: User 1 cannot access User 2's habit for deletion.")

    print("\nVerification Complete.")

if __name__ == "__main__":
    verify()
