# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a 90-120 minute code camp teaching beginners with advanced IT knowledge how to build multi-step AI agents using Google's Gemini API. The project uses native Gemini function calling and progresses to LangGraph for stateful multi-step agents.

**Target Audience**: Beginners with basic API knowledge and advanced computing skills
**Primary API**: Google Gemini API (FREE TIER - no credit card required)

## Repository Structure

The repository follows this structure (as defined in plan.md:62-119):

```
gemini-agent-codecamp/
├── docs/
│   ├── 00-setup/          # Platform-specific setup guides (WSL, PowerShell, Mac, Linux)
│   ├── 01-theory/         # Theory documentation (agents, multi-step reasoning, tool calling)
│   ├── 02-examples/       # Example walkthroughs
│   └── troubleshooting.md
├── examples/
│   ├── 01-hello-agent/    # Basic agent with simple conversation
│   ├── 02-weather-agent/  # Agent with single tool calling
│   ├── 03-research-agent/ # Multi-step agent with multiple tools
│   └── 04-langgraph-agent/# Production-ready LangGraph implementation
├── starter-template/      # Blank template for students
├── .devcontainer/
├── .github/workflows/
├── pyproject.toml
├── requirements.txt
├── README.md
└── SETUP.md
```

## Core Technologies

- **Python 3.11+**: Required minimum version
- **google-generativeai 0.8.0**: Official Gemini SDK
- **langgraph 0.2.0**: For multi-step agents
- **langchain-google-genai 2.0.0**: LangChain Gemini integration
- **python-dotenv 1.0.0**: Environment variable management

## Development Commands

### Environment Setup
```bash
# Create virtual environment
python3.11 -m venv venv

# Activate (Linux/Mac/WSL)
source venv/bin/activate

# Activate (Windows PowerShell)
.\venv\Scripts\Activate.ps1

# Install dependencies
pip install --upgrade pip
pip install -r requirements.txt
```

### Running Examples
```bash
# Example 1: Hello Agent (basic conversation)
python examples/01-hello-agent/simple_agent.py

# Example 2: Weather Agent (single tool)
python examples/02-weather-agent/weather_agent.py

# Example 3: Research Agent (multi-step)
python examples/03-research-agent/research_agent.py

# Example 4: LangGraph Agent (production)
python examples/04-langgraph-agent/graph_agent.py
```

### Testing
```bash
# Run all tests
pytest

# Run specific example tests
pytest examples/01-hello-agent/test_simple_agent.py

# Run with coverage
pytest --cov=examples
```

### Code Quality
```bash
# Format code
black .

# Lint code
ruff check .

# Fix linting issues
ruff check . --fix

# Type check
mypy examples/
```

## Architecture & Key Concepts

### Learning Progression

The examples follow a deliberate progression (plan.md:389-816):

1. **Example 1 (Hello Agent)**: Simplest possible agent - single-turn conversation with Gemini
   - Teaches: API setup, request/response pattern, environment variables

2. **Example 2 (Weather Agent)**: Introduces function/tool calling
   - Teaches: Tool definition schema, multi-turn conversations, structured outputs

3. **Example 3 (Research Agent)**: Multi-step reasoning with multiple tools
   - Teaches: Agent loop (Think → Act → Observe), compositional tool calling, state management

4. **Example 4 (LangGraph Agent)**: Production-ready patterns
   - Teaches: Graph-based workflows, state management, error handling, conditional workflows

### Tool Calling Pattern

All examples use Gemini's function calling capabilities. Key pattern:

1. Define tool schema (JSON Schema format)
2. Send user prompt with tools available
3. Check if agent calls a tool
4. Execute tool and return results
5. Agent processes results and responds

### Multi-Step Agent Loop

The core agent pattern (used in Examples 3-4):
```
1. User provides initial prompt
2. Agent reasons about what to do
3. Agent calls tool(s) if needed
4. Tool results returned to agent
5. Agent continues reasoning or provides final answer
6. Loop until termination condition (max steps or final answer)
```

