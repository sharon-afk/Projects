from PIL import Image
import os

images = [
    r'c:\game\home\static\user\img\logo.png',
    r'c:\game\home\static\user\img\hero.png',
    r'c:\game\home\static\user\img\avatar\body_wizard.png',
    r'c:\game\home\static\user\img\avatar\wizard_full.png',
    r'c:\game\home\static\user\img\avatar\witch_full.png',
    r'c:\game\home\static\user\img\avatar\hair_hermione.png',
]

for img_path in images:
    if os.path.exists(img_path):
        try:
            with Image.open(img_path) as img:
                print(f"{img_path}: {img.size} {img.mode}")
        except Exception as e:
            print(f"{img_path}: Error {e}")
    else:
        print(f"{img_path}: Not found")
