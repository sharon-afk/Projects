import os
import django
import uuid

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'game.settings')
django.setup()

from home.models import Login, UserRegister

def test_null_address_creation():
    username = f"testuser_{uuid.uuid4().hex[:6]}"
    email = f"{username}@example.com"
    
    print(f"--- Testing user creation with NULL address for {username} ---")
    
    try:
        login_obj = Login.objects.create(
            username=username,
            password="testpassword",
            status="Approved"
        )
        user_reg = UserRegister.objects.create(
            login=login_obj,
            Name="Test User",
            Email=email,
            Address=None, # This was failing before
            profile_image="test.png"
        )
        print(f"SUCCESS: User {username} created with Address=None")
        
        # Clean up
        user_reg.delete()
        login_obj.delete()
        print("Test data cleaned up.")
        
    except Exception as e:
        print(f"FAILURE: {e}")

if __name__ == "__main__":
    test_null_address_creation()
