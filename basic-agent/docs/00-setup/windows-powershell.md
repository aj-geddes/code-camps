# Windows Setup (PowerShell - Native)

This guide shows how to set up the project using native Windows with PowerShell (without WSL).

## Prerequisites
- Windows 10/11
- Administrator access

## Step 1: Install Python

1. Download Python 3.11+ from https://www.python.org/downloads/
2. During installation, **CHECK "Add Python to PATH"** (very important!)
3. Verify installation:

```powershell
python --version
```

You should see: `Python 3.11.x` or higher

## Step 2: Install Git

1. Download Git from https://git-scm.com/download/win
2. Install with default options
3. Verify:

```powershell
git --version
```

## Step 3: Clone Repository

```powershell
cd $HOME
git clone https://github.com/YOUR_USERNAME/gemini-agent-codecamp.git
cd gemini-agent-codecamp
```

## Step 4: Setup Virtual Environment

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

If you get an execution policy error:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
# Then try activating again
.\venv\Scripts\Activate.ps1
```

You should see `(venv)` in your prompt.

```powershell
pip install --upgrade pip
pip install -r requirements.txt
```

## Step 5: Configure API Key

```powershell
copy .env.example .env
notepad .env
```

Add your Gemini API key:
```
GEMINI_API_KEY=your_api_key_here
```

Save and close Notepad.

## Step 6: Test Installation

```powershell
python examples\01-hello-agent\simple_agent.py
```

If everything is working, you should see the agent respond!

## Using PowerShell Tips

### File Paths
Use backslashes (`\`) in PowerShell:
```powershell
python examples\01-hello-agent\simple_agent.py
```

### Activating Virtual Environment
Always activate before working:
```powershell
.\venv\Scripts\Activate.ps1
```

### Deactivating Virtual Environment
```powershell
deactivate
```

### Running Tests
```powershell
pytest
```

## VS Code Setup

1. Download and install VS Code from https://code.visualstudio.com/
2. Open the project:
   ```powershell
   code .
   ```
3. Install recommended extensions:
   - Python (Microsoft)
   - Pylance

## Troubleshooting

**"python is not recognized"**
- Reinstall Python and CHECK "Add Python to PATH"
- Or manually add to PATH:
  - Search "Environment Variables" in Windows
  - Edit PATH, add: `C:\Users\YourName\AppData\Local\Programs\Python\Python311`

**"Execution policy" error**
- Run PowerShell as Administrator
- Execute: `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`

**"pip not found"**
- Make sure Python was installed with pip
- Try: `python -m pip --version`
- Or reinstall Python

**"Module not found" when running examples**
- Make sure virtual environment is activated (`venv` in prompt)
- Try: `pip install -r requirements.txt` again

## Alternative: Windows Terminal

For a better terminal experience:
1. Install Windows Terminal from Microsoft Store
2. Much better than default PowerShell
3. Supports multiple tabs, better colors, customization

## What's Next?

Continue to the [main README](../../README.md) to start learning about AI agents!
