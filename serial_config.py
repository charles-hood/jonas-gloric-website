#!/usr/bin/env python3
"""
Serial release configuration for Echoes of the Hollow Star
Configure which chapters are available vs. coming soon
"""

# Serial release configuration
SERIAL_CONFIG = {
    'released_chapters': [1, 2],  # Only Chapter 1 is available initially
    'coming_soon_message': "Coming Soon",
    'locked_message': "This chapter will be available soon. Check back for updates!",
    'release_schedule': {
        # You can add planned release dates here if desired
        # 2: "Coming Soon",
        3: "Coming Soon", 
        4: "Coming Soon",
        5: "Coming Soon",
        6: "Coming Soon",
        7: "Coming Soon",
        8: "Coming Soon",
        9: "Coming Soon",
        10: "Coming Soon"
    }
}

# Chapter information
CHAPTERS = [
    (1, "Tourist in Hell"),
    (2, "The Underground Sermon"),
    (3, "Birth of a Prophet"),
    (4, "The Synthetic Saint"),
    (5, "Flight to the Fringe"),
    (6, "The Memory Wars"),
    (7, "The Loyal Blade Wavers"),
    (8, "Into the Neuroforge"),
    (9, "Fragmentation"),
    (10, "Whispers Remain")
]

def is_chapter_available(chapter_num):
    """Check if a chapter is available for reading"""
    return chapter_num in SERIAL_CONFIG['released_chapters']

def get_release_status(chapter_num):
    """Get the release status message for a chapter"""
    if is_chapter_available(chapter_num):
        return "Available"
    return SERIAL_CONFIG['release_schedule'].get(chapter_num, SERIAL_CONFIG['coming_soon_message'])

def get_all_chapters_with_status():
    """Get all chapters with their availability status"""
    return [(num, title, is_chapter_available(num), get_release_status(num)) 
            for num, title in CHAPTERS]