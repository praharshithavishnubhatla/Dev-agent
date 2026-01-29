import os

def list_files(root="."):
    root = os.path.expanduser(root)
    files = []
    for dirpath, _, filenames in os.walk(root):
        for file in filenames:
            files.append(os.path.join(dirpath, file))
    return files


def list_recent_files(root=".", limit=10):
    root = _expand_path(root)
    files = list_files(root)
    files.sort(key=lambda x: os.path.getmtime(x), reverse=True)
    return files[:limit]


def search_files_by_name(keyword, root="."):
    root = _expand_path(root)
    keyword = keyword.lower()
    return [
        f for f in list_files(root)
        if keyword in os.path.basename(f).lower()
    ]
def _expand_path(path):
    """Expand common path shortcuts"""
    path_lower = path.lower()
    
    # Common directory mappings
    shortcuts = {
        "desktop": "~/Desktop",
        "downloads": "~/Downloads",
        "documents": "~/Documents",
        "home": "~",
        ".": ".",
    }
    
    if path_lower in shortcuts:
        return os.path.expanduser(shortcuts[path_lower])
    
    # Handle paths starting with ~
    if path.startswith("~"):
        return os.path.expanduser(path)
    
    return path

def search_files_by_extension(extension, root="."):
    root = _expand_path(root)
    if not extension.startswith("."):
        extension = "." + extension

    return [
        f for f in list_files(root)
        if f.lower().endswith(extension.lower())
    ]


def search_files_by_content(keyword, root="."):
    root = _expand_path(root)
    keyword = keyword.lower()
    matches = []

    for file in list_files(root):
        try:
            with open(file, "r", encoding="utf-8", errors="ignore") as f:
                if keyword in f.read().lower():
                    matches.append(file)
        except Exception:
            continue

    return matches
