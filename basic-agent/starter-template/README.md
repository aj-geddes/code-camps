# Starter Template

A blank template for building your own AI agent.

## Quick Start

### 1. Copy This Template

```bash
# From project root
cp -r starter-template/ my-custom-agent/
cd my-custom-agent/
```

### 2. Review the Files

- **main.py** - Your agent implementation (modify this!)
- **config.py** - Configuration management (add your settings here)

### 3. Run the Template

```bash
python main.py
```

## Customization Guide

### Add Tools (Like Examples 2-4)

1. **Define your tool function:**

```python
def my_tool(param: str) -> dict:
    """What your tool does."""
    # Your implementation
    return {"result": "something"}
```

2. **Create the tool schema:**

```python
TOOL_SCHEMA = {
    "function_declarations": [
        {
            "name": "my_tool",
            "description": "Clear description of what it does",
            "parameters": {
                "type": "object",
                "properties": {
                    "param": {
                        "type": "string",
                        "description": "Parameter description"
                    }
                },
                "required": ["param"]
            }
        }
    ]
}
```

3. **Update agent to use tools:**

```python
response = client.models.generate_content(
    model=Config.GEMINI_MODEL,
    contents=user_prompt,
    config=types.GenerateContentConfig(tools=[TOOL_SCHEMA])
)

# Check for tool calls and execute them
# See Example 2 for detailed implementation
```

### Add Multi-Step Reasoning (Like Example 3)

```python
def my_agent(user_prompt: str, max_steps: int = 5) -> str:
    client = genai.Client(api_key=Config.GEMINI_API_KEY)
    contents = [types.Content(role="user", parts=[types.Part.from_text(user_prompt)])]

    for step in range(max_steps):
        response = client.models.generate_content(
            model=Config.GEMINI_MODEL,
            contents=contents,
            config=types.GenerateContentConfig(tools=[YOUR_TOOLS])
        )

        # Check for tool calls
        # Execute tools
        # Add results to contents
        # Continue or return final answer

    return final_response
```

See [Example 3](../examples/03-research-agent/) for complete implementation.

### Use LangGraph (Like Example 4)

For production-ready agents, consider using LangGraph:

```python
from langgraph.graph import StateGraph, END
from state import AgentState

workflow = StateGraph(AgentState)
workflow.add_node("call_model", call_model_node)
workflow.add_node("call_tools", call_tools_node)
# ... add edges and compile
```

See [Example 4](../examples/04-langgraph-agent/) for complete implementation.

## Ideas for Your Agent

### Research Assistant
- Web search tool
- PDF reader tool
- Summarization tool
- Citation formatter

### Data Analyst
- Database query tool
- CSV reader tool
- Chart generation tool
- Statistics calculator

### Code Helper
- File reader tool
- Code execution tool
- Linter tool
- Documentation generator

### Personal Assistant
- Calendar tool
- Email tool
- Reminder tool
- Weather tool

### Content Creator
- Image generator tool
- SEO analyzer tool
- Grammar checker tool
- Publishing tool

## Configuration

Add your own configuration in `config.py`:

```python
class Config:
    # Gemini settings (already included)
    GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY", "")

    # Your custom settings
    DATABASE_URL: str = os.getenv("DATABASE_URL", "")
    API_KEY_CUSTOM: str = os.getenv("API_KEY_CUSTOM", "")
    TIMEOUT: int = int(os.getenv("TIMEOUT", "30"))
```

Then update `.env`:
```
DATABASE_URL=postgresql://localhost/mydb
API_KEY_CUSTOM=your_key_here
TIMEOUT=60
```

## Testing Your Agent

Create a test file:

```python
# test_my_agent.py
import pytest
from unittest.mock import Mock, patch
from main import my_agent

def test_my_agent():
    # Your tests here
    pass
```

Run tests:
```bash
pytest test_my_agent.py
```

## Common Patterns

### Error Handling
```python
try:
    result = tool_function(param)
    return {"result": result, "error": None}
except Exception as e:
    return {"result": None, "error": str(e)}
```

### Logging
```python
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

logger.info(f"Step {step}: Calling tool {tool_name}")
logger.debug(f"Tool result: {result}")
logger.error(f"Error: {error}")
```

### Rate Limiting
```python
import time

last_call_time = 0
MIN_INTERVAL = 1.0  # seconds

def rate_limited_tool(param):
    global last_call_time
    elapsed = time.time() - last_call_time

    if elapsed < MIN_INTERVAL:
        time.sleep(MIN_INTERVAL - elapsed)

    result = expensive_tool(param)
    last_call_time = time.time()
    return result
```

## Examples to Learn From

1. [Example 1](../examples/01-hello-agent/) - Basic agent structure
2. [Example 2](../examples/02-weather-agent/) - Adding tools
3. [Example 3](../examples/03-research-agent/) - Multi-step reasoning
4. [Example 4](../examples/04-langgraph-agent/) - Production patterns

## Resources

- [Theory: What Are Agents?](../docs/01-theory/what-are-agents.md)
- [Theory: Multi-Step Reasoning](../docs/01-theory/multi-step-reasoning.md)
- [Theory: Tool Calling](../docs/01-theory/tool-calling-explained.md)
- [Gemini API Docs](https://ai.google.dev/gemini-api/docs)
- [LangGraph Docs](https://langchain-ai.github.io/langgraph/)

## Get Help

- Check the [Troubleshooting Guide](../docs/troubleshooting.md)
- Review the example implementations
- Open an issue on GitHub

## Share Your Agent!

Built something cool? Share it with the community!

Happy building! 🚀
