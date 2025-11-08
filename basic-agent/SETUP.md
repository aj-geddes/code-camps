# Quick Setup Guide

Get started in 5 minutes!

## 1. Get API Key

Visit [Google AI Studio](https://aistudio.google.com) and get your free Gemini API key.

- No credit card required
- Free tier: 5 req/min, 25 req/day

## 2. Install Python 3.11+

### Check Current Version
```bash
python --version
```

Need Python 3.11 or higher? See platform-specific guides:
- [Windows](docs/00-setup/windows-wsl.md)
- [macOS](docs/00-setup/mac.md)
- [Linux](docs/00-setup/linux.md)

## 3. Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/gemini-agent-codecamp.git
cd gemini-agent-codecamp
```

## 4. Create Virtual Environment

```bash
# Create venv
python3.11 -m venv venv

# Activate (choose your platform)
source venv/bin/activate              # Linux/Mac/WSL
.\venv\Scripts\Activate.ps1           # Windows PowerShell
.\venv\Scripts\activate.bat           # Windows CMD
```

You should see `(venv)` in your terminal prompt.

## 5. Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

## 6. Configure API Key

```bash
# Copy example file
cp .env.example .env

# Edit and add your API key
# Linux/Mac: nano .env
# Windows: notepad .env
```

Add this line:
```
GEMINI_API_KEY=your_api_key_here
```

## 7. Test Installation

```bash
python examples/01-hello-agent/simple_agent.py
```

If you see the agent respond, you're ready to go! 🎉

## Next Steps

### Learn the Concepts
- [What Are Agents?](docs/01-theory/what-are-agents.md)
- [Multi-Step Reasoning](docs/01-theory/multi-step-reasoning.md)
- [Tool Calling](docs/01-theory/tool-calling-explained.md)

### Try the Examples
1. [Example 1: Hello Agent](examples/01-hello-agent/) - Basic agent
2. [Example 2: Weather Agent](examples/02-weather-agent/) - Tool calling
3. [Example 3: Research Agent](examples/03-research-agent/) - Multi-step
4. [Example 4: LangGraph Agent](examples/04-langgraph-agent/) - Production

### Build Your Own
```bash
cp -r starter-template/ my-agent/
cd my-agent/
python main.py
```

## Common Issues

**"Module not found"**
- Make sure virtual environment is activated
- Run: `pip install -r requirements.txt`

**"API key not found"**
- Check `.env` file exists
- Verify it contains: `GEMINI_API_KEY=your_key_here`

**"Rate limit exceeded"**
- Free tier limits: 5 req/min, 25 req/day
- Wait a minute and try again

**More help:** [Troubleshooting Guide](docs/troubleshooting.md)

## Full Documentation

- [Complete README](README.md) - Comprehensive guide
- [Setup Guides](docs/00-setup/) - Platform-specific instructions
- [Theory Docs](docs/01-theory/) - Understanding agents
- [Examples](examples/) - Working code samples

## Need Help?

- Check [Troubleshooting Guide](docs/troubleshooting.md)
- Review the examples
- Open an issue on GitHub

Happy building! 🚀
