from PIL import Image
import os

def check_transparency(img_path):
    with Image.open(img_path) as img:
        img = img.convert("RGBA")
        pixel = img.getpixel((0, 0))
        # Transparent pixels should be (0, 0, 0, 0) or similar
        return pixel

avatar_dir = r"c:\game\home\static\user\img\avatar"
files = ["body_male.png", "hair_hermione.png"]

for f in files:
    full_path = os.path.join(avatar_dir, f)
    if os.path.exists(full_path):
        pixel = check_transparency(full_path)
        print(f"{f}: (0,0) pixel = {pixel}")
