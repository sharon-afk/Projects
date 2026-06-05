import os
import django

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'game.settings')
django.setup()

from home.models import UserRegister

def test_avatar_property():
    print("Testing UserRegister.avatar_full_path property...")
    
    # Create a dummy user in memory (not saving to DB)
    user = UserRegister(avatar_body='male', avatar_skin='tan')
    
    print(f"Body: {user.avatar_body}")
    print(f"Avatar Full Path: {user.avatar_full_path}")
    
    if user.avatar_full_path is None:
        print("SUCCESS: avatar_full_path returned None as expected (forcing layered rendering).")
    else:
        print(f"FAILURE: avatar_full_path returned {user.avatar_full_path}")

    user.avatar_body = 'female'
    print(f"Body: {user.avatar_body}")
    print(f"Avatar Full Path: {user.avatar_full_path}")
    
    if user.avatar_full_path is None:
        print("SUCCESS: avatar_full_path returned None for female too.")
    else:
        print(f"FAILURE: avatar_full_path returned {user.avatar_full_path}")

if __name__ == "__main__":
    test_avatar_property()
