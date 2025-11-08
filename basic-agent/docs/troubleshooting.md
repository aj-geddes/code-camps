# Troubleshooting Guide

Common issues and their solutions when working with AI agents.

## Table of Contents
- [API Key Issues](#api-key-issues)
- [Rate Limit Errors](#rate-limit-errors)
- [Agent Loop Issues](#agent-loop-issues)
- [Tool Calling Problems](#tool-calling-problems)
- [Import Errors](#import-errors)
- [Environment Issues](#environment-issues)
- [Platform-Specific Issues](#platform-specific-issues)

## API Key Issues

### "GEMINI_API_KEY not found"

**Problem:** The agent can't find your API key.

**Solutions:**
1. Check that `.env` file exists in the project root
2. Verify the file contains: `GEMINI_API_KEY=your_key_here`
3. No spaces around the `=` sign
4. No quotes around the key value
5. Restart your terminal after creating `.env`

**Test your API key:**
```bash
# Should print your key
cat .env | grep GEMINI_API_KEY

# Should show "✓ Set"
python -c "from starter-template.config import Config; Config.display()"
```

### "Invalid API key"

**Problem:** Your API key doesn't work.

**Solutions:**
1. Get a fresh key from https://aistudio.google.com
2. Make sure you copied the entire key (no spaces or line breaks)
3. Check you're not using an old or revoked key
4. Verify your Google account has access to Gemini API

### "API key exposed"

**Problem:** You accidentally committed your API key to git.

**Solutions:**
1. Revoke the key immediately at https://aistudio.google.com
2. Generate a new key
3. Check `.gitignore` includes `.env`
4. Run: `git rm --cached .env` (if you committed it)
5. Never commit API keys!

## Rate Limit Errors

### "Rate limit exceeded" or "429 error"

**Problem:** You've exceeded the free tier limits.

**Free Tier Limits:**
- 5 requests per minute (RPM)
- 25 requests per day (RPD)

**Solutions:**

1. **Add delays between requests:**
```python
import time
for query in queries:
    result = agent(query)
    time.sleep(12)  # Wait 12 seconds = 5 req/min max
```

2. **Cache responses:**
```python
cache = {}
def cached_agent(query):
    if query in cache:
        return cache[query]
    result = agent(query)
    cache[query] = result
    return result
```

3. **Track request count:**
```python
request_count = 0
MAX_DAILY_REQUESTS = 25

def rate_limited_agent(query):
    global request_count
    if request_count >= MAX_DAILY_REQUESTS:
        raise Exception("Daily limit reached")
    result = agent(query)
    request_count += 1
    return result
```

4. **Wait it out:**
- For RPM limit: Wait 60 seconds
- For RPD limit: Wait until next day (UTC timezone)

## Agent Loop Issues

### "Agent loops forever"

**Problem:** Agent never reaches final answer, keeps calling tools.

**Causes:**
- No `max_steps` limit
- Tools return unclear results
- Agent doesn't recognize task is complete

**Solutions:**

1. **Always set max_steps:**
```python
def my_agent(query, max_steps=5):  # Force a limit
    for step in range(max_steps):
        # agent logic
```

2. **Add step counter logging:**
```python
print(f"Step {step}/{max_steps}")
```

3. **Improve tool descriptions:**
```python
# Bad
"description": "Gets weather"

# Good
"description": "Get current weather. Returns temperature and conditions. Use this when user asks about weather."
```

4. **Check termination condition:**
```python
if not has_tool_calls:
    print("→ No more tool calls, ending")
    return final_answer
```

### "Agent stops too early"

**Problem:** Agent ends before completing the task.

**Solutions:**
1. Increase `max_steps` limit
2. Check agent isn't hitting errors
3. Improve system prompt to encourage thoroughness
4. Log each step to see where it stops

## Tool Calling Problems

### "Agent doesn't call tool"

**Problem:** Agent provides wrong answer instead of using available tool.

**Causes:**
- Tool description unclear
- Query doesn't match tool purpose
- Tool parameters confusing

**Solutions:**

1. **Improve tool description:**
```python
# Bad
"description": "Weather function"

# Good
"description": "Get current weather conditions for any city. Returns temperature in Celsius, weather condition (sunny/rainy/cloudy), and humidity. Use this whenever user asks about weather."
```

2. **Better parameter descriptions:**
```python
"location": {
    "type": "string",
    "description": "City name or coordinates. Examples: 'San Francisco', 'Tokyo', '37.7749,-122.4194'"
}
```

3. **Test tool independently:**
```python
# Make sure tool works
result = get_weather("Tokyo", "2024-03-15")
assert "temperature" in result
```

### "Tool called with wrong parameters"

**Problem:** Agent passes incorrect or malformed parameters.

**Solutions:**

1. **Add examples in descriptions:**
```python
"date": {
    "type": "string",
    "description": "Date in YYYY-MM-DD format. Examples: '2024-03-15', '2024-12-31'"
}
```

2. **Validate inputs:**
```python
def get_weather(location: str, date: str):
    if not re.match(r'\d{4}-\d{2}-\d{2}', date):
        return {"error": "Date must be YYYY-MM-DD format"}
    # rest of function
```

3. **Make parameters more flexible:**
```python
from datetime import datetime

def get_weather(location: str, date: str = None):
    if date is None:
        date = datetime.now().strftime("%Y-%m-%d")
    # Parse various date formats
```

### "Function not found" error

**Problem:** Agent tries to call a tool that doesn't exist.

**Solutions:**

1. **Check tool registration:**
```python
TOOL_FUNCTIONS = {
    "get_weather": get_weather,  # Name must match exactly
    "calculator": calculator,
}
```

2. **Verify tool schema name matches function name:**
```python
# Schema
{"name": "get_weather", ...}

# Function
def get_weather(...):  # Must match exactly
```

3. **Handle unknown tools gracefully:**
```python
if tool_name in TOOL_FUNCTIONS:
    result = TOOL_FUNCTIONS[tool_name](**args)
else:
    result = {"error": f"Unknown tool: {tool_name}"}
```

## Import Errors

### "Module 'google.genai' not found"

**Problem:** Gemini SDK not installed.

**Solutions:**
```bash
# Activate virtual environment first
source venv/bin/activate  # or .\venv\Scripts\activate on Windows

# Install/reinstall dependencies
pip install -r requirements.txt

# Or install specifically
pip install google-generativeai
```

### "Module 'langgraph' not found"

**Problem:** LangGraph not installed (only needed for Example 4).

**Solutions:**
```bash
pip install langgraph langchain-google-genai langchain-core
```

### "Module 'dotenv' not found"

**Problem:** python-dotenv not installed.

**Solutions:**
```bash
pip install python-dotenv
```

## Environment Issues

### "Virtual environment not activated"

**Symptoms:**
- "Module not found" errors
- Wrong Python version
- Packages install globally

**Solutions:**

**Check if activated:**
```bash
# Should see (venv) in prompt
# Or check:
which python  # Should show path in venv
```

**Activate:**
```bash
# Linux/Mac/WSL
source venv/bin/activate

# Windows PowerShell
.\venv\Scripts\Activate.ps1

# Windows Command Prompt
.\venv\Scripts\activate.bat
```

### "Wrong Python version"

**Problem:** Using Python 3.10 or earlier (need 3.11+).

**Check version:**
```bash
python --version
```

**Solutions:**
1. Install Python 3.11+ from python.org
2. Create venv with specific version: `python3.11 -m venv venv`
3. See setup guides for your platform

### "Permission denied" errors

**Problem:** Can't write files or execute scripts.

**Solutions:**

**On Linux/Mac:**
```bash
# Check permissions
ls -la

# Make script executable
chmod +x script.py

# Don't use sudo with pip in venv!
```

**On Windows:**
```powershell
# Run PowerShell as Administrator for system changes
# But don't need admin for venv work
```

## Platform-Specific Issues

### Windows

**PowerShell execution policy error:**
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

**Path separators:**
```python
# Use pathlib instead of hardcoded paths
from pathlib import Path
path = Path("examples") / "01-hello-agent" / "simple_agent.py"
```

### macOS

**"xcrun: error: invalid active developer path"**
```bash
xcode-select --install
```

**SSL certificate errors:**
```bash
/Applications/Python\ 3.11/Install\ Certificates.command
```

### Linux

**"python3.11: command not found"**
```bash
# Ubuntu/Debian
sudo apt install python3.11 python3.11-venv

# Fedora
sudo dnf install python3.11

# Arch
sudo pacman -S python
```

## Testing Issues

### "Tests fail with 'API key not found'"

**Problem:** Tests can't access `.env` file.

**Solutions:**

1. **Mock the API in tests:**
```python
@patch('my_module.genai.Client')
def test_agent(mock_client):
    os.environ['GEMINI_API_KEY'] = 'test_key'
    # test code
```

2. **Use pytest fixtures:**
```python
@pytest.fixture
def api_key():
    os.environ['GEMINI_API_KEY'] = 'test_key'
    yield
    if 'GEMINI_API_KEY' in os.environ:
        del os.environ['GEMINI_API_KEY']
```

### "Tests pass but code doesn't work"

**Problem:** Mocks hide real issues.

**Solutions:**
1. Add integration tests with real API (mark as slow)
2. Test tools independently without mocks
3. Use `pytest -v` for verbose output
4. Check test coverage: `pytest --cov`

## Performance Issues

### "Agent is very slow"

**Causes:**
- Too many sequential tool calls
- Large context (too many messages)
- Network latency

**Solutions:**

1. **Parallel tool execution:**
```python
import asyncio

results = await asyncio.gather(
    tool_a(param1),
    tool_b(param2),
    tool_c(param3)
)
```

2. **Reduce context size:**
```python
# Only keep last N messages
max_messages = 10
if len(messages) > max_messages:
    messages = messages[-max_messages:]
```

3. **Cache tool results:**
```python
from functools import lru_cache

@lru_cache(maxsize=100)
def expensive_tool(param):
    # expensive operation
    return result
```

## Still Having Issues?

1. **Check the examples:**
   - Compare your code with working examples
   - Make sure you're following the same patterns

2. **Enable debug logging:**
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

3. **Minimal reproduction:**
   - Strip down to simplest possible code
   - Isolate the problem
   - Test each piece separately

4. **Ask for help:**
   - Open an issue on GitHub
   - Include error messages
   - Share relevant code
   - Describe what you've tried

5. **Check official docs:**
   - [Gemini API Docs](https://ai.google.dev/gemini-api/docs)
   - [LangGraph Docs](https://langchain-ai.github.io/langgraph/)

## Prevention Tips

1. **Always use virtual environments**
2. **Never commit API keys**
3. **Set max_steps on all agents**
4. **Test tools independently first**
5. **Read error messages carefully**
6. **Check API quota/limits regularly**
7. **Use logging for debugging**
8. **Start simple, add complexity gradually**
