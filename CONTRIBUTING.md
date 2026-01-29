# Contributing to Dev Agent

Thank you for your interest in contributing to Dev Agent! This document provides guidelines and instructions for contributing.

## Code of Conduct

- Be respectful and inclusive
- Welcome newcomers and encourage diverse perspectives
- Focus on constructive criticism
- Respect differing viewpoints and experiences

## How to Contribute

### Reporting Bugs

If you find a bug, please create an issue with:
- Clear description of the problem
- Steps to reproduce
- Expected vs actual behavior
- Your environment (OS, Python version)
- Relevant logs or screenshots

### Suggesting Features

Feature suggestions are welcome! Please:
- Check existing issues first
- Provide clear use cases
- Explain why it would benefit users
- Consider implementation complexity

### Pull Requests

1. **Fork the repository**
   ```bash
   git fork https://github.com/yourusername/dev-agent.git
   ```

2. **Create a feature branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

3. **Make your changes**
   - Write clear, documented code
   - Follow existing code style
   - Add tests for new features
   - Update documentation as needed

4. **Test your changes**
   ```bash
   python tests/test_agent.py
   ```

5. **Commit with clear messages**
   ```bash
   git commit -m "Add feature: brief description"
   ```

6. **Push and create PR**
   ```bash
   git push origin feature/your-feature-name
   ```

### Code Style

- Follow PEP 8 guidelines
- Use meaningful variable names
- Add docstrings to functions
- Keep functions focused and small
- Add comments for complex logic

### Testing

- All new features must include tests
- Maintain test coverage above 90%
- Run full test suite before submitting PR
- Test edge cases and error conditions

### Documentation

- Update README.md for user-facing changes
- Add docstrings for new functions/classes
- Update CHANGELOG.md
- Include usage examples where relevant

## Development Setup

```bash
# Clone your fork
git clone https://github.com/yourusername/dev-agent.git
cd dev-agent

# Create virtual environment
python -m venv venv
source venv/bin/activate  # or `venv\Scripts\activate` on Windows

# Install dependencies
pip install -r requirements.txt

# Install in development mode
pip install -e .
```

## Project Structure

```
dev-agent/
├── agent.py              # Entry point
├── tools/                # Tool implementations
├── routing/              # Intent handling
├── core/                 # Core logic
├── tests/                # Test suite
└── docs/                 # Documentation
```

## Adding New Tools

1. Create tool function in `tools/` directory
2. Register in `routing/tool_registry.py`
3. Add schema to `routing/tool_schema.py`
4. Add questions to `routing/tool_questions.py`
5. Update intent classifier if needed
6. Write tests in `tests/`
7. Update documentation

Example:
```python
# tools/my_tool.py
def my_new_tool(arg1, arg2):
    """
    Brief description of what the tool does.
    
    Args:
        arg1: Description of arg1
        arg2: Description of arg2
        
    Returns:
        Description of return value
    """
    # Implementation
    return result
```

## Commit Message Guidelines

Format: `<type>: <subject>`

Types:
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code formatting
- `refactor`: Code restructuring
- `test`: Adding tests
- `chore`: Maintenance tasks

Examples:
```
feat: add support for JavaScript files
fix: resolve path resolution on Windows
docs: update installation instructions
test: add tests for search functionality
```

## Review Process

1. Maintainers will review your PR
2. Address any requested changes
3. Once approved, PR will be merged
4. Your contribution will be credited

## Questions?

- Open an issue for questions
- Check existing documentation
- Review closed issues for similar problems

## Recognition

Contributors will be:
- Listed in CONTRIBUTORS.md
- Credited in release notes
- Acknowledged in README.md

Thank you for contributing! 🎉
