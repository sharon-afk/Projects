import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'game.settings')
django.setup()

from home.models import MarketItem, Pet, Quest

def seed_data():
    # 1. Shop Items (MarketItem)
    items = [
        # Weapons
        {'name': 'Wooden Sword', 'description': 'A basic sword for beginners.', 'category': 'Weapon', 'sub_category': 'Weapon', 'price_gold': 50, 'str_bonus': 2, 'image_path': '/static/images/items/wooden_sword.png'},
        {'name': 'Iron Sword', 'description': 'A sturdy iron blade.', 'category': 'Weapon', 'sub_category': 'Weapon', 'price_gold': 200, 'str_bonus': 5, 'image_path': '/static/images/items/iron_sword.png'},
        {'name': 'Steel Claymore', 'description': 'A heavy steel sword for great power.', 'category': 'Weapon', 'sub_category': 'Weapon', 'price_gold': 500, 'str_bonus': 12, 'image_path': '/static/images/items/steel_claymore.png'},
        
        # Armor
        {'name': 'Leather Tunic', 'description': 'Lightweight protection.', 'category': 'Armor', 'sub_category': 'Body', 'price_gold': 40, 'con_bonus': 1, 'image_path': '/static/images/items/leather_tunic.png'},
        {'name': 'Iron Plate', 'description': 'Solid iron chestplate.', 'category': 'Armor', 'sub_category': 'Body', 'price_gold': 250, 'con_bonus': 5, 'image_path': '/static/images/items/iron_plate.png'},
        {'name': 'Steel Helmet', 'description': 'A shiny steel helmet.', 'category': 'Armor', 'sub_category': 'Head', 'price_gold': 120, 'con_bonus': 3, 'image_path': '/static/images/items/steel_helmet.png'},
        
        # Eggs
        {'name': 'Wolf Egg', 'description': 'A mysterious egg with lupine patterns.', 'category': 'Egg', 'price_gold': 100, 'image_path': '/static/images/items/wolf_egg.png'},
        {'name': 'Dragon Egg', 'description': 'A heavy egg that feels warm to the touch.', 'category': 'Egg', 'price_gold': 500, 'image_path': '/static/images/items/dragon_egg.png'},
        {'name': 'Tiger Egg', 'description': 'A striped egg full of energy.', 'category': 'Egg', 'price_gold': 250, 'image_path': '/static/images/items/tiger_egg.png'},
        
        # Potions
        {'name': 'Red Potion', 'description': 'A bubbling red liquid. Used for hatching.', 'category': 'Potion', 'price_gold': 50, 'image_path': '/static/images/items/red_potion.png'},
        {'name': 'Golden Potion', 'description': 'A shimmering golden liquid. Rare effects.', 'category': 'Potion', 'price_gold': 200, 'image_path': '/static/images/items/golden_potion.png'},
        {'name': 'Shadow Potion', 'description': 'A dark, swirling liquid.', 'category': 'Potion', 'price_gold': 150, 'image_path': '/static/images/items/shadow_potion.png'},
    ]

    for item_data in items:
        MarketItem.objects.update_or_create(name=item_data['name'], defaults=item_data)
    
    print("Market items seeded.")

    # 2. Pets
    pets = [
        {'name': 'Red Wolf', 'description': 'A fierce companion with red fur.', 'pet_type': 'Wolf', 'rarity': 'Common', 'image_path': '/static/images/pets/red_wolf.png'},
        {'name': 'Shadow Dragon', 'description': 'A small but powerful dragon born from shadows.', 'pet_type': 'Dragon', 'rarity': 'Rare', 'image_path': '/static/images/pets/shadow_dragon.png'},
        {'name': 'Golden Tiger', 'description': 'A regal tiger with a golden sheen.', 'pet_type': 'Tiger', 'rarity': 'Uncommon', 'image_path': '/static/images/pets/golden_tiger.png'},
    ]

    for pet_data in pets:
        Pet.objects.update_or_create(name=pet_data['name'], defaults=pet_data)
    
    print("Pets seeded.")

    # 3. Quests
    quests = [
        {'name': 'The Great Slime King', 'description': 'A massive slime is terrorizing the village. Defeat him to earn rewards!', 'boss_name': 'Slime King', 'boss_hp': 1000, 'reward_gold': 500, 'reward_xp': 200},
        {'name': 'Shadow Dragon Lair', 'description': 'A shadow dragon has taken up residence nearby. Be careful!', 'boss_name': 'Shadow Dragon', 'boss_hp': 5000, 'reward_gold': 2000, 'reward_xp': 1000},
    ]

    for quest_data in quests:
        Quest.objects.update_or_create(name=quest_data['name'], defaults=quest_data)
    
    print("Quests seeded.")

if __name__ == "__main__":
    seed_data()
