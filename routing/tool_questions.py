# routing/tool_questions.py

TOOL_QUESTIONS = {

    # --------------------
    # FILE CREATION
    # --------------------
    "create_file": {
        "directory": "Where do you want to create the file? (Desktop / Downloads / full path)",
        "filename": "What should be the file name? (e.g., test.py)",
    },

    "create_folder": {
        "directory": "Where do you want to create the folder?",
        "foldername": "What should be the folder name?"
    },

    # --------------------
    # RENAME
    # --------------------
    "rename_file": {
    "old_directory": "Where is the file or folder currently located?",
    "old_name": "What is the current name?",
    "new_directory": "Where should it be moved to?",
    "new_name": "What should be the new name?"
},


    # --------------------
    # DELETE
    # --------------------
    "delete_path": {
    "directory": "Where is the file or folder located?",
    "name": "What is the exact name of the file or folder you want to delete?"
},


    # --------------------
    # FILE OPEN / PREVIEW
    # --------------------
    "open_file": {
        "directory": "Where is the file located?",
        "filename": "What is the file name?"
    },

    "preview_file": {
        "directory": "Where is the file located?",
        "filename": "What is the file name?"
    },

    "open_folder": {
    "directory": "Where is the folder located?",
    "foldername": "What is the folder name?"
},

    # --------------------
    # CODE ANALYSIS
    # --------------------
    "dead_code_in_file": {
        "file_path": "Which Python file should I analyze for dead code?"
    },

    "code_intent_search": {
        "intent": "What kind of functionality are you looking for in the code?"
    },

    "llm_summarize_code": {
        "file_path": "Which file should I explain?",
        "function_name": "Do you want to explain a specific function? (optional)",
        "style": "What style do you want? (concise / detailed / beginner)"
    },

    # --------------------
    # EXECUTION
    # --------------------
    "create_virtualenv": {
        "project_path": "Which folder should I create the virtual environment in?"
    },

    "install_packages": {
    "packages": "Which package(s) should I install? (e.g., requests fastapi)",
    "project_path": "Which project folder should I install them into?"
},
    # --------------------
    # GIT 
    # --------------------
"git_last_commits": {
    "limit": "How many recent commits should I show?"
},
"git_status": {
    "project_name": "Which project folder should I check git status for?"
},
# --------------------
# SEARCH QUESTIONS
# --------------------
"search_files_by_name": {
        "keyword": "What file name should I search for?"
    },

    "search_files_by_extension": {
        "extension": "Which file extension? (e.g., .png)"
    },

    "search_files_by_content": {
        "keyword": "What text should I search for inside files?"
    },

    "list_recent_files": {
        "limit": "How many recent files should I show?"
    },

    # --------------------
    # WEB
    # --------------------

    "fetch_url": {
        "url": "Which URL should I fetch?"
    },
    "open_web_search": {
    "query": "What should I search for on the web?"
    }


}
