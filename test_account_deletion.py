import os
import django

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'game.settings')
django.setup()

from home.models import Login, UserRegister, UserStats

def test_deletion():
    print("Testing account deletion cascading...")
    
    # 1. Create a test Login
    login = Login.objects.create(username="testuser_del", password="password123", status="user")
    print(f"Created Login: {login.login_id}")
    
    # 2. Create a test UserRegister
    user = UserRegister.objects.create(login=login, Name="Test Delete", Email="test@del.com")
    print(f"Created UserRegister: {user.user_id}")
    
    # 3. Create a test UserStats (linked via OneToOne)
    stats = UserStats.objects.create(user=user, hp=100)
    print(f"Created UserStats: {stats.id}")
    
    # 4. Verify existence
    assert Login.objects.filter(login_id=login.login_id).exists()
    assert UserRegister.objects.filter(user_id=user.user_id).exists()
    assert UserStats.objects.filter(user=user).exists()
    
    # 5. Delete Login
    print("Deleting Login object...")
    login.delete()
    
    # 6. Verify cascading deletion
    login_exists = Login.objects.filter(login_id=login.login_id).exists()
    user_exists = UserRegister.objects.filter(user_id=user.user_id).exists()
    stats_exists = UserStats.objects.filter(user=user).exists()
    
    print(f"Login exists: {login_exists}")
    print(f"UserRegister exists: {user_exists}")
    print(f"UserStats exists: {stats_exists}")
    
    if not login_exists and not user_exists and not stats_exists:
        print("SUCCESS: Cascading deletion worked perfectly!")
    else:
        print("FAILURE: Some records still exist!")

if __name__ == "__main__":
    test_deletion()
