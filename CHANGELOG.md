# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2026-01-28

### Added
- Initial release of Dev Agent
- File system operations (create, delete, rename, open, preview)
- Intelligent file search (by name, extension, content)
- Dead code detection for Python files
- LLM-powered code explanations via Groq API
- Virtual environment creation and management
- Python package installation support
- Git integration (status, commit history)
- Web search and URL fetching
- Natural language intent classification
- Interactive slot-filling for missing arguments
- Path disambiguation when multiple matches found
- Comprehensive test suite (39 tests, 100% passing)
- Full documentation and examples

### Features by Category

#### File Operations
- Create files and folders with natural language
- Smart path resolution (Desktop/Downloads shortcuts)
- Rename and delete operations
- Open with system default applications
- Preview file contents

#### Search Capabilities
- Search by filename with fuzzy matching
- Filter by file extension
- Search file contents for keywords
- List recently modified files
- Multi-root directory search

#### Code Analysis
- Detect unused functions (dead code)
- AI-powered code explanations
- Function-level analysis
- Intent-based code search
- Project-wide scanning

#### Development Tools
- Virtual environment creation
- Batch package installation
- Git status and history
- Project-aware operations
- Path resolution across workspace

#### Intelligence
- 20+ intent types recognized
- Argument extraction from natural language
- Context-aware clarifying questions
- Confirmation workflows for destructive operations
- Conversation state management

### Technical Details
- Python 3.8+ support
- Modular architecture (tools, routing, core)
- Extensible plugin system
- Comprehensive error handling
- Platform-independent (macOS, Linux, Windows)

### Documentation
- Complete README with examples
- Quick start guide
- Contributing guidelines
- Example usage file
- API documentation in docstrings

### Testing
- 39 unit and integration tests
- File system operation tests
- Intent classification tests
- Argument extraction tests
- Code analysis tests
- 100% test pass rate

## [Unreleased]

### Planned
- Support for more LLM providers (OpenAI, Anthropic, local models)
- Web UI interface
- Plugin system for custom tools
- Multi-language code analysis (JavaScript, Java, etc.)
- Automated testing suggestions
- Code refactoring recommendations
- Docker container support
- CI/CD integration
- Configuration file support
- Command history and autocomplete

### Under Consideration
- Voice input support
- IDE integrations (VSCode, PyCharm)
- Remote execution capabilities
- Collaborative features
- Database operations
- Cloud storage integration

---

## Version History

### [0.1.0] - Initial Release
First public release with core functionality and comprehensive documentation.
