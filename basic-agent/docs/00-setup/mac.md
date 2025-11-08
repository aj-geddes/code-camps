# macOS Setup

This guide walks through setting up the project on macOS.

## Prerequisites
- macOS 11.0 or later
- Administrator access

## Step 1: Install Homebrew

Homebrew is the package manager for macOS. Open Terminal and run:

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

Follow the on-screen instructions. You may need to add Homebrew to your PATH.

## Step 2: Install Python

```bash
brew install python@3.11
python3.11 --version
```

You should see: `Python 3.11.x`

## Step 3: Install Git (if not already installed)

```bash
brew install git
git --version
```

## Step 4: Clone Repository

```bash
cd ~
git clone https://github.com/YOUR_USERNAME/gemini-agent-codecamp.git
cd gemini-agent-codecamp
```

## Step 5: Setup Virtual Environment

```bash
python3.11 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

You should see `(venv)` in your terminal prompt.

## Step 6: Configure API Key

```bash
cp .env.example .env
nano .env  # Or use vim, TextEdit, etc.
```

Add your Gemini API key:
```
GEMINI_API_KEY=your_api_key_here
```

Press `Ctrl+X`, then `Y`, then `Enter` to save (in nano).

## Step 7: Test Installation

```bash
python examples/01-hello-agent/simple_agent.py
```

If everything is working, you should see the agent respond!

## VS Code Setup

1. Download VS Code from https://code.visualstudio.com/
2. Open the project:
   ```bash
   cd ~/gemini-agent-codecamp
   code .
   ```
3. Install recommended Python extension

## Useful macOS Tips

### Using Different Shells

macOS Catalina+ uses `zsh` by default. All commands in this guide work in both `bash` and `zsh`.

### Activating Virtual Environment

Always activate before working:
```bash
source venv/bin/activate
```

### Deactivating

```bash
deactivate
```

### Running Tests

```bash
pytest
```

### Finding Your Python Location

```bash
which python3.11
# Should show something like /usr/local/bin/python3.11
```

## Troubleshooting

**"python3.11: command not found"**
- Make sure Homebrew installation completed
- Try: `brew install python@3.11`
- Check PATH: `echo $PATH` should include `/usr/local/bin`
- Restart terminal after installation

**"Permission denied" when installing packages**
- Never use `sudo pip` - always use virtual environment
- Make sure virtual environment is activated
- Try: `pip install --user package_name` (not recommended, prefer venv)

**"xcrun: error: invalid active developer path"**
- Install Xcode Command Line Tools:
  ```bash
  xcode-select --install
  ```

**"Module not found" when running examples**
- Make sure virtual environment is activated (`venv` in prompt)
- Try reinstalling: `pip install -r requirements.txt`

**"SSL certificate verify failed"**
- Update certificates:
  ```bash
  /Applications/Python\ 3.11/Install\ Certificates.command
  ```

## Apple Silicon (M1/M2/M3) Notes

The project works on Apple Silicon Macs. If you encounter issues:

```bash
# Make sure you're using native Python, not Rosetta
arch
# Should show "arm64", not "i386"

# If needed, reinstall Python for Apple Silicon
brew reinstall python@3.11
```

## Alternative Editors

Besides VS Code, popular choices for macOS:
- PyCharm (free Community Edition)
- Sublime Text
- Vim/Neovim
- Emacs

## What's Next?

Continue to the [main README](../../README.md) to start learning about AI agents!
