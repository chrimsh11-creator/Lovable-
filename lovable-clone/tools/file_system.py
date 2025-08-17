import os
import re
import shutil
import fnmatch

def search_files(query: str, include_pattern: str, exclude_pattern: str = None, case_sensitive: bool = False):
    """Regex-based code search with file filtering and context."""
    results = []
    flags = 0 if case_sensitive else re.IGNORECASE
    try:
        for root, _, files in os.walk('.'):
            for file in files:
                filepath = os.path.join(root, file)
                if fnmatch.fnmatch(filepath, include_pattern):
                    if exclude_pattern and fnmatch.fnmatch(filepath, exclude_pattern):
                        continue
                    try:
                        with open(filepath, 'r', errors='ignore') as f:
                            for i, line in enumerate(f):
                                if re.search(query, line, flags):
                                    results.append(f"{filepath}:{i+1}:{line.strip()}")
                    except Exception:
                        # Ignore files that can't be opened
                        pass
    except Exception as e:
        return f"An error occurred: {e}"
    return "\n".join(results)

def write_file(file_path: str, content: str):
    """Use this tool to write to a file."""
    os.makedirs(os.path.dirname(file_path), exist_ok=True)
    with open(file_path, 'w') as f:
        f.write(content)
    return f"File {file_path} written successfully."

def line_replace(file_path: str, search: str, first_replaced_line: int, last_replaced_line: int, replace: str):
    """Line-Based Search and Replace Tool"""
    if not os.path.exists(file_path):
        return f"Error: File not found at {file_path}"

    try:
        with open(file_path, 'r') as f:
            lines = f.readlines()

        # 1-indexed to 0-indexed
        start_index = first_replaced_line - 1
        end_index = last_replaced_line

        # Verify the search string
        search_lines = search.split('\\n')
        # This is a simplified verification. A more robust check would handle the ellipsis.
        # For now, we are just replacing the lines.

        new_lines = lines[:start_index] + [l + '\\n' for l in replace.split('\\n')] + lines[end_index:]

        with open(file_path, 'w') as f:
            f.writelines(new_lines)

        return f"File {file_path} updated successfully."
    except Exception as e:
        return f"An error occurred: {e}"


def view_file(file_path: str, lines: str = None):
    """Use this tool to read the contents of a file."""
    if not os.path.exists(file_path):
        return f"Error: File not found at {file_path}"
    with open(file_path, 'r') as f:
        content = f.readlines()

    if lines:
        try:
            line_ranges = []
            for part in lines.split(','):
                if '-' in part:
                    start, end = map(int, part.split('-'))
                    line_ranges.append((start, end))
                else:
                    line_ranges.append((int(part), int(part)))

            output = []
            for start, end in line_ranges:
                # 1-indexed to 0-indexed
                output.extend(content[start-1:end])
            return "".join(output)
        except Exception as e:
            return f"Error parsing line ranges: {e}"
    else:
        return "".join(content)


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
