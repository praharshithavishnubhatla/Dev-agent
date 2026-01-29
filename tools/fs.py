import os
import shutil
import subprocess
import sys


def create_file(path, content=""):
    # Ensure parent directory exists
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)

    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

    return f"File created: {path}"


def create_folder(path):
    os.makedirs(path, exist_ok=True)
    return f"Folder created: {path}"


def rename_file(old_path, new_path):
    if not os.path.exists(old_path):
        return f"Source does not exist: {old_path}"

    parent = os.path.dirname(new_path)
    if parent:
        os.makedirs(parent, exist_ok=True)

    os.rename(old_path, new_path)
    return f"File renamed from {old_path} to {new_path}"


def rename_folder(old_path, new_path):
    if not os.path.exists(old_path):
        return f"Source does not exist: {old_path}"

    parent = os.path.dirname(new_path)
    if parent:
        os.makedirs(parent, exist_ok=True)

    os.rename(old_path, new_path)
    return f"Folder renamed from {old_path} to {new_path}"


def delete_path(path):
    if os.path.isfile(path):
        os.remove(path)
        return f"File deleted: {path}"

    if os.path.isdir(path):
        shutil.rmtree(path)
        return f"Folder deleted: {path}"

    return f"Path does not exist: {path}"


def open_file(path):
    if not os.path.exists(path):
        return f"File not found: {path}"

    ext = os.path.splitext(path)[1].lower()

    # Text-based files → read content
    if ext in [".txt", ".py", ".md", ".json", ".csv"]:
        try:
            with open(path, "r", encoding="utf-8") as f:
                return f.read()
        except Exception as e:
            return f"Unable to read file: {e}"

    # Binary / other files → open with OS default app
    try:
        if sys.platform == "darwin":  # macOS
            subprocess.run(["open", path], check=False)
        elif sys.platform == "win32":
            os.startfile(path)  # type: ignore
        else:  # Linux
            subprocess.run(["xdg-open", path], check=False)

        return f"Opened file using default application: {path}"
    except Exception as e:
        return f"Unable to open file: {e}"

def open_folder(path):
    if not os.path.isdir(path):
        return f"Folder not found: {path}"

    try:
        if sys.platform == "darwin":
            subprocess.run(["open", path], check=False)
        elif sys.platform == "win32":
            os.startfile(path)  # type: ignore
        else:
            subprocess.run(["xdg-open", path], check=False)

        return f"Opened folder using default application: {path}"
    except Exception as e:
        return f"Unable to open folder: {e}"

def preview_file(path, lines=20):
    try:
        preview = []
        with open(path, "r", encoding="utf-8") as f:
            for _ in range(lines):
                line = f.readline()
                if not line:
                    break
                preview.append(line)
        return "".join(preview)
    except FileNotFoundError:
        return f"File not found: {path}"
    except Exception as e:
        return f"Unable to preview file: {e}"


def _debug_unused_function():
    print("I am unused and should be detected as dead")
