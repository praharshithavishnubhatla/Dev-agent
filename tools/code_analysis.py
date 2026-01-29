import ast
import os

_groq_client = None


def _get_groq_client():
    global _groq_client
    if _groq_client is not None:
        return _groq_client

    try:
        from groq import Groq
    except ImportError:
        return None

    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        return None

    _groq_client = Groq(api_key=api_key)
    return _groq_client


PUBLIC_API_FUNCTIONS = {
    "create_file",
    "create_folder",
    "rename_file",
    "rename_folder",
    "delete_path",
    "open_file",
    "preview_file",
    "run_project",
    "install_packages",
    "dead_code_in_file",
    "dead_code_detector",
    "code_intent_search",
    "llm_summarize_code",
}


def dead_code_in_file(file_path):
    file_path = os.path.abspath(os.path.expanduser(file_path))

    if not os.path.isfile(file_path):
        return []

    with open(file_path, "r", encoding="utf-8") as f:
        tree = ast.parse(f.read())

    defined_funcs = set()
    called_funcs = set()

    class Analyzer(ast.NodeVisitor):
        def visit_FunctionDef(self, node):
            if isinstance(getattr(node, "parent", None), ast.Module):
                defined_funcs.add(node.name)
            self.generic_visit(node)

        def visit_Call(self, node):
            if isinstance(node.func, ast.Name):
                called_funcs.add(node.func.id)
            self.generic_visit(node)

    for node in ast.walk(tree):
        for child in ast.iter_child_nodes(node):
            child.parent = node  # type: ignore[attr-defined]

    Analyzer().visit(tree)

    dead = defined_funcs - called_funcs
    dead = dead - PUBLIC_API_FUNCTIONS
    return sorted(dead)


def dead_code_detector(root="."):
    """Detect dead code across the project"""
    dead_code_map = {}
    
    # EXCLUDE common directories
    exclude_dirs = {
        'venv', 'env', '.venv', 'virtualenv',
        'node_modules', '.git', '__pycache__',
        '.tox', '.pytest_cache', 'build', 'dist',
        '.eggs', 'htmlcov', '.mypy_cache'
    }
    
    # Expand user path shortcuts
    root = _expand_path(root)
    
    for dirpath, dirnames, filenames in os.walk(root):
        # Skip excluded directories IN-PLACE
        dirnames[:] = [d for d in dirnames if d not in exclude_dirs]
        
        for filename in filenames:
            if not filename.endswith('.py'):
                continue
                
            path = os.path.join(dirpath, filename)
            
            try:
                dead = dead_code_in_file(path)
                if dead:
                    dead_code_map[path] = dead
            except (SyntaxError, UnicodeDecodeError):
                continue
    
    return dead_code_map


def code_intent_search(intent, root="."):
    """Search for code matching an intent"""
    # Expand user path shortcuts
    root = _expand_path(root)
    
    keywords = [k.lower() for k in intent.split()]
    matches = []

    for dirpath, _, filenames in os.walk(root):
        for file in filenames:
            if not file.endswith(".py"):
                continue

            path = os.path.join(dirpath, file)

            try:
                with open(path, "r", encoding="utf-8") as f:
                    content = f.read().lower()
                    if all(k in content for k in keywords):
                        matches.append(path)
            except Exception:
                continue

    return matches


def llm_summarize_code(file_path, function_name=None, style="concise"):
    """Summarize code using LLM"""
    client = _get_groq_client()
    if client is None:
        if not os.getenv("GROQ_API_KEY"):
            return (
                "Groq API key is not configured.\n\n"
                "Please set it using:\n"
                "export GROQ_API_KEY='your_api_key_here'"
            )
        return "Groq SDK not installed. Run: pip install groq"

    file_path = os.path.expanduser(file_path)
    file_path = os.path.abspath(file_path)

    if not os.path.isfile(file_path):
        return f"❌ File not found:\n{file_path}"

    with open(file_path, "r", encoding="utf-8") as f:
        source = f.read()

    tree = ast.parse(source)
    context = source[:4000]

    if function_name:
        for node in tree.body:
            if isinstance(node, ast.FunctionDef) and node.name == function_name:
                seg = ast.get_source_segment(source, node)
                if seg:
                    context = seg
                break
        else:
            return f"Function '{function_name}' not found in {file_path}"

    prompt = f"""
You are a senior software engineer.

Explain the following Python code in a {style} way.
Do not speculate. Only explain what is visible.

Code:
{context}
"""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2,
    )

    return response.choices[0].message.content.strip() # type: ignore


def _expand_path(path):
    """Expand common path shortcuts"""
    if not path or path == ".":
        return "."
    
    path_lower = path.lower().strip()
    
    # Common directory mappings
    shortcuts = {
        "desktop": "~/Desktop",
        "downloads": "~/Downloads",
        "documents": "~/Documents",
        "home": "~",
        "~": "~",
    }
    
    if path_lower in shortcuts:
        return os.path.expanduser(shortcuts[path_lower])
    
    # Handle paths starting with ~
    if path.startswith("~"):
        return os.path.expanduser(path)
    
    # Return absolute path
    return os.path.abspath(path)