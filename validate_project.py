#!/usr/bin/env python3
"""
Dev Agent - Final Pre-Upload Validation Script

This script performs a comprehensive check of your entire project before GitHub upload.
It validates:
- File structure and organization
- Python syntax and imports
- Dependencies and requirements
- Documentation completeness
- Configuration files
- No placeholder text
- Code quality metrics

Run this from your project root directory.
"""

import os
import sys
import ast
import re
from pathlib import Path
from typing import List, Tuple, Dict

# ANSI color codes for pretty output
class Colors:
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BLUE = '\033[94m'
    BOLD = '\033[1m'
    END = '\033[0m'

def print_header(text: str):
    """Print a formatted header."""
    print(f"\n{Colors.BOLD}{Colors.BLUE}{'=' * 80}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.BLUE}{text.center(80)}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.BLUE}{'=' * 80}{Colors.END}\n")

def print_section(text: str):
    """Print a section header."""
    print(f"\n{Colors.BOLD}{text}{Colors.END}")
    print(f"{'-' * 80}")

def print_success(text: str):
    """Print success message."""
    print(f"{Colors.GREEN}✅ {text}{Colors.END}")

def print_warning(text: str):
    """Print warning message."""
    print(f"{Colors.YELLOW}⚠️  {text}{Colors.END}")

def print_error(text: str):
    """Print error message."""
    print(f"{Colors.RED}❌ {text}{Colors.END}")

def print_info(text: str):
    """Print info message."""
    print(f"{Colors.BLUE}ℹ️  {text}{Colors.END}")


