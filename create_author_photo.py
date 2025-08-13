#!/usr/bin/env python3
"""
Create circular author photo from jonas-gloric-biopic-bw.jpg
"""

from PIL import Image, ImageDraw
import os

def create_circular_author_photo():
    # Open the source image
    source_image = "jonas-gloric-biopic-bw.jpg"
    
    if not os.path.exists(source_image):
        print(f"Error: {source_image} not found!")
        return
    
    img = Image.open(source_image)
    
    # Convert to RGBA for transparency
    img = img.convert('RGBA')
    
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
    
    # Create high-quality version for displays
    output_size = 400  # Large enough for retina displays
    img_resized = img_square.resize((output_size, output_size), Image.Resampling.LANCZOS)
    
    # Create circular mask
    mask = Image.new('L', (output_size, output_size), 0)
    draw = ImageDraw.Draw(mask)
    draw.ellipse((0, 0, output_size, output_size), fill=255)
    
    # Apply circular mask
    output = Image.new('RGBA', (output_size, output_size), (0, 0, 0, 0))
    output.paste(img_resized, (0, 0))
    output.putalpha(mask)
    
    # Save the circular author photo
    output.save("jonas-gloric-author-photo.png", "PNG")
    print(f"Created jonas-gloric-author-photo.png ({output_size}x{output_size})")
    print("Circular author photo created successfully!")

if __name__ == "__main__":
    create_circular_author_photo()