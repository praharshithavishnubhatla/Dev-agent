"""
Dev Agent - Example Usage

This file demonstrates common use cases and patterns for using the Dev Agent.
"""

# Example 1: File Operations
"""
🧠 You: create a file called todo.txt on desktop
🤖 Agent: ✅ File created at `/Users/you/Desktop/todo.txt`

🧠 You: open todo.txt
🤖 Agent: 📄 Opening file `/Users/you/Desktop/todo.txt`

🧠 You: rename todo.txt to tasks.txt
🤖 Agent: ✅ File renamed successfully

🧠 You: delete tasks.txt
🤖 Agent: 🗑️ Deleted `/Users/you/Desktop/tasks.txt`
"""

# Example 2: Search Operations
"""
🧠 You: find files named config
🤖 Agent: Found 3 files:
         - /Users/you/project1/config.py
         - /Users/you/project2/config.json
         - /Users/you/.config/settings

🧠 You: search for files containing "TODO"
🤖 Agent: Found 12 files with "TODO":
         - /Users/you/project/main.py
         - /Users/you/project/utils.py
         ...

🧠 You: find .py files
🤖 Agent: Found 45 Python files:
         - /Users/you/project/agent.py
         - /Users/you/project/tools/fs.py
         ...

🧠 You: show me recent files
🤖 Agent: 10 most recent files:
         1. /Users/you/Downloads/report.pdf (2 minutes ago)
         2. /Users/you/Documents/notes.txt (1 hour ago)
         ...
"""

# Example 3: Code Analysis
"""
🧠 You: find dead code in my project
🤖 Agent: 🧠 Dead code report:
         {
           '/Users/you/project/utils.py': ['old_helper', 'unused_func'],
           '/Users/you/project/legacy.py': ['deprecated_method']
         }

🧠 You: explain main.py
🤖 Agent: 🧠 LLM Code Summary — main.py
         --------------------------------------------------
         
         This is the main entry point for the application.
         It sets up the argument parser, initializes the
         configuration, and starts the main event loop.
         
         Key functions:
         - parse_args(): Handles command-line arguments
         - initialize(): Sets up the application state
         - main_loop(): Runs the core application logic

🧠 You: explain function parse_args in main.py detailed
🤖 Agent: 🧠 LLM Code Summary — main.py
         --------------------------------------------------
         
         [Detailed explanation of the parse_args function]
"""

# Example 4: Virtual Environment & Packages
"""
🧠 You: create virtualenv in myproject
🤖 Agent: ✅ Virtual environment created successfully!
         
         📂 Location: /Users/you/Downloads/myproject/venv
         
         ▶️ To activate:
            cd "/Users/you/Downloads/myproject"
            source venv/bin/activate

🧠 You: install requests fastapi uvicorn in myproject
🤖 Agent: 📦 Installing packages: requests, fastapi, uvicorn
         
         Result:
         Successfully installed requests-2.31.0
         Successfully installed fastapi-0.104.1
         Successfully installed uvicorn-0.24.0
"""

# Example 5: Git Operations
"""
🧠 You: git status
🤖 Agent: On branch main
         Your branch is up to date with 'origin/main'.
         
         Changes not staged for commit:
           modified:   agent.py
           modified:   tools/fs.py

🧠 You: show last 5 commits
🤖 Agent: a1b2c3d Fix bug in path resolution
         e4f5g6h Add web search functionality
         i7j8k9l Update documentation
         m1n2o3p Refactor intent classifier
         q4r5s6t Initial commit
"""

# Example 6: Web Integration
"""
🧠 You: search web for python best practices
🤖 Agent: 🌀 Opened browser search for: python best practices

🧠 You: fetch url https://api.example.com/data
🤖 Agent: {
           "status": "success",
           "data": [...]
         }
"""

# Example 7: Complex Workflows
"""
# Scenario: Setting up a new Python project

🧠 You: create folder my_api_project on desktop
🤖 Agent: ✅ Folder created at `/Users/you/Desktop/my_api_project`

🧠 You: create virtualenv in my_api_project
🤖 Agent: ✅ Virtual environment created successfully!

🧠 You: install fastapi uvicorn sqlalchemy in my_api_project
🤖 Agent: 📦 Installing packages: fastapi, uvicorn, sqlalchemy
         Result: [installation output]

🧠 You: create main.py on desktop/my_api_project
🤖 Agent: ✅ File created at `/Users/you/Desktop/my_api_project/main.py`

# Scenario: Code review and cleanup

🧠 You: find dead code in my_api_project
🤖 Agent: 🧠 Dead code report: {...}

🧠 You: search for files containing "TODO"
🤖 Agent: Found 3 files with TODO: [...]

🧠 You: explain models.py
🤖 Agent: 🧠 LLM Code Summary — models.py [explanation]
"""

# Tips and Best Practices
"""
1. Path Shortcuts:
   - Use "desktop", "downloads", "documents" instead of full paths
   - The agent will resolve them automatically

2. Natural Language:
   - "create file" or "create a file" both work
   - "find" and "search" are interchangeable
   - Be conversational!

3. Context Awareness:
   - The agent remembers your last command
   - It will ask clarifying questions when needed
   - You can say "yes" or "no" for confirmations

4. File Extensions:
   - "create test.py" automatically infers it's a file
   - "create myproject" without extension creates a folder

5. LLM Features:
   - Set GROQ_API_KEY environment variable
   - Use "explain", "summarize", or "describe" for code
   - Add "detailed" or "beginner" for different explanation styles

6. Batch Operations:
   - Install multiple packages: "install requests pandas numpy"
   - The agent handles lists naturally

7. Search Scope:
   - Searches in common directories by default
   - Configure SEARCH_ROOTS for your workspace
"""

if __name__ == "__main__":
    print("This file contains example usage patterns.")
    print("Run 'python agent.py' to start the Dev Agent.")
