TOOL_SCHEMAS = {

    # ---------- CREATE ----------
    "create_file": {
        "required": ["directory", "filename"]
    },
    "create_folder": {
        "required": ["directory", "foldername"]
    },

    # ---------- RENAME ----------
    "rename_file": {
        "required": ["old_directory", "old_name", "new_directory", "new_name"]
    },

    # ---------- PREVIEW ----------
    "preview_file": {
        "required": ["directory", "filename"]
    },

    # ---------- DELETE ----------
    "delete_path": {
        "required": ["directory", "name"]
    },

    # ---------- OPEN ----------
    "open_file": {
        "required": ["directory", "filename"]
    },
    "open_folder": {
    "required": ["directory", "foldername"]
},


    # ---------- CODE ANALYSIS ----------
    "dead_code_in_file": {
        "required": ["file_path"]
    },
    "dead_code_detector": {
        "required": []
    },
    "code_intent_search": {
        "required": ["intent"]
    },

    # ---------- LLM ----------
    "llm_summarize_code": {
        "required": ["file_path"],
        "optional": {
            "function_name": None,
            "style": "concise"
        }
    },

    # ---------- EXECUTION ----------
    "create_virtualenv": {
    "required": ["project_path"]
},

    "install_packages": {
    "required": ["packages", "project_path"]
},
# Git tools
"git_status": {
    "required": []
},
"git_last_commits": {
    "required": [],
    "optional": {
        "limit": 5
    }
},
# --------------------
# SEARCH TOOLS
# --------------------
    "search_files_by_name": {"required": ["keyword"]},
    "search_files_by_extension": {"required": ["extension"]},
    "search_files_by_content": {"required": ["keyword"]},
    "list_recent_files": {
        "required": [],
        "optional": {"limit": 10}
    },

    # ---------- WEB ----------
    "fetch_url": {
        "required": ["url"]
    },
    "open_web_search": {
    "required": ["query"]
    }


}