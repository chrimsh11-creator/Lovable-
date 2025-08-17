import subprocess

def add_dependency(package: str):
    """Use this tool to add a dependency to the project."""
    try:
        subprocess.run(["pip", "install", package], check=True)
        return f"Package {package} added successfully."
    except subprocess.CalledProcessError as e:
        return f"Error adding package {package}: {e}"

def remove_dependency(package: str):
    """Use this tool to uninstall a package from the project."""
    try:
        subprocess.run(["pip", "uninstall", "-y", package], check=True)
        return f"Package {package} removed successfully."
    except subprocess.CalledProcessError as e:
        return f"Error removing package {package}: {e}"
