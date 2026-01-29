# Quick Start Guide

## Installation (5 minutes)

### Step 1: Clone the Repository
```bash
git clone https://github.com/yourusername/dev-agent.git
cd dev-agent
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: (Optional) Configure LLM Features
```bash
# Get free API key from https://console.groq.com/
export GROQ_API_KEY="your_groq_api_key_here"

# Add to ~/.bashrc or ~/.zshrc to make permanent:
echo 'export GROQ_API_KEY="your_groq_api_key_here"' >> ~/.bashrc
```

### Step 4: Run the Agent
```bash
python agent.py
```

## First Commands

Try these commands to get started:

```bash
# File operations
🧠 You: create hello.txt on desktop
🧠 You: open hello.txt
🧠 You: delete hello.txt

# Search files
🧠 You: find files named test
🧠 You: search for TODO in files

# Code analysis (requires GROQ_API_KEY)
🧠 You: explain agent.py
🧠 You: find dead code

# Virtual environment
🧠 You: create venv in myproject
🧠 You: install requests in myproject
```

## Common Issues

### "Module not found" errors
```bash
# Make sure you're in the right directory
cd /path/to/dev-agent

# Reinstall dependencies
pip install -r requirements.txt
```

### LLM features not working
```bash
# Check if GROQ_API_KEY is set
echo $GROQ_API_KEY

# If empty, set it:
export GROQ_API_KEY="your_key_here"
```

### "Permission denied" errors
```bash
# On macOS/Linux, you might need to allow access
# System Preferences → Security & Privacy → Files and Folders
```

## Next Steps

- Read the full [README.md](README.md)
- Check out [examples/example_usage.py](examples/example_usage.py)
- Customize `SEARCH_ROOTS` in `core/interactive_executor.py`
- Join the community and contribute!

## Getting Help

- Check the [FAQ](docs/faq.md)
- Read [CONTRIBUTING.md](CONTRIBUTING.md)
- Open an issue on GitHub
- Read the code - it's well-documented!

## Keyboard Shortcuts

- Type `exit` or `quit` to stop the agent
- Ctrl+C to force quit
- Use arrow keys to navigate history (in supported terminals)

Enjoy using Dev Agent! 🚀
