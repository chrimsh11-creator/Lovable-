import subprocess

def add_dependency(package: str):
    """Use this tool to add a dependency to the project. The dependency should be a valid npm package name."""
    try:
        subprocess.run(["npm", "install", package], check=True)
        return f"Package {package} added successfully."
    except subprocess.CalledProcessError as e:
        return f"Error adding package {package}: {e}"
    except FileNotFoundError:
        return "Error: npm is not installed or not in your PATH. Please install Node.js and npm."


def remove_dependency(package: str):
    """Use this tool to uninstall a package from the project."""
    try:
        subprocess.run(["npm", "uninstall", package], check=True)
        return f"Package {package} removed successfully."
    except subprocess.CalledProcessError as e:
        return f"Error removing package {package}: {e}"
    except FileNotFoundError:
        return "Error: npm is not installed or not in your PATH. Please install Node.js and npm."
