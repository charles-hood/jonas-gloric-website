# Chapter Art Integration Guide

## File Naming Convention

Each chapter expects its artwork to be named using this pattern:
```
echoes-chapter[NUMBER]-chapter-art.png
```

**Example files needed:**
- `echoes-chapter1-chapter-art.png` (Chapter 1: Tourist in Hell)
- `echoes-chapter2-chapter-art.png` (Chapter 2: The Underground Sermon)
- `echoes-chapter3-chapter-art.png` (Chapter 3: Birth of a Prophet)
- `echoes-chapter4-chapter-art.png` (Chapter 4: The Synthetic Saint)
- `echoes-chapter5-chapter-art.png` (Chapter 5: Flight to the Fringe)
- `echoes-chapter6-chapter-art.png` (Chapter 6: The Memory Wars)
- `echoes-chapter7-chapter-art.png` (Chapter 7: The Loyal Blade Wavers)
- `echoes-chapter8-chapter-art.png` (Chapter 8: Into the Neuroforge)
- `echoes-chapter9-chapter-art.png` (Chapter 9: Fragmentation)
- `echoes-chapter10-chapter-art.png` (Chapter 10: Whispers Remain)

## Image Specifications

**Recommended dimensions:**
- Width: 400-600px
- Height: 300-400px (square to portrait orientation works best for floating)
- Format: PNG (supports transparency) or JPG
- File size: Under 1MB for fast loading

**Design considerations:**
- The images will be displayed floating on the right side with text wrapping around them
- Maximum display height is set to 300px (images will scale proportionally)
- Maximum width is 320px on larger screens, full width on mobile
- Dark themes work best with the website's color scheme
- Consider the chapter's mood and key scenes when creating artwork
- Vertical or square compositions work better than wide landscapes for this layout

## Integration

The chapter art appears:
1. **Floating to the right** of the chapter content
2. **Text wraps around** the image naturally
3. **With rounded corners** and a subtle shadow effect
4. **Responsive sizing** - full width on mobile, constrained on desktop
5. **Alt text** automatically generated as "Chapter [N]: [Title] - Artwork"

## File Placement

Simply place the image files in the same `/website` directory as the HTML files. The chapter pages will automatically display them.

## Fallback

If an image file is missing, the browser will show a broken image placeholder. Consider creating all 10 images at once to maintain visual consistency across the entire novella.

## Regenerating Pages

If you need to update the chapter content:
1. Edit the markdown files in the parent directory
2. Run `python3 generate_chapters.py` from the website directory
3. Chapter art integration will be preserved automatically