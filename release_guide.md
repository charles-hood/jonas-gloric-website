# Serial Release Management Guide

## Current Status
- **Released Chapters:** 1
- **Available for Reading:** Chapter 1: Tourist in Hell
- **Coming Soon:** Chapters 2-10

## How to Release New Chapters

### 1. Edit the Configuration
Open `serial_config.py` and update the `released_chapters` list:

```python
# To release Chapter 2:
'released_chapters': [1, 2],

# To release Chapters 1-3:
'released_chapters': [1, 2, 3],

# etc.
```

### 2. Regenerate the Website
Run the serial generator:
```bash
python3 generate_serial.py
```

This will:
- Update all chapter pages with current availability
- Modify navigation menus to show available vs. locked chapters
- Update the homepage chapter grid
- Maintain all existing styling and functionality

### 3. Optional: Update Release Messages
You can customize the "Coming Soon" messages in `serial_config.py`:

```python
'release_schedule': {
    2: "Available Next Week",
    3: "Coming Soon", 
    4: "Coming December 2025",
    # etc.
}
```

## What Happens When You Release a Chapter

### Available Chapters
- **Full content** displayed with chapter art
- **Clickable** in navigation menus
- **Colorful** styling on homepage
- **Working** prev/next navigation
- **Complete** reading experience

### Locked Chapters
- **Placeholder** content with lock icon
- **Grayed out** in navigation (but still visible)
- **Muted** styling on homepage
- **Disabled** navigation buttons
- **"Coming Soon"** message displayed

## Features of the Serial System

### ✅ User-Friendly Design
- **Clear visual distinction** between available and locked content
- **Professional presentation** - no broken links or 404 errors
- **Mobile responsive** - works on all devices
- **Accessible** - proper alt text and semantic HTML

### ✅ Easy Chapter Management
- **Configuration-based** - no manual HTML editing
- **Batch releases** - release multiple chapters at once
- **Flexible scheduling** - customize release messages
- **Preserves formatting** - all existing styling maintained

### ✅ Reader Experience
- **Navigation preview** - readers can see what's coming
- **No broken functionality** - locked chapters have appropriate placeholders
- **Return links** - easy way back to available content
- **Status clarity** - always clear what's available vs. coming soon

## Example Release Schedule

```python
# Week 1: Launch with Chapter 1
'released_chapters': [1],

# Week 2: Add Chapter 2  
'released_chapters': [1, 2],

# Week 3: Add Chapter 3
'released_chapters': [1, 2, 3],

# Continue weekly releases...
```

## Technical Notes

- **Zero downtime** - updates happen instantly
- **SEO friendly** - locked pages still exist with proper metadata
- **Art integration** - chapter art only shows for available chapters
- **Consistent branding** - maintains the site's dark sci-fi aesthetic
- **Future-proof** - easy to convert back to full release mode

## Converting Back to Full Release

To make all chapters available at once:

```python
'released_chapters': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
```

Then run `python3 generate_serial.py` and the site becomes fully available again.