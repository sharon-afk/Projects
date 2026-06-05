from PIL import Image

def get_bg_colors(img_path):
    with Image.open(img_path) as img:
        img = img.convert("RGBA")
        # Get pixels at (0,0) and (1,0) as they are likely the two checkerboard colors
        c1 = img.getpixel((0,0))
        c2 = img.getpixel((1,0))
        # Also check corners just in case
        w, h = img.size
        c3 = img.getpixel((w-1, h-1))
        c4 = img.getpixel((w-2, h-1))
        return {c1, c2, c3, c4}

img_paths = [
    r'c:\game\home\static\user\img\avatar\body_male.png',
    r'c:\game\home\static\user\img\avatar\hair_hermione.png'
]

for p in img_paths:
    print(f"{p}: {get_bg_colors(p)}")
