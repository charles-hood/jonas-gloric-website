#!/usr/bin/env python3
"""
Generate chapter HTML pages for the Echoes of the Hollow Star website
"""

import os
import re
import html

def read_chapter(chapter_file):
    """Read and convert markdown chapter to HTML."""
    with open(f'../{chapter_file}', 'r', encoding='utf-8') as f:
        content = f.read()
    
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

def create_chapter_html(chapter_num, title, content, prev_chapter=None, next_chapter=None):
    """Create HTML page for a chapter."""
    
    # Navigation buttons
    nav_buttons = '<div class="flex justify-between mt-12">'
    if prev_chapter:
        nav_buttons += f'''
        <a href="chapter{prev_chapter}.html" class="flex items-center px-6 py-3 bg-hollow-accent hover:bg-opacity-70 rounded-lg transition-colors">
            <svg class="w-5 h-5 mr-2" fill="currentColor" viewBox="0 0 20 20">
                <path fill-rule="evenodd" d="M12.707 5.293a1 1 0 010 1.414L9.414 10l3.293 3.293a1 1 0 01-1.414 1.414l-4-4a1 1 0 010-1.414l4-4a1 1 0 011.414 0z" clip-rule="evenodd" />
            </svg>
            Chapter {prev_chapter}
        </a>'''
    else:
        nav_buttons += '<div></div>'
    
    if next_chapter:
        nav_buttons += f'''
        <a href="chapter{next_chapter}.html" class="flex items-center px-6 py-3 bg-hollow-accent hover:bg-opacity-70 rounded-lg transition-colors">
            Chapter {next_chapter}
            <svg class="w-5 h-5 ml-2" fill="currentColor" viewBox="0 0 20 20">
                <path fill-rule="evenodd" d="M7.293 14.707a1 1 0 010-1.414L10.586 10 7.293 6.707a1 1 0 011.414-1.414l4 4a1 1 0 010 1.414l-4 4a1 1 0 01-1.414 0z" clip-rule="evenodd" />
            </svg>
        </a>'''
    else:
        nav_buttons += '<div></div>'
    
    nav_buttons += '</div>'
    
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
                                <a href="chapter1.html" class="block px-4 py-2 text-sm text-gray-300 hover:bg-hollow-dark">Chapter 1: Tourist in Hell</a>
                                <a href="chapter2.html" class="block px-4 py-2 text-sm text-gray-300 hover:bg-hollow-dark">Chapter 2: The Underground Sermon</a>
                                <a href="chapter3.html" class="block px-4 py-2 text-sm text-gray-300 hover:bg-hollow-dark">Chapter 3: Birth of a Prophet</a>
                                <a href="chapter4.html" class="block px-4 py-2 text-sm text-gray-300 hover:bg-hollow-dark">Chapter 4: The Synthetic Saint</a>
                                <a href="chapter5.html" class="block px-4 py-2 text-sm text-gray-300 hover:bg-hollow-dark">Chapter 5: Flight to the Fringe</a>
                                <a href="chapter6.html" class="block px-4 py-2 text-sm text-gray-300 hover:bg-hollow-dark">Chapter 6: The Memory Wars</a>
                                <a href="chapter7.html" class="block px-4 py-2 text-sm text-gray-300 hover:bg-hollow-dark">Chapter 7: The Loyal Blade Wavers</a>
                                <a href="chapter8.html" class="block px-4 py-2 text-sm text-gray-300 hover:bg-hollow-dark">Chapter 8: Into the Neuroforge</a>
                                <a href="chapter9.html" class="block px-4 py-2 text-sm text-gray-300 hover:bg-hollow-dark">Chapter 9: Fragmentation</a>
                                <a href="chapter10.html" class="block px-4 py-2 text-sm text-gray-300 hover:bg-hollow-dark">Chapter 10: Whispers Remain</a>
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
                <a href="chapter1.html" class="block px-6 py-1 text-sm text-gray-300 hover:text-chorus-green">1: Tourist in Hell</a>
                <a href="chapter2.html" class="block px-6 py-1 text-sm text-gray-300 hover:text-chorus-green">2: The Underground Sermon</a>
                <a href="chapter3.html" class="block px-6 py-1 text-sm text-gray-300 hover:text-chorus-green">3: Birth of a Prophet</a>
                <a href="chapter4.html" class="block px-6 py-1 text-sm text-gray-300 hover:text-chorus-green">4: The Synthetic Saint</a>
                <a href="chapter5.html" class="block px-6 py-1 text-sm text-gray-300 hover:text-chorus-green">5: Flight to the Fringe</a>
                <a href="chapter6.html" class="block px-6 py-1 text-sm text-gray-300 hover:text-chorus-green">6: The Memory Wars</a>
                <a href="chapter7.html" class="block px-6 py-1 text-sm text-gray-300 hover:text-chorus-green">7: The Loyal Blade Wavers</a>
                <a href="chapter8.html" class="block px-6 py-1 text-sm text-gray-300 hover:text-chorus-green">8: Into the Neuroforge</a>
                <a href="chapter9.html" class="block px-6 py-1 text-sm text-gray-300 hover:text-chorus-green">9: Fragmentation</a>
                <a href="chapter10.html" class="block px-6 py-1 text-sm text-gray-300 hover:text-chorus-green">10: Whispers Remain</a>
            </div>
        </div>
    </nav>

    <!-- Chapter Content -->
    <main class="py-12 px-4 sm:px-6 lg:px-8">
        <div class="max-w-4xl mx-auto">            
            <article class="prose prose-lg prose-invert mx-auto">
                <!-- Chapter Art - floating right -->
                <img src="echoes-chapter{chapter_num}-chapter-art.png" 
                     alt="Chapter {chapter_num}: {title} - Artwork" 
                     class="float-right ml-6 mb-4 rounded-lg shadow-2xl max-w-sm w-full sm:w-80"
                     style="max-height: 300px; shape-outside: margin-box;" />
                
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

def main():
    """Generate all chapter HTML files."""
    chapters = [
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
    
    for i, (num, title) in enumerate(chapters):
        print(f"Generating chapter{num}.html...")
        
        # Read chapter content
        content = read_chapter(f'chapter{num}.md')
        
        # Determine prev/next
        prev_chapter = num - 1 if num > 1 else None
        next_chapter = num + 1 if num < 10 else None
        
        # Generate HTML
        html_content = create_chapter_html(num, title, content, prev_chapter, next_chapter)
        
        # Write file
        with open(f'chapter{num}.html', 'w', encoding='utf-8') as f:
            f.write(html_content)
    
    print("All chapter files generated successfully!")

if __name__ == "__main__":
    main()