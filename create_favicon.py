#!/usr/bin/env python3
"""
Create favicon files from jonas-gloric-biopic-bw.jpg
"""

from PIL import Image
import os

def create_favicons():
    # Open the source image
    source_image = "jonas-gloric-biopic-bw.jpg"
    
    if not os.path.exists(source_image):
        print(f"Error: {source_image} not found!")
        return
    
    img = Image.open(source_image)
    
    # Convert to RGB if necessary (in case it's RGBA or grayscale)
    if img.mode != 'RGB':
        img = img.convert('RGB')
    
    # Create square crop (center crop to maintain face)
    width, height = img.size
    size = min(width, height)
    
    # Calculate center crop coordinates
    left = (width - size) // 2
    top = (height - size) // 2
    right = left + size
    bottom = top + size
    
    # Crop to square
    img_square = img.crop((left, top, right, bottom))
    
    # Generate different sizes
    sizes = [
        (16, "favicon-16x16.png"),
        (32, "favicon-32x32.png"),
        (180, "apple-touch-icon.png"),
    ]
    
    for size, filename in sizes:
        resized = img_square.resize((size, size), Image.Resampling.LANCZOS)
        resized.save(filename, "PNG")
        print(f"Created {filename} ({size}x{size})")
    
    # Create ICO file with multiple sizes
    img_square.save("favicon.ico", format="ICO", sizes=[(16, 16), (32, 32), (48, 48)])
    print("Created favicon.ico (multi-size)")
    
    print("\nFavicon files created successfully!")
    print("The files are ready to be deployed with your website.")

if __name__ == "__main__":
    create_favicons()