import os
import django
from datetime import date

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'game.settings')
django.setup()

from home.models import MarketItem, Pet, Quest, Boss

def seed_wizard_data():
    print("Seeding Wizard RPG Content...")
    
    # 1. Market Items (Gear)
    items = [
        # Wands (Weapons)
        {'name': 'Pine Wand', 'description': 'A simple wand for beginner wizards.', 'category': 'Weapon', 'sub_category': 'Weapon', 'price_gold': 50, 'int_bonus': 2, 'image_path': '/static/images/items/wand_pine.png'},
        {'name': 'Willow Wand', 'description': 'Flexible and great for charms.', 'category': 'Weapon', 'sub_category': 'Weapon', 'price_gold': 200, 'int_bonus': 5, 'image_path': '/static/images/items/wand_willow.png'},
        {'name': 'Ebony Wand', 'description': 'Suited for all manner of combative magic.', 'category': 'Weapon', 'sub_category': 'Weapon', 'price_gold': 600, 'int_bonus': 12, 'image_path': '/static/images/items/wand_ebony.png'},
        {'name': 'Elder Wand', 'description': 'The most powerful wand ever made.', 'category': 'Weapon', 'sub_category': 'Weapon', 'price_gold': 5000, 'int_bonus': 50, 'image_path': '/static/images/items/wand_elder.png'},
        
        # Robes (Armor)
        {'name': 'Basic School Robe', 'description': 'Standard issue school uniform.', 'category': 'Armor', 'sub_category': 'Body', 'price_gold': 40, 'con_bonus': 1, 'image_path': '/static/images/items/robe_basic.png'},
        {'name': 'Gryffindor Robe', 'description': 'Brave and bold scarlet robes.', 'category': 'Armor', 'sub_category': 'Body', 'price_gold': 350, 'con_bonus': 8, 'image_path': '/static/images/items/robe_gryffindor.png'},
        {'name': 'Invisibility Cloak', 'description': 'Makes the wearer completely invisible.', 'category': 'Armor', 'sub_category': 'Body', 'price_gold': 2000, 'con_bonus': 15, 'per_bonus': 20, 'image_path': '/static/images/items/cloak_invis.png'},
        
        # Accessories
        {'name': 'Round Glasses', 'description': 'Classic wizard spectacles.', 'category': 'Accessory', 'sub_category': 'Head', 'price_gold': 120, 'per_bonus': 5, 'image_path': '/static/images/items/glasses.png'},
        {'name': 'Time-Turner', 'description': 'A device for time travel. Use with caution!', 'category': 'Accessory', 'sub_category': 'Accessory', 'price_gold': 4000, 'int_bonus': 25, 'image_path': '/static/images/items/time_turner.png'},
    ]

    for item_data in items:
        MarketItem.objects.update_or_create(name=item_data['name'], defaults=item_data)
    
    # 2. Bosses
    bosses = [
        {'name': 'Mountain Troll', 'max_health': 1500, 'boss_image': '/static/images/bosses/troll.png', 'difficulty': 'easy', 'reward_xp': 200, 'reward_gold': 150},
        {'name': 'The Basilisk', 'max_health': 4000, 'boss_image': '/static/images/bosses/basilisk.png', 'difficulty': 'medium', 'reward_xp': 800, 'reward_gold': 500},
        {'name': 'Lord Voldemort', 'max_health': 15000, 'boss_image': '/static/images/bosses/voldemort.png', 'difficulty': 'hard', 'reward_xp': 5000, 'reward_gold': 2000},
    ]
    
    for boss_data in bosses:
        Boss.objects.update_or_create(name=boss_data['name'], defaults=boss_data)

    # 3. Quests
    boss_troll = Boss.objects.get(name='Mountain Troll')
    boss_basilisk = Boss.objects.get(name='The Basilisk')
    boss_voldy = Boss.objects.get(name='Lord Voldemort')

    quests = [
        {'name': 'Troll in the Dungeon!', 'description': 'Defeat the troll before it reaches the girls\' bathroom!', 'boss': boss_troll, 'boss_name': boss_troll.name, 'boss_hp': boss_troll.max_health, 'boss_image': boss_troll.boss_image, 'reward_gold': 400, 'reward_xp': 200},
        {'name': 'Chamber of Secrets', 'description': 'Find and defeat the Basilisk within the chamber.', 'boss': boss_basilisk, 'boss_name': boss_basilisk.name, 'boss_hp': boss_basilisk.max_health, 'boss_image': boss_basilisk.boss_image, 'reward_gold': 1500, 'reward_xp': 800},
        {'name': 'The Final Battle', 'description': 'Confront the Dark Lord once and for all.', 'boss': boss_voldy, 'boss_name': boss_voldy.name, 'boss_hp': boss_voldy.max_health, 'boss_image': boss_voldy.boss_image, 'reward_gold': 10000, 'reward_xp': 5000},
    ]

    for quest_data in quests:
        Quest.objects.update_or_create(name=quest_data['name'], defaults=quest_data)

    print("Wizard content seeded successfully!")

if __name__ == "__main__":
    seed_wizard_data()
