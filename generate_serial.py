#!/usr/bin/env python3
"""
Generate serial version of the Echoes of the Hollow Star website
Creates available chapters and locked placeholders for unreleased chapters
"""

import os
import re
import html
from serial_config import SERIAL_CONFIG, CHAPTERS, is_chapter_available, get_all_chapters_with_status

def read_chapter(chapter_file):
    """Read and convert markdown chapter to HTML."""
    try:
        with open(f'../{chapter_file}', 'r', encoding='utf-8') as f:
            content = f.read()
    except FileNotFoundError:
        return "<p class='text-gray-400'>Chapter content not found.</p>"
    
    # Simple markdown to HTML conversion
    lines = content.split('\n')
    html_lines = []
    in_paragraph = False
    
    for line in lines:
        line = line.strip()
        
        if line.startswith('# '):
            if in_paragraph:
                html_lines.append('</p>')
                in_paragraph = False
            title = html.escape(line[2:])
            html_lines.append(f'<h1 class="text-4xl font-bold mb-8 text-chorus-green">{title}</h1>')
        elif line.startswith('## '):
            if in_paragraph:
                html_lines.append('</p>')
                in_paragraph = False
            subtitle = html.escape(line[3:])
            html_lines.append(f'<h2 class="text-2xl font-semibold mb-6 text-spire-blue">{subtitle}</h2>')
        elif line.startswith('### '):
            if in_paragraph:
                html_lines.append('</p>')
                in_paragraph = False
            subsubtitle = html.escape(line[4:])
            html_lines.append(f'<h3 class="text-xl font-semibold mb-4 text-furnace-orange">{subsubtitle}</h3>')
        elif line == '---':
            if in_paragraph:
                html_lines.append('</p>')
                in_paragraph = False
            html_lines.append('<div class="flex justify-center my-8"><div class="w-16 h-px bg-gradient-to-r from-transparent via-gray-400 to-transparent"></div></div>')
        elif line.startswith('*END OF'):
            if in_paragraph:
                html_lines.append('</p>')
                in_paragraph = False
            html_lines.append(f'<div class="text-center text-gray-400 italic my-8">{html.escape(line)}</div>')
        elif line.startswith('*AUTHOR\'S NOTE'):
            if in_paragraph:
                html_lines.append('</p>')
                in_paragraph = False
            html_lines.append(f'<div class="bg-hollow-accent bg-opacity-30 p-6 rounded-lg my-8"><h3 class="text-lg font-semibold text-chorus-green mb-4">{html.escape(line[1:-1])}</h3>')
        elif line == '':
            if in_paragraph:
                html_lines.append('</p>')
                in_paragraph = False
        else:
            # Handle italic and bold with regex
            line = html.escape(line)
            line = re.sub(r'\*([^*]+)\*', r'<em>\1</em>', line)
            line = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', line)
            
            # Check if this is part of author's note
            if html_lines and 'AUTHOR\'S NOTE' in html_lines[-1]:
                html_lines.append(f'<p class="text-gray-300 leading-relaxed mb-4">{line}</p>')
            else:
                if not in_paragraph:
                    html_lines.append('<p class="text-gray-300 leading-relaxed mb-6">')
                    in_paragraph = True
                html_lines.append(line)
    
    if in_paragraph:
        html_lines.append('</p>')
    
    # Close author's note div if it was opened
    content_str = '\n'.join(html_lines)
    if 'AUTHOR\'S NOTE' in content_str and not content_str.endswith('</div>'):
        content_str += '</div>'
    
    return content_str

def create_locked_chapter_content(chapter_num, title):
    """Create content for locked/unreleased chapters"""
    return f'''
    <h1 class="text-4xl font-bold mb-8 text-chorus-green">Chapter {chapter_num}: {title}</h1>
    
    <div class="bg-hollow-accent bg-opacity-50 p-8 rounded-lg text-center my-12">
        <div class="mb-6">
            <svg class="mx-auto h-16 w-16 text-gray-400 mb-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 15v2m-6 4h12a2 2 0 002-2v-6a2 2 0 00-2-2H6a2 2 0 00-2 2v6a2 2 0 002 2zm10-10V7a4 4 0 00-8 0v4h8z"/>
            </svg>
        </div>
        <h2 class="text-2xl font-semibold text-gray-300 mb-4">Chapter Coming Soon</h2>
        <p class="text-gray-400 leading-relaxed max-w-2xl mx-auto">
            This chapter will be available soon as part of the serial release of <em>Echoes of the Hollow Star</em>. 
            Check back for updates as new chapters become available.
        </p>
        <div class="mt-6">
            <a href="index.html" class="inline-flex items-center px-6 py-3 bg-spire-blue text-white rounded-lg hover:bg-blue-600 transition-colors">
                Return to Available Chapters
            </a>
        </div>
    </div>
    '''

