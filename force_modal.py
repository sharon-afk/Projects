import os
import django
from datetime import date, timedelta

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'game.settings')
django.setup()

from home.models import UserStats, UserRegister

# Get a user and set their last_cron_date to yesterday
user = UserRegister.objects.first()
if user:
    stats, _ = UserStats.objects.get_or_create(user=user)
    stats.last_cron_date = date.today() - timedelta(days=1)
    stats.save()
    print(f"Updated last_cron_date for {user.Name} to {stats.last_cron_date}")
else:
    print("No user found")
