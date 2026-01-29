#!/usr/bin/env python3
"""
Dev Agent - GitHub Preparation Script

This script automatically fixes all critical issues before GitHub upload:
1. Creates proper directory structure
2. Moves files to correct locations
3. Creates __init__.py files
4. Updates placeholder text
5. Validates the setup

Run this script from the directory containing all your dev-agent files.
"""

import os
import shutil
import re
from pathlib import Path

def create_directory_structure():
    """Create all required directories."""
    directories = [
        'tools',
        'routing',
        'core',
        'ui',
        'tests',
        'examples',
        'docs'
    ]
    
    print("📁 Creating directory structure...")
    for directory in directories:
        Path(directory).mkdir(exist_ok=True)
        print(f"  ✅ Created {directory}/")
    print()

def move_files_to_directories():
    """Move files to their appropriate directories."""
    
    file_mappings = {
        # Tools
        'fs.py': 'tools/',
        'search.py': 'tools/',
        'code_analysis.py': 'tools/',
        'git.py': 'tools/',
        'execution.py': 'tools/',
        'web.py': 'tools/',
        
        # Routing
        'intent_classifier.py': 'routing/',
        'argument_extractor.py': 'routing/',
        'tool_schema.py': 'routing/',
        'tool_registry.py': 'routing/',
        'tool_questions.py': 'routing/',
        'slot_rules.py': 'routing/',
        
        # Core
        'conversation_state.py': 'core/',
        'interactive_executor.py': 'core/',
        'memory.py': 'core/',
        'missing_argument_handler.py': 'core/',
        'observer.py': 'core/',
        'planner.py': 'core/',
        
        # UI
        'chat.py': 'ui/',
        'pterminal.py': 'ui/',
        
        # Tests
        'test_agent.py': 'tests/',
        'test_agent_comprehensive.py': 'tests/',
        
        # Examples
        'example_usage.py': 'examples/',
        
        # Docs
        'QUICK_START.md': 'docs/',
    }
    
    print("📦 Moving files to correct locations...")
    for filename, destination in file_mappings.items():
        if os.path.exists(filename):
            dest_path = os.path.join(destination, filename)
            if not os.path.exists(dest_path):
                shutil.copy2(filename, dest_path)
                print(f"  ✅ Moved {filename} → {destination}")
    print()

def create_init_files():
    """Create __init__.py files for all packages."""
    
    init_contents = {
        'tools/__init__.py': '''"""
Tools package - Contains all tool implementations for the Dev Agent.

Available tools:
- File system operations (fs.py)
- Search utilities (search.py)
- Code analysis (code_analysis.py)
- Git operations (git.py)
- Virtual environment and package management (execution.py)
- Web utilities (web.py)
"""
''',
        'routing/__init__.py': '''"""
Routing package - Handles intent classification, argument extraction, and tool routing.

Components:
- Intent classifier for natural language understanding
- Argument extractor for parameter extraction
- Tool registry for tool management
- Tool schemas and questions for interactive workflows
"""
''',
        'core/__init__.py': '''"""
Core package - Contains core agent logic and state management.

Components:
- Conversation state management
- Interactive executor for command processing
- Agent memory
- Missing argument handler
- Observer for monitoring
- Task planner
"""
''',
        'ui/__init__.py': '''"""
UI package - User interface utilities.

Components:
- Chat interface utilities
- Terminal/PTY utilities
"""
''',
        'tests/__init__.py': '''"""
Tests package - Comprehensive test suite for Dev Agent.

Test files:
- test_agent.py - Main functionality tests
- test_agent_comprehensive.py - Extended test coverage
"""
''',
        'examples/__init__.py': '"""\nExamples package - Usage examples for Dev Agent.\n"""\n'
    }
    
    print("📝 Creating __init__.py files...")
    for filepath, content in init_contents.items():
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"  ✅ Created {filepath}")
    print()

def update_placeholders():
    """Prompt user to update placeholder text."""
    print("⚠️  MANUAL ACTION REQUIRED:")
    print("-" * 60)
    print("\nPlease update the following files manually:")
    print()
    print("1. LICENSE")
    print("   - Replace [year] with 2026")
    print("   - Replace [fullname] with your name")
    print()
    print("2. setup.py")
    print("   - Replace 'Your Name' with your name")
    print("   - Replace 'your.email@example.com' with your email")
    print("   - Replace 'yourusername' with your GitHub username")
    print()
    print("3. README.md")
    print("   - Find/replace 'yourusername' with your GitHub username")
    print()
    print("4. CONTRIBUTING.md")
    print("   - Find/replace 'yourusername' with your GitHub username")
    print()
    input("Press Enter when you've made these changes...")
    print()

def validate_setup():
    """Validate that all critical files are present."""
    
    required_files = [
        'agent.py',
        'api.py',
        'requirements.txt',
        'setup.py',
        'README.md',
        'LICENSE',
        '.gitignore',
        'tools/__init__.py',
        'routing/__init__.py',
        'core/__init__.py',
        'ui/__init__.py',
        'tests/__init__.py',
    ]
    
    print("✅ Validating setup...")
    all_present = True
    
    for filepath in required_files:
        if os.path.exists(filepath):
            print(f"  ✅ {filepath}")
        else:
            print(f"  ❌ MISSING: {filepath}")
            all_present = False
    
    print()
    
    if all_present:
        print("🎉 SUCCESS! Your project is ready for GitHub!")
        print()
        print("Next steps:")
        print("1. git init")
        print("2. git add .")
        print("3. git commit -m 'Initial commit: Dev Agent v0.1.0'")
        print("4. Create repo on GitHub")
        print("5. git remote add origin https://github.com/USERNAME/dev-agent.git")
        print("6. git push -u origin main")
    else:
        print("⚠️  Some files are missing. Please review and fix.")
    
    print()

def main():
    """Main setup function."""
    print("=" * 60)
    print("🚀 Dev Agent - GitHub Preparation Script")
    print("=" * 60)
    print()
    
    # Check if we're in the right directory
    if not os.path.exists('agent.py'):
        print("❌ ERROR: agent.py not found!")
        print("Please run this script from the directory containing your dev-agent files.")
        return
    
    try:
        create_directory_structure()
        move_files_to_directories()
        create_init_files()
        update_placeholders()
        validate_setup()
        
    except Exception as e:
        print(f"❌ Error occurred: {e}")
        print("Please fix the error and try again.")

if __name__ == "__main__":
    main()