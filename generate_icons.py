import os
from PIL import Image, ImageDraw, ImageFont

def create_icon(size, filename):
    img = Image.new('RGB', (size, size), color=(10, 10, 18))
    draw = ImageDraw.Draw(img)
    # Just draw a simple shape since we might not have good fonts locally
    # Draw a green circle
    padding = size // 10
    draw.ellipse([padding, padding, size-padding, size-padding], outline=(0, 204, 65), width=size//20)
    # Draw a stylized "1K"
    try:
        # Try to use a default font if available, or just skip text
        pass
    except:
        pass
    img.save(filename)

create_icon(192, 'icon-192.png')
create_icon(512, 'icon-512.png')
print("Icons generated.")
