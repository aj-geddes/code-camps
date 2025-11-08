# Linux Setup (Ubuntu/Debian-based)

This guide covers setup on Ubuntu and Debian-based distributions. See the end for other distros.

## Prerequisites
- Ubuntu 20.04+ or equivalent Debian-based distro
- sudo access

## Step 1: Update System

```bash
sudo apt update && sudo apt upgrade -y
```

## Step 2: Install Python

```bash
sudo apt install python3.11 python3.11-venv python3-pip git -y
python3.11 --version
```

You should see: `Python 3.11.x`

**Note:** If Python 3.11 is not available in your repository:

```bash
# Add deadsnakes PPA (for older Ubuntu versions)
sudo add-apt-repository ppa:deadsnakes/ppa
sudo apt update
sudo apt install python3.11 python3.11-venv python3-pip git -y
```

## Step 3: Clone Repository

```bash
cd ~
git clone https://github.com/YOUR_USERNAME/gemini-agent-codecamp.git
cd gemini-agent-codecamp
```

## Step 4: Setup Virtual Environment

```bash
python3.11 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

You should see `(venv)` in your terminal prompt.

## Step 5: Configure API Key

```bash
cp .env.example .env
nano .env
```

Add your Gemini API key:
```
GEMINI_API_KEY=your_api_key_here
```

Press `Ctrl+X`, then `Y`, then `Enter` to save.

## Step 6: Test Installation

```bash
python examples/01-hello-agent/simple_agent.py
```

If everything is working, you should see the agent respond!

## VS Code Setup

```bash
# Install via snap
sudo snap install code --classic

# Or download from https://code.visualstudio.com/

# Open project
code .
```

## For Other Linux Distributions

### Fedora/RHEL/CentOS

```bash
# Update system
sudo dnf upgrade -y

# Install Python
sudo dnf install python3.11 python3-pip git -y

# Continue with Step 3 above
```

### Arch Linux

```bash
# Update system
sudo pacman -Syu

# Install Python
sudo pacman -S python python-pip git

# Continue with Step 3 above
```

### openSUSE

```bash
# Update system
sudo zypper refresh
sudo zypper update

# Install Python
sudo zypper install python311 python311-pip git

# Continue with Step 3 above
```

## Troubleshooting

**"python3.11: command not found"**
- Check if installed: `which python3.11`
- Try alternative: `python3 --version` (might be 3.11 already)
- Install from deadsnakes PPA (Ubuntu) or appropriate repo

**"ensurepip is not available"**
```bash
sudo apt install python3.11-venv python3.11-distutils
```

**"Permission denied" errors**
- Never use `sudo pip` inside virtual environment
- Make sure virtual environment is activated
- Check file permissions: `ls -la`

**"Module not found" when running examples**
- Activate virtual environment: `source venv/bin/activate`
- Reinstall dependencies: `pip install -r requirements.txt`

**"Cannot create virtual environment"**
- Install venv explicitly:
  ```bash
  sudo apt install python3.11-venv  # Ubuntu/Debian
  sudo dnf install python3-virtualenv  # Fedora
  ```

## Shell Configuration

### Bash

Add to `~/.bashrc` for convenience:
```bash
alias activate-agent='cd ~/gemini-agent-codecamp && source venv/bin/activate'
```

### Zsh

Add to `~/.zshrc`:
```bash
alias activate-agent='cd ~/gemini-agent-codecamp && source venv/bin/activate'
```

Then: `source ~/.bashrc` or `source ~/.zshrc`

## Running in Background

To run agents in the background:
```bash
nohup python examples/01-hello-agent/simple_agent.py > output.log 2>&1 &
```

## System Service (Advanced)

To run an agent as a system service:

```bash
sudo nano /etc/systemd/system/gemini-agent.service
```

Add:
```ini
[Unit]
Description=Gemini Agent Service
After=network.target

[Service]
Type=simple
User=your-username
WorkingDirectory=/home/your-username/gemini-agent-codecamp
Environment="PATH=/home/your-username/gemini-agent-codecamp/venv/bin"
ExecStart=/home/your-username/gemini-agent-codecamp/venv/bin/python examples/01-hello-agent/simple_agent.py

[Install]
WantedBy=multi-user.target
```

Enable and start:
```bash
sudo systemctl daemon-reload
sudo systemctl enable gemini-agent
sudo systemctl start gemini-agent
sudo systemctl status gemini-agent
```

## What's Next?

Continue to the [main README](../../README.md) to start learning about AI agents!
