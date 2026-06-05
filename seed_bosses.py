import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'game.settings')
django.setup()

from home.models import Boss, MarketItem

def seed_bosses():
    # Attempt to get a reward item if it exists
    reward_item = MarketItem.objects.first()

    bosses = [
        {
            'name': 'The Procrastination Shadow',
            'max_health': 100,
            'difficulty': 'easy',
            'reward_xp': 20,
            'reward_gold': 15,
            'boss_image': 'bi-cloud-moon-fill'
        },
        {
            'name': 'The Infinite Scroll Serpent',
            'max_health': 250,
            'difficulty': 'medium',
            'reward_xp': 50,
            'reward_gold': 40,
            'boss_image': 'bi-phone-vibrate'
        },
        {
            'name': 'Chaos Overlord of Distraction',
            'max_health': 500,
            'difficulty': 'hard',
            'reward_xp': 120,
            'reward_gold': 100,
            'boss_image': 'bi-lightning-charge-fill'
        }
    ]

    for data in bosses:
        Boss.objects.get_or_create(
            name=data['name'],
            defaults={
                'max_health': data['max_health'],
                'difficulty': data['difficulty'],
                'reward_xp': data['reward_xp'],
                'reward_gold': data['reward_gold'],
                'boss_image': data['boss_image'],
                'reward_items': reward_item
            }
        )
    print("Bosses emerged from the shadows!")

if __name__ == '__main__':
    seed_bosses()
