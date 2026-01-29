import os
import subprocess
import sys

def create_virtualenv(project_path):
    project_path = project_path.strip()

    # Resolve project path
    if project_path.startswith("/"):
        resolved = project_path
    elif os.path.isdir(os.path.expanduser(f"~/Downloads/{project_path}")):
        resolved = os.path.expanduser(f"~/Downloads/{project_path}")
    elif os.path.isdir(project_path):
        resolved = os.path.abspath(project_path)
    else:
        return f"❌ Folder does not exist: {project_path}"

    venv_path = os.path.join(resolved, "venv")

    if os.path.exists(venv_path):
        return f"⚠️ Virtual environment already exists at {venv_path}"

    try:
        subprocess.run(
            [sys.executable, "-m", "venv", venv_path],
            check=True
        )
    except Exception as e:
        return f"❌ Failed to create virtualenv: {e}"

    return (
        f"✅ Virtual environment created successfully!\n\n"
        f"📂 Location: {venv_path}\n\n"
        f"▶️ To activate:\n"
        f"   cd \"{resolved}\"\n"
        f"   source venv/bin/activate"
    )



def install_packages(packages, project_path):
        # ✅ TEST SAFE MODE (prevents real pip install)
    if os.environ.get("DEV_AGENT_SAFE_MODE") == "1":
        return f"🧪 [SAFE MODE] Installed packages: {', '.join(packages)}"

    if isinstance(packages, str):
        packages = [packages]

    venv_python = os.path.join(project_path, "venv", "bin", "python")

    if not os.path.exists(venv_python):
        return f"❌ Virtualenv not found at {venv_python}"

    if not os.access(venv_python, os.X_OK):
        return f"❌ Virtualenv python not executable: {venv_python}"

    if os.environ.get("DEV_AGENT_SAFE_MODE") == "1":
        return f"🧪 [SAFE MODE] Would install {', '.join(packages)} in {project_path}"

    results = {}
    for pkg in packages:
        result = subprocess.run(
            [venv_python, "-m", "pip", "install", pkg],
            capture_output=True,
            text=True
        )
        results[pkg] = result.stdout or result.stderr

    return results
