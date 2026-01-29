SLOT_RULES = {

    # --------------------
    # CREATE FILE
    # --------------------
    "create_file": {
    "directory": {
        "allow_empty": False,
        "accept_any": True,
        "empty_prompt": "Where do you want to create the file?"
    },
    "filename": {
        "allow_empty": False,
        "empty_prompt": "What should be the file name?"
    }
},


    # --------------------
    # CREATE FOLDER
    # --------------------
    "create_folder": {
    "directory": {
        "allow_empty": False,
        # ✅ DO NOT validate here — resolution happens later
        "accept_any": True,
        "empty_prompt": "Where do you want to create the folder?"
    },
    "foldername": {
        "allow_empty": False,
        "empty_prompt": "What should be the folder name?"
    }
},


    # --------------------
    # OPEN FILE
    # --------------------
    "open_file": {
        "directory": {
            "allow_empty": False,
            "empty_prompt": "Please tell me where the file is located."
        },
        "filename": {
            "allow_empty": False,
            "empty_prompt": "Please provide the name of the file you want to open."
        }
    },

    # --------------------
    # DELETE FILE / FOLDER
    # --------------------
    "delete_path": {
        "directory": {
            "allow_empty": False,
            "empty_prompt": "Please tell me where the file or folder is located."
        },
        "name": {
            "allow_empty": False,
            "empty_prompt": "Please tell me the name of the file or folder to delete."
        }
    },

    # --------------------
    # RENAME FILE
    # --------------------
    "rename_file": {
        "old_directory": {
            "allow_empty": False,
            "empty_prompt": "Where is the file currently located?"
        },
        "old_name": {
            "allow_empty": False,
            "empty_prompt": "What is the current file name?"
        },
        "new_directory": {
            "allow_empty": False,
            "empty_prompt": "Where should the file be moved to?"
        },
        "new_name": {
            "allow_empty": False,
            "empty_prompt": "What should be the new file name?"
        }
    }
}