def generate_navigation_dropdown():
    """Generate navigation dropdown with available/locked chapters"""
    chapters_with_status = get_all_chapters_with_status()
    dropdown_items = []
    
    for num, title, available, status in chapters_with_status:
        if available:
            dropdown_items.append(f'<a href="chapter{num}.html" class="block px-4 py-2 text-sm text-gray-300 hover:bg-hollow-dark">Chapter {num}: {title}</a>')
        else:
            dropdown_items.append(f'<div class="block px-4 py-2 text-sm text-gray-500 cursor-not-allowed">Chapter {num}: {title} <span class="text-xs">({status})</span></div>')
    
    return '\n'.join(dropdown_items)

def generate_mobile_menu():
    """Generate mobile menu with available/locked chapters"""
    chapters_with_status = get_all_chapters_with_status()
    menu_items = []
    
    for num, title, available, status in chapters_with_status:
        if available:
            menu_items.append(f'<a href="chapter{num}.html" class="block px-6 py-1 text-sm text-gray-300 hover:text-chorus-green">{num}: {title}</a>')
        else:
            menu_items.append(f'<div class="block px-6 py-1 text-sm text-gray-500">{num}: {title} <span class="text-xs">({status})</span></div>')
    
    return '\n'.join(menu_items)

def create_chapter_html(chapter_num, title, content, prev_chapter=None, next_chapter=None):
    """Create HTML page for a chapter (available or locked)."""
    
    # Navigation buttons - check availability
    nav_buttons = '<div class="flex justify-between mt-12">'
    if prev_chapter and is_chapter_available(prev_chapter):
        nav_buttons += f'''
        <a href="chapter{prev_chapter}.html" class="flex items-center px-6 py-3 bg-hollow-accent hover:bg-opacity-70 rounded-lg transition-colors">
            <svg class="w-5 h-5 mr-2" fill="currentColor" viewBox="0 0 20 20">
                <path fill-rule="evenodd" d="M12.707 5.293a1 1 0 010 1.414L9.414 10l3.293 3.293a1 1 0 01-1.414 1.414l-4-4a1 1 0 010-1.414l4-4a1 1 0 011.414 0z" clip-rule="evenodd" />
            </svg>
            Chapter {prev_chapter}
        </a>'''
    else:
        nav_buttons += '<div></div>'
    
    if next_chapter and is_chapter_available(next_chapter):
        nav_buttons += f'''
        <a href="chapter{next_chapter}.html" class="flex items-center px-6 py-3 bg-hollow-accent hover:bg-opacity-70 rounded-lg transition-colors">
            Chapter {next_chapter}
            <svg class="w-5 h-5 ml-2" fill="currentColor" viewBox="0 0 20 20">
                <path fill-rule="evenodd" d="M7.293 14.707a1 1 0 010-1.414L10.586 10 7.293 6.707a1 1 0 011.414-1.414l4 4a1 1 0 010 1.414l-4 4a1 1 0 01-1.414 0z" clip-rule="evenodd" />
            </svg>
        </a>'''
    elif next_chapter:
        nav_buttons += f'''
        <div class="flex items-center px-6 py-3 bg-gray-600 text-gray-400 rounded-lg cursor-not-allowed">
            Chapter {next_chapter} (Coming Soon)
            <svg class="w-5 h-5 ml-2" fill="currentColor" viewBox="0 0 20 20">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 15v2m-6 4h12a2 2 0 002-2v-6a2 2 0 00-2-2H6a2 2 0 00-2 2v6a2 2 0 002 2zm10-10V7a4 4 0 00-8 0v4h8z"/>
            </svg>
        </div>'''
    else:
        nav_buttons += '<div></div>'
    
    nav_buttons += '</div>'
    
    # Chapter art - only show for available chapters
    chapter_art = ""
    if is_chapter_available(chapter_num):
        chapter_art = f'''
                <!-- Chapter Art - floating right -->
                <img src="echoes-chapter{chapter_num}-chapter-art.png" 
                     alt="Chapter {chapter_num}: {title} - Artwork" 
                     class="float-right ml-6 mb-4 rounded-lg shadow-2xl max-w-sm w-full sm:w-80"
                     style="max-height: 300px; shape-outside: margin-box;" />
        '''
    
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Chapter {chapter_num}: {title} - Echoes of the Hollow Star</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <script>
        tailwind.config = {{
            theme: {{
                extend: {{
                    colors: {{
                        'hollow-dark': '#1a0f2e',
                        'hollow-accent': '#2d1b69',
                        'spire-blue': '#4a90e2',
                        'furnace-orange': '#ff6b35',
                        'chorus-green': '#4ade80'
                    }},
                    fontFamily: {{
                        'serif': ['Georgia', 'serif'],
                        'sans': ['Inter', 'sans-serif']
                    }}
                }}
            }}
        }}
    </script>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet">