class ProjectValidator:
    def __init__(self):
        self.errors = []
        self.warnings = []
        self.successes = []
        self.score = 0
        self.max_score = 0
        
    def add_error(self, msg: str):
        self.errors.append(msg)
        
    def add_warning(self, msg: str):
        self.warnings.append(msg)
        
    def add_success(self, msg: str):
        self.successes.append(msg)
        self.score += 1
        
    def add_check(self):
        self.max_score += 1

    def check_directory_structure(self) -> bool:
        """Validate the project directory structure."""
        print_section("📁 DIRECTORY STRUCTURE")
        
        required_dirs = {
            'tools': 'Tool implementations',
            'routing': 'Intent routing and classification',
            'core': 'Core agent logic',
            'ui': 'User interface utilities',
            'tests': 'Test suite',
        }
        
        optional_dirs = {
            'examples': 'Usage examples',
            'docs': 'Additional documentation',
        }
        
        all_good = True
        
        for dir_name, description in required_dirs.items():
            self.add_check()
            if os.path.isdir(dir_name):
                print_success(f"{dir_name}/ - {description}")
                self.add_success(f"Directory {dir_name}/ exists")
            else:
                print_error(f"MISSING: {dir_name}/ - {description}")
                self.add_error(f"Directory {dir_name}/ is missing")
                all_good = False
        
        for dir_name, description in optional_dirs.items():
            if os.path.isdir(dir_name):
                print_info(f"{dir_name}/ - {description} (optional)")
        
        return all_good

    def check_required_files(self) -> bool:
        """Check for all required files."""
        print_section("📄 REQUIRED FILES")
        
        required_files = {
            # Root files
            'agent.py': 'Main entry point',
            'README.md': 'Project documentation',
            'LICENSE': 'License file',
            'requirements.txt': 'Python dependencies',
            'setup.py': 'Package setup',
            '.gitignore': 'Git ignore rules',
            
            # Package __init__ files
            'tools/__init__.py': 'Tools package init',
            'routing/__init__.py': 'Routing package init',
            'core/__init__.py': 'Core package init',
            'ui/__init__.py': 'UI package init',
            'tests/__init__.py': 'Tests package init',
        }
        
        all_good = True
        
        for filepath, description in required_files.items():
            self.add_check()
            if os.path.exists(filepath):
                print_success(f"{filepath} - {description}")
                self.add_success(f"File {filepath} exists")
            else:
                print_error(f"MISSING: {filepath} - {description}")
                self.add_error(f"File {filepath} is missing")
                all_good = False
        
        return all_good

    def check_python_syntax(self) -> bool:
        """Validate Python syntax in all .py files."""
        print_section("🐍 PYTHON SYNTAX VALIDATION")
        
        python_files = []
        for root, dirs, files in os.walk('.'):
            # Skip virtual environments and cache
            dirs[:] = [d for d in dirs if d not in {
                'venv', 'env', '.venv', '__pycache__', '.git', 
                'node_modules', '.pytest_cache'
            }]
            
            for file in files:
                if file.endswith('.py'):
                    python_files.append(os.path.join(root, file))
        
        all_good = True
        syntax_errors = []
        
        for filepath in python_files:
            self.add_check()
            try:
                with open(filepath, 'r', encoding='utf-8') as f:
                    ast.parse(f.read(), filename=filepath)
                self.add_success(f"Syntax valid: {filepath}")
            except SyntaxError as e:
                print_error(f"Syntax error in {filepath}: {e}")
                self.add_error(f"Syntax error in {filepath}")
                syntax_errors.append((filepath, str(e)))
                all_good = False
        
        if all_good:
            print_success(f"All {len(python_files)} Python files have valid syntax")
        else:
            print_error(f"{len(syntax_errors)} files have syntax errors")
        
        return all_good

    def check_dependencies(self) -> bool:
        """Check requirements.txt for completeness."""
        print_section("📦 DEPENDENCIES")
        
        required_packages = {
            'requests': 'HTTP library',
            'groq': 'LLM integration (optional)',
            'fastapi': 'Web API framework',
            'pydantic': 'Data validation',
            'uvicorn': 'ASGI server',
        }
        
        self.add_check()
        if not os.path.exists('requirements.txt'):
            print_error("requirements.txt not found")
            self.add_error("Missing requirements.txt")
            return False
        
        with open('requirements.txt', 'r') as f:
            requirements = f.read().lower()
        
        all_good = True
        
        for package, description in required_packages.items():
            self.add_check()
            if package in requirements:
                print_success(f"{package} - {description}")
                self.add_success(f"Dependency {package} listed")
            else:
                if package == 'groq':
                    print_warning(f"{package} - {description} (optional but recommended)")
                    self.add_warning(f"Optional dependency {package} not listed")
                    self.score += 0.5  # Half credit for optional
                else:
                    print_error(f"MISSING: {package} - {description}")
                    self.add_error(f"Missing dependency {package}")
                    all_good = False
        
        return all_good

    def check_placeholders(self) -> bool:
        """Check for placeholder text that should be replaced."""
        print_section("🔍 PLACEHOLDER TEXT CHECK")
        
        files_to_check = {
            'LICENSE': [r'\[year\]', r'\[fullname\]', r'\[name\]'],
            'setup.py': [
                r'"Your Name"', 
                r'"your\.email@example\.com"',
                r'yourusername',
            ],
            'README.md': [r'yourusername'],
            'CONTRIBUTING.md': [r'yourusername'],
        }
        
        all_good = True
        
        for filepath, patterns in files_to_check.items():
            self.add_check()
            if not os.path.exists(filepath):
                continue
            
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
            
            found_placeholders = []
            for pattern in patterns:
                if re.search(pattern, content, re.IGNORECASE):
                    found_placeholders.append(pattern)
            
            if found_placeholders:
                print_error(f"{filepath} contains placeholders: {', '.join(found_placeholders)}")
                self.add_error(f"Placeholders in {filepath}")
                all_good = False
            else:
                print_success(f"{filepath} - No placeholders found")
                self.add_success(f"No placeholders in {filepath}")
        
        return all_good

    def check_imports(self) -> bool:
        """Validate that all imports can be resolved."""
        print_section("🔗 IMPORT VALIDATION")
        
        # Get all Python files
        python_files = []
        for root, dirs, files in os.walk('.'):
            dirs[:] = [d for d in dirs if d not in {
                'venv', 'env', '.venv', '__pycache__', '.git'
            }]
            for file in files:
                if file.endswith('.py'):
                    python_files.append(os.path.join(root, file))
        
        internal_modules = {'tools', 'routing', 'core', 'ui', 'tests'}
        import_errors = []
        
        for filepath in python_files:
            self.add_check()
            try:
                with open(filepath, 'r', encoding='utf-8') as f:
                    tree = ast.parse(f.read(), filename=filepath)
                
                for node in ast.walk(tree):
                    if isinstance(node, ast.ImportFrom):
                        if node.module:
                            module_root = node.module.split('.')[0]
                            if module_root in internal_modules:
                                # Check if the module file exists
                                module_path = node.module.replace('.', '/') + '.py'
                                if not os.path.exists(module_path):
                                    # Try __init__.py
                                    module_path = node.module.replace('.', '/') + '/__init__.py'
                                    if not os.path.exists(module_path):
                                        import_errors.append(f"{filepath}: cannot find {node.module}")
                
                if not import_errors or filepath not in str(import_errors):
                    self.add_success(f"Imports valid: {filepath}")
                    
            except Exception as e:
                self.add_warning(f"Could not parse imports in {filepath}: {e}")
        
        if import_errors:
            print_warning("Some import issues detected:")
            for error in import_errors[:5]:  # Show first 5
                print(f"  {error}")
            return False
        else:
            print_success("All imports appear to be valid")
            return True

    def check_documentation(self) -> bool:
        """Check documentation quality."""
        print_section("📚 DOCUMENTATION")
        
        doc_files = {
            'README.md': 'Project overview',
            'LICENSE': 'License',
            'CONTRIBUTING.md': 'Contribution guidelines',
            'CHANGELOG.md': 'Version history',
        }
        
        all_good = True
        
        for filepath, description in doc_files.items():
            self.add_check()
            if os.path.exists(filepath):
                size = os.path.getsize(filepath)
                if size > 100:  # At least 100 bytes
                    print_success(f"{filepath} - {description} ({size} bytes)")
                    self.add_success(f"Documentation {filepath} exists and has content")
                else:
                    print_warning(f"{filepath} - {description} (seems too small: {size} bytes)")
                    self.add_warning(f"Documentation {filepath} may be incomplete")
            else:
                if filepath == 'CONTRIBUTING.md' or filepath == 'CHANGELOG.md':
                    print_warning(f"Optional: {filepath} - {description}")
                    self.add_warning(f"Optional documentation {filepath} missing")
                else:
                    print_error(f"MISSING: {filepath} - {description}")
                    self.add_error(f"Documentation {filepath} missing")
                    all_good = False
        
        # Check README content
        self.add_check()
        if os.path.exists('README.md'):
            with open('README.md', 'r', encoding='utf-8') as f:
                readme = f.read()
            
            required_sections = ['installation', 'usage', 'feature']
            missing_sections = [s for s in required_sections if s not in readme.lower()]
            
            if not missing_sections:
                print_success("README.md contains all recommended sections")
                self.add_success("README.md is comprehensive")
            else:
                print_warning(f"README.md might be missing sections: {', '.join(missing_sections)}")
        
        return all_good

    def check_code_quality(self) -> Dict:
        """Analyze code quality metrics."""
        print_section("📊 CODE QUALITY METRICS")
        
        total_lines = 0
        code_lines = 0
        comment_lines = 0
        blank_lines = 0
        total_functions = 0
        total_classes = 0
        files_with_docstrings = 0
        total_files = 0
        
        for root, dirs, files in os.walk('.'):
            dirs[:] = [d for d in dirs if d not in {
                'venv', 'env', '.venv', '__pycache__', '.git', 'node_modules'
            }]
            
            for file in files:
                if not file.endswith('.py'):
                    continue
                
                filepath = os.path.join(root, file)
                total_files += 1
                
                try:
                    with open(filepath, 'r', encoding='utf-8') as f:
                        content = f.read()
                        lines = content.split('\n')
                    
                    total_lines += len(lines)
                    
                    for line in lines:
                        stripped = line.strip()
                        if not stripped:
                            blank_lines += 1
                        elif stripped.startswith('#'):
                            comment_lines += 1
                        else:
                            code_lines += 1
                    
                    # Count functions and classes
                    tree = ast.parse(content, filename=filepath)
                    for node in ast.walk(tree):
                        if isinstance(node, ast.FunctionDef):
                            total_functions += 1
                        elif isinstance(node, ast.ClassDef):
                            total_classes += 1
                    
                    # Check for docstrings
                    if '"""' in content or "'''" in content:
                        files_with_docstrings += 1
                
                except Exception:
                    pass
        
        print(f"Total Files: {total_files}")
        print(f"Total Lines: {total_lines}")
        print(f"  Code: {code_lines} ({code_lines/total_lines*100:.1f}%)")
        print(f"  Comments: {comment_lines} ({comment_lines/total_lines*100:.1f}%)")
        print(f"  Blank: {blank_lines} ({blank_lines/total_lines*100:.1f}%)")
        print(f"\nTotal Functions: {total_functions}")
        print(f"Total Classes: {total_classes}")
        print(f"Files with Docstrings: {files_with_docstrings}/{total_files} ({files_with_docstrings/total_files*100:.1f}%)")
        
        self.add_check()
        if files_with_docstrings / total_files > 0.5:
            print_success("Good docstring coverage")
            self.add_success("Adequate documentation")
        else:
            print_warning("Low docstring coverage - consider adding more documentation")
        
        return {
            'total_lines': total_lines,
            'code_lines': code_lines,
            'functions': total_functions,
            'classes': total_classes,
        }

    def check_git_ready(self) -> bool:
        """Check if project is ready for git."""
        print_section("🌳 GIT READINESS")
        
        all_good = True
        
        # Check .gitignore
        self.add_check()
        if os.path.exists('.gitignore'):
            with open('.gitignore', 'r') as f:
                gitignore = f.read()
            
            required_patterns = [
                '__pycache__',
                '*.pyc',
                'venv',
                '.env',
            ]
            
            missing = [p for p in required_patterns if p not in gitignore]
            
            if not missing:
                print_success(".gitignore contains essential patterns")
                self.add_success(".gitignore is comprehensive")
            else:
                print_warning(f".gitignore might be missing patterns: {', '.join(missing)}")
                self.add_warning(".gitignore could be more comprehensive")
        else:
            print_error(".gitignore is missing")
            self.add_error("Missing .gitignore")
            all_good = False
        
        # Check for .git directory
        self.add_check()
        if os.path.exists('.git'):
            print_info("Git repository already initialized")
            self.add_success("Git initialized")
        else:
            print_info("Git repository not initialized yet (run: git init)")
        
        # Check for sensitive files
        self.add_check()
        sensitive_patterns = ['.env', '*.key', '*.secret', 'secrets.py']
        found_sensitive = []
        
        for pattern in sensitive_patterns:
            if '*' in pattern:
                # Simple glob
                ext = pattern.replace('*', '')
                for root, dirs, files in os.walk('.'):
                    for file in files:
                        if file.endswith(ext):
                            found_sensitive.append(os.path.join(root, file))
            else:
                if os.path.exists(pattern):
                    found_sensitive.append(pattern)
        
        if found_sensitive:
            print_warning(f"Sensitive files detected - ensure they're in .gitignore: {', '.join(found_sensitive)}")
            self.add_warning("Sensitive files present")
        else:
            print_success("No sensitive files detected")
            self.add_success("No sensitive files found")
        
        return all_good

    def generate_report(self):
        """Generate final validation report."""
        print_header("📋 FINAL VALIDATION REPORT")
        
        # Calculate percentage
        percentage = (self.score / self.max_score * 100) if self.max_score > 0 else 0
        
        # Grade
        if percentage >= 95:
            grade = "A+"
            status = "EXCELLENT"
            color = Colors.GREEN
        elif percentage >= 90:
            grade = "A"
            status = "EXCELLENT"
            color = Colors.GREEN
        elif percentage >= 85:
            grade = "B+"
            status = "VERY GOOD"
            color = Colors.GREEN
        elif percentage >= 80:
            grade = "B"
            status = "GOOD"
            color = Colors.YELLOW
        elif percentage >= 75:
            grade = "C+"
            status = "NEEDS IMPROVEMENT"
            color = Colors.YELLOW
        else:
            grade = "C or below"
            status = "NEEDS SIGNIFICANT WORK"
            color = Colors.RED
        
        print(f"{color}{Colors.BOLD}Overall Score: {self.score}/{self.max_score} ({percentage:.1f}%){Colors.END}")
        print(f"{color}{Colors.BOLD}Grade: {grade}{Colors.END}")
        print(f"{color}{Colors.BOLD}Status: {status}{Colors.END}\n")
        
        # Errors
        if self.errors:
            print(f"{Colors.RED}{Colors.BOLD}❌ ERRORS ({len(self.errors)}):{Colors.END}")
            for error in self.errors:
                print(f"  {Colors.RED}• {error}{Colors.END}")
            print()
        
        # Warnings
        if self.warnings:
            print(f"{Colors.YELLOW}{Colors.BOLD}⚠️  WARNINGS ({len(self.warnings)}):{Colors.END}")
            for warning in self.warnings:
                print(f"  {Colors.YELLOW}• {warning}{Colors.END}")
            print()
        
        # Summary
        print(f"{Colors.BOLD}Summary:{Colors.END}")
        print(f"  ✅ Successes: {len(self.successes)}")
        print(f"  ⚠️  Warnings: {len(self.warnings)}")
        print(f"  ❌ Errors: {len(self.errors)}")
        print()
        
        # Recommendation
        if percentage >= 90:
            print(f"{Colors.GREEN}{Colors.BOLD}🚀 READY FOR GITHUB!{Colors.END}")
            print(f"{Colors.GREEN}Your project is in excellent shape. You can upload to GitHub now!{Colors.END}")
            print()
            print("Next steps:")
            print("  1. git init")
            print("  2. git add .")
            print("  3. git commit -m 'Initial commit: Dev Agent v0.1.0'")
            print("  4. Create repository on GitHub")
            print("  5. git remote add origin <your-repo-url>")
            print("  6. git push -u origin main")
        elif percentage >= 75:
            print(f"{Colors.YELLOW}{Colors.BOLD}⚠️  ALMOST READY{Colors.END}")
            print(f"{Colors.YELLOW}Fix the errors above before uploading to GitHub.{Colors.END}")
        else:
            print(f"{Colors.RED}{Colors.BOLD}❌ NOT READY{Colors.END}")
            print(f"{Colors.RED}Significant issues need to be resolved before GitHub upload.{Colors.END}")


def main():
    """Main validation function."""
    print_header("🔍 DEV AGENT - FINAL VALIDATION CHECK")
    
    # Check if we're in the right directory
    if not os.path.exists('agent.py'):
        print_error("agent.py not found!")
        print("Please run this script from your project root directory.")
        sys.exit(1)
    
    validator = ProjectValidator()
    
    try:
        # Run all checks
        validator.check_directory_structure()
        validator.check_required_files()
        validator.check_python_syntax()
        validator.check_dependencies()
        validator.check_placeholders()
        validator.check_imports()
        validator.check_documentation()
        validator.check_code_quality()
        validator.check_git_ready()
        
        # Generate report
        validator.generate_report()
        
        # Exit code
        if len(validator.errors) == 0:
            sys.exit(0)
        else:
            sys.exit(1)
            
    except KeyboardInterrupt:
        print("\n\nValidation interrupted by user.")
        sys.exit(1)
    except Exception as e:
        print_error(f"Unexpected error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()