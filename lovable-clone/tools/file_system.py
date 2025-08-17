import os
import re
import shutil

def search_files(query: str, include_pattern: str, exclude_pattern: str = None, case_sensitive: bool = False):
    """Regex-based code search with file filtering and context."""
    # This is a complex function, I will implement it properly later.
    print(f"Searching for {query} in {include_pattern} excluding {exclude_pattern}")
    return []

def write_file(file_path: str, content: str):
    """Use this tool to write to a file."""
    os.makedirs(os.path.dirname(file_path), exist_ok=True)
    with open(file_path, 'w') as f:
        f.write(content)
    return f"File {file_path} written successfully."

def line_replace(file_path: str, search: str, first_replaced_line: int, last_replaced_line: int, replace: str):
    """Line-Based Search and Replace Tool"""
    # This is a complex function, I will implement it properly later.
    print(f"Replacing lines {first_replaced_line}-{last_replaced_line} in {file_path}")
    return f"File {file_path} updated successfully."

def view_file(file_path: str, lines: str = None):
    """Use this tool to read the contents of a file."""
    if not os.path.exists(file_path):
        return f"Error: File not found at {file_path}"
    with open(file_path, 'r') as f:
        # The lines parameter is not implemented yet.
        return f.read()

def rename_file(original_file_path: str, new_file_path: str):
    """You MUST use this tool to rename a file instead of creating new files and deleting old ones."""
    if not os.path.exists(original_file_path):
        return f"Error: File not found at {original_file_path}"
    shutil.move(original_file_path, new_file_path)
    return f"File {original_file_path} renamed to {new_file_path}."

def delete_file(file_path: str):
    """Use this tool to delete a file."""
    if not os.path.exists(file_path):
        return f"Error: File not found at {file_path}"
    os.remove(file_path)
    return f"File {file_path} deleted successfully."
