"""
Split a markdown file into multiple files, one per ## heading 2. Each new file is placed in a folder named after the original file, numbered as <chapter>.<subsection> <heading>.md, and committed separately.
"""

import os
import re
import sys
import subprocess

def sanitize_filename(name: str) -> str:
    """Remove characters that are invalid in filenames on common OSes."""
    # Replace invalid Windows characters (and slashes) with nothing
    name = re.sub(r'[<>:"/\\|?*]', '', name)
    # Collapse multiple spaces and trim
    name = re.sub(r'\s+', ' ', name).strip()
    return name

def main():
    if len(sys.argv) != 2:
        print("Usage: python split_markdown.py <markdown_file_path>")
        sys.exit(1)

    file_path = sys.argv[1]
    if not os.path.isfile(file_path):
        print(f"Error: '{file_path}' not found.")
        sys.exit(1)

    # Read the whole file
    with open(file_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    # Find all line indices that start with '## ' (level‑2 heading)
    heading_indices = [
        i for i, line in enumerate(lines)
        if re.match(r