</head>
<body class="bg-hollow-dark text-gray-100 font-serif">
    <!-- Navigation -->
    <nav class="bg-hollow-accent shadow-lg sticky top-0 z-50">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div class="flex justify-between h-16">
                <div class="flex items-center">
                    <a href="index.html" class="text-xl font-bold text-chorus-green">Echoes of the Hollow Star</a>
                </div>
                <div class="hidden md:flex items-center space-x-8">
                    <a href="index.html" class="text-gray-300 hover:text-chorus-green transition-colors">Home</a>
                    <a href="author.html" class="text-gray-300 hover:text-chorus-green transition-colors">Author</a>
                    <div class="relative group">
                        <button class="text-gray-300 hover:text-chorus-green transition-colors flex items-center">
                            Chapters
                            <svg class="ml-1 h-4 w-4" fill="currentColor" viewBox="0 0 20 20">
                                <path fill-rule="evenodd" d="M5.293 7.293a1 1 0 011.414 0L10 10.586l3.293-3.293a1 1 0 111.414 1.414l-4 4a1 1 0 01-1.414 0l-4-4a1 1 0 010-1.414z" clip-rule="evenodd" />
                            </svg>
                        </button>
                        <div class="absolute right-0 mt-2 w-64 bg-hollow-accent rounded-md shadow-lg opacity-0 invisible group-hover:opacity-100 group-hover:visible transition-all duration-300">
                            <div class="py-1">
                                {generate_navigation_dropdown()}
                            </div>
                        </div>
                    </div>
                </div>
                <!-- Mobile menu button -->
                <div class="md:hidden flex items-center">
                    <button class="mobile-menu-button text-gray-300 hover:text-chorus-green">
                        <svg class="h-6 w-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 6h16M4 12h16M4 18h16"></path>
                        </svg>
                    </button>
                </div>
            </div>
        </div>
        <!-- Mobile menu -->
        <div class="mobile-menu hidden md:hidden">
            <div class="px-2 pt-2 pb-3 space-y-1 bg-hollow-accent">
                <a href="index.html" class="block px-3 py-2 text-gray-300 hover:text-chorus-green">Home</a>
                <a href="author.html" class="block px-3 py-2 text-gray-300 hover:text-chorus-green">Author</a>
                <div class="px-3 py-2 text-gray-400 text-sm font-medium">Chapters:</div>
                {generate_mobile_menu()}
            </div>
        </div>
    </nav>

    <!-- Chapter Content -->
    <main class="py-12 px-4 sm:px-6 lg:px-8">
        <div class="max-w-4xl mx-auto">            
            <article class="prose prose-lg prose-invert mx-auto">
                {chapter_art}
                
                {content}
            </article>
            {nav_buttons}
        </div>
    </main>

    <!-- Footer -->
    <footer class="bg-hollow-accent py-12 px-4 sm:px-6 lg:px-8 mt-20">
        <div class="max-w-4xl mx-auto text-center">
            <p class="text-gray-400 mb-4">
                <em>Echoes of the Hollow Star</em> &copy; 2025 Jonas Gloric
            </p>
        </div>
    </footer>

    <script>
        // Mobile menu toggle
        const mobileMenuButton = document.querySelector('.mobile-menu-button');
        const mobileMenu = document.querySelector('.mobile-menu');
        
        mobileMenuButton.addEventListener('click', () => {{
            mobileMenu.classList.toggle('hidden');
        }});
    </script>
