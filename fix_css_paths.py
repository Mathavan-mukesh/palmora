#!/usr/bin/env python3
"""
Fix CSS and JS file paths in HTML by removing @ver= parameters from filenames
and converting them to proper query parameters.
"""

import re
import shutil
from pathlib import Path

def fix_asset_paths(html_content):
    """
    Fix CSS and JS paths by converting @ver=X.X.X.css to ?ver=X.X.X
    
    Examples:
    - style.css@ver=5.4.0.css -> style.css?ver=5.4.0
    - script.js@ver=3.7.1 -> script.js?ver=3.7.1
    """
    
    # Pattern 1: CSS files with @ver=X.X.X.css
    # Matches: filename.css@ver=X.X.X.css
    pattern1 = r'([\'"])([^\'"\s]+\.css)@ver=([^\'"\s]+)\.css([\'"])'
    replacement1 = r'\1\2?ver=\3\4'
    html_content = re.sub(pattern1, replacement1, html_content)
    
    # Pattern 2: JS files with @ver=X.X.X
    # Matches: filename.js@ver=X.X.X
    pattern2 = r'([\'"])([^\'"\s]+\.js)@ver=([^\'"\s]+)([\'"])'
    replacement2 = r'\1\2?ver=\3\4'
    html_content = re.sub(pattern2, replacement2, html_content)
    
    # Pattern 3: CSS files with @ver=X.X.X (without .css at end)
    # Matches: filename.css@ver=X.X.X"
    pattern3 = r'([\'"])([^\'"\s]+\.css)@ver=([^\'"\s]+)([\'"])'
    replacement3 = r'\1\2?ver=\3\4'
    html_content = re.sub(pattern3, replacement3, html_content)
    
    return html_content

def main():
    html_file = Path('/home/maddy/project/emirates.wpresidence.net/index.html')
    
    # Create backup
    backup_file = html_file.with_suffix('.html.backup')
    shutil.copy(html_file, backup_file)
    print(f"✓ Created backup: {backup_file}")
    
    # Read HTML content
    with open(html_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Fix paths
    fixed_content = fix_asset_paths(content)
    
    # Count changes
    original_lines = content.split('\n')
    fixed_lines = fixed_content.split('\n')
    changes = sum(1 for o, f in zip(original_lines, fixed_lines) if o != f)
    
    # Write fixed content
    with open(html_file, 'w', encoding='utf-8') as f:
        f.write(fixed_content)
    
    print(f"✓ Fixed {changes} lines with incorrect asset paths")
    print(f"✓ Updated: {html_file}")
    print("\nChanges made:")
    print("  - Converted @ver=X.X.X.css to ?ver=X.X.X")
    print("  - Converted @ver=X.X.X for JS files to ?ver=X.X.X")

if __name__ == '__main__':
    main()
