import subprocess
import os

def git_status(project_path="."):
    result = subprocess.run(
        ["git", "status"],
        cwd=project_path,
        capture_output=True,
        text=True
    )
    return result.stdout or result.stderr


def git_last_commits(limit=5, project_path="."):
    result = subprocess.run(
        ["git", "log", f"-{limit}", "--oneline"],
        cwd=project_path,
        capture_output=True,
        text=True
    )
    return result.stdout or result.stderr