</body>
</html>'''

def update_homepage_for_serial():
    """Update the homepage to show serial status"""
    chapters_with_status = get_all_chapters_with_status()
    
    chapter_grid = []
    colors = ['border-furnace-orange', 'border-chorus-green', 'border-spire-blue', 'border-purple-400', 
              'border-red-400', 'border-yellow-400', 'border-indigo-400', 'border-cyan-400', 'border-pink-400', 'border-chorus-green']
    
    for i, (num, title, available, status) in enumerate(chapters_with_status):
        color = colors[i % len(colors)]
        
        if available:
            # Available chapter
            chapter_grid.append(f'''
                <a href="chapter{num}.html" class="group bg-hollow-accent bg-opacity-50 p-6 rounded-lg hover:bg-opacity-70 transition-all duration-300 border-l-4 {color}">
                    <h3 class="text-xl font-semibold mb-2 {color.replace('border-', 'text-')} group-hover:text-opacity-80">Chapter {num}: {title}</h3>
                    <p class="text-gray-400 text-sm">Available now - Click to read</p>
                </a>''')
        else:
            # Locked chapter
            chapter_grid.append(f'''
                <div class="bg-hollow-accent bg-opacity-30 p-6 rounded-lg border-l-4 border-gray-600 cursor-not-allowed opacity-60">
                    <h3 class="text-xl font-semibold mb-2 text-gray-500">Chapter {num}: {title}</h3>
                    <p class="text-gray-500 text-sm">{status}</p>
                </div>''')
    
    return '\n'.join(chapter_grid)

def main():
    """Generate all files for serial release."""
    print("Generating serial release website...")
    
    # Generate chapter pages
    for num, title in CHAPTERS:
        print(f"Generating chapter{num}.html...")
        
        if is_chapter_available(num):
            # Generate available chapter
            content = read_chapter(f'chapter{num}.md')
        else:
            # Generate locked chapter placeholder
            content = create_locked_chapter_content(num, title)
        
        # Determine prev/next
        prev_chapter = num - 1 if num > 1 else None
        next_chapter = num + 1 if num < 10 else None
        
        # Generate HTML
        html_content = create_chapter_html(num, title, content, prev_chapter, next_chapter)
        
        # Write file
        with open(f'chapter{num}.html', 'w', encoding='utf-8') as f:
            f.write(html_content)
    
    # Update homepage with serial chapter grid
    print("Updating homepage for serial release...")
    
    # Use template file if available
    template_file = 'index_template.html' if os.path.exists('index_template.html') else 'index.html'
    
    with open(template_file, 'r', encoding='utf-8') as f:
        homepage = f.read()
    
    # Replace the chapters grid section
    new_grid = update_homepage_for_serial()
    
    # If template has placeholder, use it
    if '<!-- CHAPTERS_GRID_PLACEHOLDER -->' in homepage:
        new_homepage = homepage.replace('<!-- CHAPTERS_GRID_PLACEHOLDER -->', new_grid)
        with open('index.html', 'w', encoding='utf-8') as f:
            f.write(new_homepage)
    else:
        print("Warning: Using fallback method to update homepage (no template placeholder found)")
        # Fallback to the original method but more carefully
        start_marker = '<div class="grid md:grid-cols-2 gap-6">'
        
        # Find the chapters grid section more carefully
        start_idx = homepage.find(start_marker)
        if start_idx == -1:
            print("Error: Could not find chapters grid in homepage")
            return
            
        # Find the closing tags more reliably
        # Count divs to find the right closing tag
        content_after_start = homepage[start_idx:]
        div_count = 0
        current_pos = 0
        
        while current_pos < len(content_after_start):
            next_open = content_after_start.find('<div', current_pos)
            next_close = content_after_start.find('</div>', current_pos)
            
            if next_close == -1:
                break
                
            if next_open != -1 and next_open < next_close:
                div_count += 1
                current_pos = next_open + 4
            else:
                div_count -= 1
                if div_count == 0:
                    # Found the matching close tag
                    end_idx = start_idx + next_close + 6  # 6 = len('</div>')
                    break
                current_pos = next_close + 6
        
        if 'end_idx' in locals():
            # Extract everything before and after the grid
            new_homepage = (homepage[:start_idx] + 
                           f'<div class="grid md:grid-cols-2 gap-6">\n{new_grid}\n            </div>' + 
                           homepage[end_idx:])
            
            with open('index.html', 'w', encoding='utf-8') as f:
                f.write(new_homepage)
        else:
            print("Error: Could not properly parse chapters grid section")
    
    print(f"Serial release generated! {len(SERIAL_CONFIG['released_chapters'])} chapters available.")
    print("To release more chapters, edit serial_config.py and run this script again.")

if __name__ == "__main__":
    main()