# Windows Setup (WSL2 - Recommended)

WSL2 provides a native Linux environment on Windows, which is ideal for Python development and matches the experience on Mac/Linux systems.

## Prerequisites
- Windows 10/11 (version 2004 or higher)
- Administrator access

## Step 1: Install WSL2

Run in PowerShell as Administrator:

```powershell
wsl --install
wsl --set-default-version 2
```

Restart your computer after installation.

## Step 2: Install Ubuntu

```powershell
wsl --install -d Ubuntu-22.04
```

When prompted, create a username and password for your Ubuntu environment.

## Step 3: Setup Python Environment (Inside WSL)

Open your Ubuntu terminal and run:

```bash
# Update system
sudo apt update && sudo apt upgrade -y

# Install Python 3.11
sudo apt install python3.11 python3.11-venv python3-pip git -y

# Verify installation
python3.11 --version
```

You should see something like: `Python 3.11.x`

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

You should see `(venv)` in your terminal prompt indicating the virtual environment is active.

## Step 6: Configure API Key

```bash
cp .env.example .env
nano .env  # Or use vim, vi, etc.
```

Add your Gemini API key:
```
GEMINI_API_KEY=your_api_key_here
```

Press `Ctrl+X`, then `Y`, then `Enter` to save and exit nano.

## Step 7: Test Installation

```bash
python examples/01-hello-agent/simple_agent.py
```

If everything is working, you should see the agent respond to example queries!

## VS Code Integration

For the best development experience:

1. Install VS Code on Windows
2. Install the "Remote - WSL" extension
3. In WSL terminal, navigate to the project:
   ```bash
   cd ~/gemini-agent-codecamp
   code .
   ```
4. VS Code will open with full access to your WSL environment

## Tips for WSL

### Accessing Windows Files
```bash
# Windows C: drive is at /mnt/c
cd /mnt/c/Users/YourName/Documents
```

### Accessing WSL Files from Windows
```
\\wsl$\Ubuntu-22.04\home\your-username\
```

### Restarting WSL
```powershell
# In PowerShell
wsl --shutdown
# Then reopen Ubuntu terminal
```

## Troubleshooting

**"WSL command not found"**
- Make sure you're using Windows 10 version 2004 or higher
- Run Windows Update
- Enable "Virtual Machine Platform" in Windows Features

**"Cannot connect to the internet in WSL"**
- Check Windows Firewall settings
- Try: `wsl --shutdown` then restart
- Check `/etc/resolv.conf` has nameserver entries

**"Permission denied" errors**
- Make sure you're not trying to modify files in `/mnt/c` (Windows filesystem)
- Work in your WSL home directory: `~/gemini-agent-codecamp`

## What's Next?

Continue to the [main README](../../README.md) to start learning about AI agents!
