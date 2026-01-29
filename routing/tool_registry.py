# routing/tool_registry.py

from tools.fs import (
    create_file,
    create_folder,
    rename_file,
    delete_path,
    open_file,
    preview_file,
    open_folder
)

from tools.code_analysis import (
    dead_code_in_file,
    dead_code_detector,
    code_intent_search,
    llm_summarize_code,
)

from tools.execution import (
    create_virtualenv,
    install_packages,
)
from tools.git import (
    git_status,
    git_last_commits
)
from tools.search import (
    list_recent_files,
    search_files_by_name,
    search_files_by_extension,
    search_files_by_content,
)
from tools.web import (
    fetch_url,
    open_web_search
)

# Central registry for all tools
TOOL_REGISTRY = {

    # --------------------
    # FILESYSTEM
    # --------------------
    "create_file": create_file,
    "create_folder": create_folder,
    "rename_file": rename_file,
    "delete_path": delete_path,
    "open_file": open_file,
    "preview_file": preview_file,
    "open_folder": open_folder,

    # --------------------
    # CODE ANALYSIS
    # --------------------
    "dead_code_in_file": dead_code_in_file,
    "dead_code_detector": dead_code_detector,
    "code_intent_search": code_intent_search,
    "llm_summarize_code": llm_summarize_code,

    # --------------------
    # EXECUTION
    # --------------------
    "create_virtualenv": create_virtualenv,
    "install_packages": install_packages,

    # --------------------
    # GIT
    # --------------------
    "git_status": git_status,
    "git_last_commits": git_last_commits,
    
    # --------------------
    # SEARCH
    # --------------------
    "list_recent_files": list_recent_files,
    "search_files_by_name": search_files_by_name,
    "search_files_by_extension": search_files_by_extension,
    "search_files_by_content": search_files_by_content,

    # --------------------
    # WEB
    # --------------------
    "fetch_url": fetch_url,
    "open_web_search": open_web_search

}
