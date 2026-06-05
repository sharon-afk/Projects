from PIL import Image, ImageDraw
import os

def clean_image(img_path):
    print(f"Processing {img_path}...")
    with Image.open(img_path) as img:
        img = img.convert("RGBA")
        width, height = img.size
        
        # We'll use flood fill from the four corners to remove the background.
        # This prevents removing colors inside the character that might match the background.
        # The checkerboard consists of two colors. We'll fill both.
        
        # Create a mask for what to remove
        mask = Image.new('L', (width, height), 0)
        
        # Corner seeds
        seeds = [(0, 0), (width-1, 0), (0, height-1), (width-1, height-1)]
        
        # We'll collect all colors at the corners to handle the checkerboard
        bg_colors = set()
        for x, y in seeds:
            bg_colors.add(img.getpixel((x, y)))
            # Also check adjacent pixels to get the second checkerboard color
            if x + 1 < width: bg_colors.add(img.getpixel((x + 1, y)))
            if y + 1 < height: bg_colors.add(img.getpixel((x, y + 1)))

        for color in bg_colors:
            # Skip if color is too dark (probably part of border if it's near black)
            # but usually background is light grey/white or medium grey.
            # RGBA: (R, G, B, A)
            if color[3] == 0: continue # Already transparent
            
            # Flood fill from each corner for THIS specific color
            for x, y in seeds:
                target_color = img.getpixel((x, y))
                # If the corner pixel is close to the color we want to remove
                # (using a small tolerance for compression artifacts)
                def color_dist(c1, c2):
                    return sum((a - b)**2 for a, b in zip(c1[:3], c2[:3]))**0.5

                if color_dist(target_color, color) < 10:
                    ImageDraw.floodfill(img, (x, y), (0, 0, 0, 0), thresh=10)

        # Save back
        img.save(img_path)
        print(f"Finished {img_path}")

avatar_dir = r"c:\game\home\static\user\img\avatar"
files = [
    "body_male.png", "body_female.png", "body_base.png", "body_slim.png", "body_wizard.png",
    "hair_harry.png", "hair_hermione.png", "hair_ron.png", "hair_flower_pink.png",
    "skin_tan.png", "skin_black.png",
    "shirt_blue.png", "shirt_gryffindor.png", "shirt_slytherin.png",
    "wizard_full.png", "witch_full.png"
]

for f in files:
    full_path = os.path.join(avatar_dir, f)
    if os.path.exists(full_path):
        try:
            clean_image(full_path)
        except Exception as e:
            print(f"Error processing {f}: {e}")
    else:
        print(f"Skipping {f} (not found)")