### Environment Variables

All examples require `GEMINI_API_KEY` to be set in a `.env` file:
```
GEMINI_API_KEY=your_api_key_here
GEMINI_MODEL=gemini-2.5-flash
MAX_AGENT_STEPS=5
AGENT_TEMPERATURE=0.7
```

## Important Implementation Notes

### Security Considerations

- **Never commit API keys**: Use `.env` files (already in `.gitignore`)
- **Tool safety**: Example 3's calculator uses eval() with warnings - replace with safe_eval or sympy for production
- **Input validation**: All tool inputs should be validated before execution

### Cross-Platform Compatibility

The repository must support:
- Windows WSL2 (recommended for Windows)
- Windows PowerShell (native)
- macOS (via Homebrew)
- Linux (Ubuntu/Debian, Fedora, Arch)

When writing code or documentation, ensure compatibility across all platforms:
- Use `pathlib` for file paths (not os.path)
- Document platform-specific commands separately
- Test on multiple platforms when possible

### Testing Strategy

Each example should have:
- Basic functionality tests
- Mocked Gemini API calls (to avoid rate limits)
- Tool execution verification
- Error handling tests

Use pytest fixtures to mock the Gemini API client.

### Code Quality Standards

- **Line length**: 100 characters (black and ruff configuration)
- **Python version**: Target 3.11+
- **Type hints**: Use throughout (checked with mypy)
- **Docstrings**: All functions should have clear docstrings explaining parameters and return values

## Common Patterns

### Agent Function Structure

```python
def example_agent(user_prompt: str, max_steps: int = 5) -> str:
    """
    Agent function structure.

    Args:
        user_prompt: User's input query
        max_steps: Maximum reasoning steps

    Returns:
        Final agent response
    """
    client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
    messages = [user_prompt]

    for step in range(max_steps):
        # Call model with tools
        # Check for tool calls
        # Execute tools
        # Add results to messages
        # Check termination condition

    return final_response
```

### Tool Definition Pattern

```python
# Python function
def tool_name(param: str) -> dict:
    """Tool description for Gemini."""
    return {"result": "value"}

# Tool schema for Gemini
tool_schema = {
    "name": "tool_name",
    "description": "Clear description of what the tool does",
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
```

## Documentation Guidelines

### Theory Documents (docs/01-theory/)

Should cover:
- Clear conceptual explanations (not code)
- Diagrams and visualizations where helpful
- Real-world examples and analogies
- Links to external resources

### Setup Guides (docs/00-setup/)

Must include:
- Step-by-step instructions
- Prerequisites clearly listed
- Verification steps after each major step
- Common troubleshooting tips

### Example READMEs (examples/*/README.md)

Should explain:
- What this example teaches
- Key concepts introduced
- How to run the example
- What to try modifying
- Links to relevant theory docs

## Rate Limits & API Considerations

Gemini free tier limits (plan.md:19-26):
- 5 requests per minute (RPM)
- 25 requests per day (RPD)
- 1 million token context window
- Gemini 2.5 Flash model recommended

When writing examples:
- Add appropriate delays between requests in loops
- Consider caching responses for tests
- Document rate limit errors in troubleshooting guide

## Key Files to Reference

- **plan.md**: Complete specification with all examples, code outlines, and teaching goals
- **pyproject.toml**: Python project configuration (plan.md:916-955)
- **.env.example**: Environment variable template (plan.md:983-994)
- **.pre-commit-config.yaml**: Pre-commit hooks configuration (plan.md:958-980)

## Getting Started with Development

1. Read plan.md thoroughly to understand the complete vision
2. Start with the repository structure creation
3. Implement examples in order (1 → 2 → 3 → 4)
4. Create tests alongside each example
5. Write documentation after code is working
6. Ensure cross-platform compatibility

When implementing examples, follow the code outlines in plan.md but add:
- Comprehensive error handling
- Clear logging/debug output
- Helpful user messages
- Complete test coverage
