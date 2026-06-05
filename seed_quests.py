import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'game.settings')
django.setup()

from home.models import Quest

def seed_quests():
    quests = [
        {
            'name': "The Dusty Tome of Doom",
            'description': "An ancient, evil book has come to life! Its pages-turned-monsters are causing havoc. Stop it before it rewrites history!",
            'boss_name': "Bibliomancer's Blight",
            'boss_hp': 200,
            'reward_gold': 120,
            'reward_xp': 150
        },
        {
            'name': "The Slumbering Giant's Snore",
            'description': "A giant's snoring is causing earthquakes. It's not malice, just a very heavy sleeper. Use your habits to gently... wake it up?",
            'boss_name': "Deep-Sleeper Grog",
            'boss_hp': 500,
            'reward_gold': 250,
            'reward_xp': 300
        },
        {
            'name': "The Glitch in the Crystal Grove",
            'description': "Wait, why is there pixel distortion in the sacred grove? A digital infection is spreading! Purge the code!",
            'boss_name': "Error_404_Specter",
            'boss_hp': 350,
            'reward_gold': 180,
            'reward_xp': 220
        }
    ]

    for q_data in quests:
        quest, created = Quest.objects.get_or_create(
            name=q_data['name'],
            defaults={
                'description': q_data['description'],
                'boss_name': q_data['boss_name'],
                'boss_hp': q_data['boss_hp'],
                'reward_gold': q_data['reward_gold'],
                'reward_xp': q_data['reward_xp']
            }
        )
        if created:
            print(f"Created quest: {quest.name}")
        else:
            print(f"Quest already exists: {quest.name}")

if __name__ == "__main__":
    seed_quests()
