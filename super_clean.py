from PIL import Image
import os

IMG_DIR = r"c:\game\home\static\user\img\avatar"

def clean_file_once_more(filename):
    img = Image.open(os.path.join(IMG_DIR, filename)).convert("RGBA")
    pixels = img.load()
    w, h = img.size
    
    # We only clean from EDGES. Any pixel in the middle stays unless it's Hair filler.
    # Seed from border
    seeds = []
    for x in range(w):
        seeds.append((x, 0))
        seeds.append((x, h-1))
    for y in range(h):
        seeds.append((0, y))
        seeds.append((w-1, y))
    
    visited = set()
    stack = seeds
    
    while stack:
        x, y = stack.pop()
        if (x, y) in visited or x < 0 or x >= w or y < 0 or y >= h:
            continue
        visited.add((x, y))
        
        r, g, b, a = pixels[x, y]
        
        # Is it a background color?
        is_bg = False
        if a == 0:
            is_bg = True
        else:
            diff = max(r, g, b) - min(r, g, b)
            # Checkerboard or white background
            if (diff < 15 and r > 160) or (r > 240 and g > 240 and b > 240):
                is_bg = True
        
        if is_bg:
            pixels[x, y] = (0, 0, 0, 0)
            stack.extend([(x+1, y), (x-1, y), (x, y+1), (x, y-1)])

    # Hair face-hole
    if "hair" in filename:
        center_x, center_y = w//2, h//2
        # Tighter face hole to avoid cleaning too much hair
        for dy in range(-h//5, h//5):
            for dx in range(-w//10, w//10):
                x, y = center_x + dx, center_y + dy
                r, g, b, a = pixels[x, y]
                if a > 0:
                    diff = max(r, g, b) - min(r, g, b)
                    if diff < 20 and r > 80: # filler
                        pixels[x, y] = (0, 0, 0, 0)

    img.save(os.path.join(IMG_DIR, filename))
    print(f"Final cleaned {filename}")

if __name__ == "__main__":
    for f in os.listdir(IMG_DIR):
        if f.endswith(".png"):
            clean_file_once_more(f)
