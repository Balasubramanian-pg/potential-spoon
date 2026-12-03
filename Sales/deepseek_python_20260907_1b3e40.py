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
        if re.match(r'^##\s+', line)
    ]

    if not heading_indices:
        print("No ## heading 2 found. Nothing to do.")
        return

    # Extract chapter number from the file name (e.g., "05." -> 5)
    base_name = os.path.basename(file_path)
    base_name_no_ext = os.path.splitext(base_name)[0]
    match = re.match(r'^(\d+)\.', base_name_no_ext)
    if match:
        chapter_display = str(int(match.group(1)))   # "05" -> "5"
    else:
        chapter_display = "0"   # fallback if no leading number

    # Create output folder: same directory as file, named after the file (without .md)
    output_dir = os.path.join(os.path.dirname(file_path), base_name_no_ext)
    os.makedirs(output_dir, exist_ok=True)

    # Split into sections and create files
    for i, start_idx in enumerate(heading_indices):
        # Determine where this section ends (next heading or EOF)
        end_idx = heading_indices[i + 1] if i + 1 < len(heading_indices) else len(lines)
        section_lines = lines[start_idx:end_idx]

        # Extract heading text from the first line
        heading_line = section_lines[0]
        heading_match = re.match(r'^##\s+(.*)$', heading_line)
        if not heading_match:
            continue   # shouldn't happen
        heading_text = heading_match.group(1).strip()

        # Build safe filename
        safe_heading = sanitize_filename(heading_text)
        section_num = i + 1
        new_filename = f"{chapter_display}.{section_num} {safe_heading}.md"
        new_filepath = os.path.join(output_dir, new_filename)

        # Write the section content
        with open(new_filepath, 'w', encoding='utf-8') as f_out:
            f_out.writelines(section_lines)

        print(f"Created: {new_filepath}")

        # Git add & commit this single file
        try:
            subprocess.check_call(['git', 'add', new_filepath])
            commit_msg = f"Add {new_filename}"
            subprocess.check_call(['git', 'commit', '-m', commit_msg])
            print(f"Committed: {new_filename}")
        except subprocess.CalledProcessError as e:
            print(f"Git error while processing {new_filename}: {e}")
            # You may choose to abort or continue; we continue here.

    print("\nAll done.")

if __name__ == "__main__":
    main()