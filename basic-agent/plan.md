# Gemini Multi-Step Agent Code Camp: Complete Specification

## Executive Summary

This is a 90-120 minute code camp teaching beginners with advanced IT knowledge how to build multi-step AI agents using Google's Gemini API. The camp will be delivered via Discord stage presentation with a GitHub repository containing follow-along examples, setup instructions for all platforms (Windows WSL/PowerShell, Mac, Linux), and progressively complex demonstrations.

**Target Audience**: Beginners with basic API knowledge and advanced computing skills
**Focus**: Theory-first approach with practical demonstrations showing what's possible with AI assistance
**Format**: Theory-heavy presentation with pre-built examples students can explore and modify

---

## 1. Technology Stack & API Selection

### Primary API: Google Gemini API (FREE TIER)

**Why Gemini?**
- **Completely FREE** - No credit card required
- Generous free tier limits:
  - 5 requests per minute (RPM)
  - 25 requests per day (RPD) for most models
  - Access to Gemini 2.5 Flash (fastest, most efficient)
  - 1 million token context window
- Easy setup via Google AI Studio (aistudio.google.com)
- Excellent function calling capabilities for multi-step agents
- Strong documentation and Python SDK support

**Getting API Key**:
1. Visit https://aistudio.google.com
2. Sign in with any Google account
3. Click "Get API key" 
4. Copy the key - ready to use immediately (no billing setup required)

### Development Framework: Native Gemini + LangGraph

**Progression Path**:
1. **Start**: Native Gemini function calling (simplest, no frameworks)
2. **Progress**: LangGraph for stateful multi-step agents (industry standard)

**Why This Approach?**:
- Native Gemini teaches fundamentals without framework magic
- LangGraph is the most popular production framework for Google agents
- Clear learning progression from basics to production-ready

### Core Python Libraries

```python
# Minimum requirements
google-generativeai==0.8.0  # Official Gemini SDK
langgraph==0.2.0            # For multi-step agents
langchain-google-genai==2.0.0  # LangChain Gemini integration
python-dotenv==1.0.0        # Environment variable management

# Optional but recommended
pytest==8.0.0               # Testing
black==24.0.0               # Code formatting
ruff==0.3.0                 # Linting
```

---

## 2. Repository Structure

```
gemini-agent-codecamp/
├── .devcontainer/
│   └── devcontainer.json              # VS Code dev container config
├── .github/
│   └── workflows/
│       └── tests.yml                   # CI/CD pipeline
├── docs/
│   ├── 00-setup/
│   │   ├── windows-wsl.md             # WSL setup guide
│   │   ├── windows-powershell.md      # PowerShell setup guide
│   │   ├── mac.md                     # macOS setup guide
│   │   └── linux.md                   # Linux setup guide
│   ├── 01-theory/
│   │   ├── what-are-agents.md         # Agent fundamentals
│   │   ├── multi-step-reasoning.md    # Multi-step agent concepts
│   │   └── tool-calling-explained.md  # Function/tool calling theory
│   ├── 02-examples/
│   │   ├── example-01-simple.md       # First agent walkthrough
│   │   ├── example-02-tools.md        # Agent with tools
│   │   ├── example-03-multi-step.md   # Multi-step reasoning
│   │   └── example-04-production.md   # Production patterns
│   └── troubleshooting.md             # Common issues & fixes
├── examples/
│   ├── 01-hello-agent/
│   │   ├── simple_agent.py            # Most basic agent
│   │   ├── README.md                  # What this example teaches
│   │   └── test_simple_agent.py       # Basic tests
│   ├── 02-weather-agent/
│   │   ├── weather_agent.py           # Agent with single tool
│   │   ├── tools.py                   # Tool definitions
│   │   ├── README.md
│   │   └── test_weather_agent.py
│   ├── 03-research-agent/
│   │   ├── research_agent.py          # Multi-step with reasoning
│   │   ├── tools.py                   # Multiple tools
│   │   ├── README.md
│   │   └── test_research_agent.py
│   └── 04-langgraph-agent/
│       ├── graph_agent.py             # LangGraph implementation
│       ├── state.py                   # State management
│       ├── tools.py                   # Tool nodes
│       ├── README.md
│       └── test_graph_agent.py
├── starter-template/
│   ├── main.py                        # Blank template to start from
│   ├── config.py                      # Configuration handling
│   ├── .env.example                   # Example environment variables
│   └── README.md                      # How to use template
├── .gitignore
├── .pre-commit-config.yaml            # Pre-commit hooks config
├── pyproject.toml                     # Modern Python project config
├── README.md                          # Main repository README
├── SETUP.md                           # Quick start guide
└── requirements.txt                   # Python dependencies
```

---

## 3. Cross-Platform Setup Instructions

### 3.1 Windows (WSL) Setup

**File**: `docs/00-setup/windows-wsl.md`

```markdown
# Windows Setup (WSL2 - Recommended)

## Prerequisites
- Windows 10/11 (version 2004 or higher)
- Administrator access

## Step 1: Install WSL2
```powershell
# Run in PowerShell as Administrator
wsl --install
wsl --set-default-version 2
```

Restart your computer after installation.

## Step 2: Install Ubuntu
```powershell
wsl --install -d Ubuntu-22.04
```

## Step 3: Setup Python Environment (Inside WSL)
```bash
# Update system
sudo apt update && sudo apt upgrade -y

# Install Python 3.11
sudo apt install python3.11 python3.11-venv python3-pip -y

# Verify installation
python3.11 --version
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

## Step 6: Configure API Key
```bash
cp .env.example .env
nano .env  # Or use vim, vi, etc.
```

Add your Gemini API key:
```
GEMINI_API_KEY=your_api_key_here
```

## Step 7: Test Installation
```bash
python examples/01-hello-agent/simple_agent.py
```

## VS Code Integration
Install "Remote - WSL" extension, then:
```bash
code .
```
```

### 3.2 Windows (PowerShell) Setup

**File**: `docs/00-setup/windows-powershell.md`

```markdown
# Windows Setup (PowerShell - Native)

## Prerequisites
- Windows 10/11
- Administrator access

## Step 1: Install Python
1. Download Python 3.11+ from https://www.python.org/downloads/
2. During installation, CHECK "Add Python to PATH"
3. Verify installation:
```powershell
python --version
```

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

# If you get execution policy error:
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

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

## Step 6: Test Installation
```powershell
python examples\01-hello-agent\simple_agent.py
```
```

### 3.3 macOS Setup

**File**: `docs/00-setup/mac.md`

```markdown
# macOS Setup

## Prerequisites
- macOS 11.0 or later
- Administrator access

## Step 1: Install Homebrew
```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

## Step 2: Install Python
```bash
brew install python@3.11
python3.11 --version
```

## Step 3: Install Git (if not already installed)
```bash
brew install git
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

## Step 6: Configure API Key
```bash
cp .env.example .env
nano .env  # Or use vim, TextEdit, etc.
```

Add your Gemini API key:
```
GEMINI_API_KEY=your_api_key_here
```

## Step 7: Test Installation
```bash
python examples/01-hello-agent/simple_agent.py
```
```

### 3.4 Linux Setup

**File**: `docs/00-setup/linux.md`

```markdown
# Linux Setup (Ubuntu/Debian-based)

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

## Step 5: Configure API Key
```bash
cp .env.example .env
nano .env
```

Add your Gemini API key:
```
GEMINI_API_KEY=your_api_key_here
```

## Step 6: Test Installation
```bash
python examples/01-hello-agent/simple_agent.py
```

## For Other Distros
**Fedora/RHEL/CentOS**:
```bash
sudo dnf install python3.11 python3-pip git
```

**Arch Linux**:
```bash
sudo pacman -S python python-pip git
```
```

---

## 4. Example Progression & Learning Path

### Example 1: Hello Agent (15 minutes)
**File**: `examples/01-hello-agent/simple_agent.py`

**Teaching Goals**:
- What is an agent?
- Basic Gemini API setup
- Single-turn conversation
- Environment variable management

**Code Outline**:
```python
"""
Simplest possible agent - just talks to Gemini
No tools, no state, just conversation
"""
import os
from google import genai

# Setup
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
model = "gemini-2.5-flash"

# Single agent call
def simple_agent(user_prompt: str) -> str:
    response = client.models.generate_content(
        model=model,
        contents=user_prompt
    )
    return response.text

# Test it
if __name__ == "__main__":
    result = simple_agent("Explain what an AI agent is in one sentence.")
    print(f"Agent: {result}")
```

**Theory Coverage**:
- What makes this an "agent"?
- API key security basics
- Request/response pattern
- Token usage and limits

---

### Example 2: Weather Agent with Tools (20 minutes)
**File**: `examples/02-weather-agent/weather_agent.py`

**Teaching Goals**:
- Function/tool calling
- Structured outputs
- Tool definition schema
- Multi-turn conversations

**Code Outline**:
```python
"""
Agent with a single tool - gets weather information
Introduces function calling concepts
"""
from google import genai
from typing import Dict, Any

# Tool definition
def get_weather(location: str, date: str) -> Dict[str, Any]:
    """
    Get weather forecast for a location.
    
    Args:
        location: City name or coordinates
        date: Date in YYYY-MM-DD format
    
    Returns:
        Weather information dictionary
    """
    # Simulated weather API call
    return {
        "location": location,
        "date": date,
        "temperature": 22,
        "condition": "Partly cloudy",
        "humidity": 65
    }

# Define tool schema for Gemini
weather_tool = {
    "name": "get_weather",
    "description": "Get weather forecast for a specific location and date",
    "parameters": {
        "type": "object",
        "properties": {
            "location": {
                "type": "string",
                "description": "City name or coordinates"
            },
            "date": {
                "type": "string",
                "description": "Date in YYYY-MM-DD format"
            }
        },
        "required": ["location", "date"]
    }
}

def weather_agent(user_prompt: str) -> str:
    """Agent that can check weather using tools"""
    client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
    
    # First call - agent decides if it needs to use tools
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=user_prompt,
        tools=[weather_tool]
    )
    
    # Check if agent wants to call the tool
    if response.candidates[0].content.parts[0].function_call:
        # Execute the tool
        tool_call = response.candidates[0].content.parts[0].function_call
        tool_result = get_weather(**tool_call.args)
        
        # Send result back to agent for final answer
        final_response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=[
                user_prompt,
                response.candidates[0].content,
                {"function_response": tool_result}
            ]
        )
        return final_response.text
    
    return response.text
```

**Theory Coverage**:
- How agents "decide" to use tools
- Function calling flow (request → tool → response)
- Tool schema design
- Handling tool responses

---

### Example 3: Research Agent - Multi-Step (25 minutes)
**File**: `examples/03-research-agent/research_agent.py`

**Teaching Goals**:
- Multi-step reasoning
- Multiple tools
- Compositional tool calling
- State management basics

**Code Outline**:
```python
"""
Research agent that uses multiple tools and multi-step reasoning
Can search the web, calculate, and format results
"""
from typing import List, Dict, Any
import requests

# Multiple tools
def web_search(query: str) -> List[Dict[str, str]]:
    """Simulate web search"""
    return [
        {"title": "Result 1", "snippet": "Info about " + query, "url": "http://example.com/1"},
        {"title": "Result 2", "snippet": "More info about " + query, "url": "http://example.com/2"}
    ]

def calculator(expression: str) -> float:
    """Safe calculator for math operations"""
    try:
        # WARNING: eval is dangerous - use safe_eval or sympy in production!
        return eval(expression, {"__builtins__": {}})
    except:
        return "Error: Invalid expression"

def format_results(data: Any, format_type: str) -> str:
    """Format data as markdown, json, or plain text"""
    if format_type == "markdown":
        return f"## Results\n\n{data}"
    elif format_type == "json":
        import json
        return json.dumps(data, indent=2)
    return str(data)

# Tool schemas
tools = [
    {
        "name": "web_search",
        "description": "Search the web for information",
        "parameters": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "Search query"}
            },
            "required": ["query"]
        }
    },
    {
        "name": "calculator",
        "description": "Perform mathematical calculations",
        "parameters": {
            "type": "object",
            "properties": {
                "expression": {"type": "string", "description": "Math expression to evaluate"}
            },
            "required": ["expression"]
        }
    },
    {
        "name": "format_results",
        "description": "Format results in different styles",
        "parameters": {
            "type": "object",
            "properties": {
                "data": {"type": "string", "description": "Data to format"},
                "format_type": {"type": "string", "enum": ["markdown", "json", "plain"]}
            },
            "required": ["data", "format_type"]
        }
    }
]

# Tool execution mapper
TOOL_FUNCTIONS = {
    "web_search": web_search,
    "calculator": calculator,
    "format_results": format_results
}

def research_agent(user_prompt: str, max_steps: int = 5) -> str:
    """
    Multi-step research agent that can use multiple tools
    Tracks conversation history and handles multiple tool calls
    """
    client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
    
    # Conversation history
    messages = [user_prompt]
    
    for step in range(max_steps):
        print(f"\n--- Step {step + 1} ---")
        
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=messages,
            tools=tools
        )
        
        # Check if agent wants to use tools
        content = response.candidates[0].content
        
        # No more tool calls - agent has final answer
        if not any(part.function_call for part in content.parts if hasattr(part, 'function_call')):
            return response.text
        
        # Execute all tool calls
        messages.append(content)
        
        for part in content.parts:
            if hasattr(part, 'function_call') and part.function_call:
                tool_call = part.function_call
                tool_name = tool_call.name
                tool_args = dict(tool_call.args)
                
                print(f"Calling: {tool_name}({tool_args})")
                
                # Execute tool
                if tool_name in TOOL_FUNCTIONS:
                    result = TOOL_FUNCTIONS[tool_name](**tool_args)
                    print(f"Result: {result}")
                    
                    # Add tool response to conversation
                    messages.append({
                        "function_response": {
                            "name": tool_name,
                            "response": result
                        }
                    })
    
    return "Max steps reached without final answer"
```

**Theory Coverage**:
- Multi-step agent loop
- When agents make multiple tool calls
- Conversation history management
- Termination conditions

---

### Example 4: LangGraph Production Agent (30 minutes)
**File**: `examples/04-langgraph-agent/graph_agent.py`

**Teaching Goals**:
- Production agent patterns
- State management with LangGraph
- Graph-based workflows
- Error handling and recovery

**Code Outline**:
```python
"""
Production-ready agent using LangGraph
Demonstrates stateful workflows and proper error handling
"""
from typing import TypedDict, Annotated, Sequence
from langgraph.graph import StateGraph, END
from langgraph.graph.message import add_messages
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage
from langchain_google_genai import ChatGoogleGenerativeAI

# Define state
class AgentState(TypedDict):
    """State of the agent"""
    messages: Annotated[Sequence[BaseMessage], add_messages]
    step_count: int
    max_steps: int

# Initialize model with tools
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.7
)

# Tools remain the same as Example 3
tools = [web_search, calculator, format_results]
model_with_tools = llm.bind_tools(tools)

# Node: Call the model
def call_model(state: AgentState):
    """Node that calls the LLM with tools"""
    messages = state["messages"]
    response = model_with_tools.invoke(messages)
    
    return {
        "messages": [response],
        "step_count": state["step_count"] + 1
    }

# Node: Execute tools
def call_tools(state: AgentState):
    """Node that executes tool calls"""
    messages = state["messages"]
    last_message = messages[-1]
    
    responses = []
    for tool_call in last_message.tool_calls:
        tool_name = tool_call["name"]
        tool_args = tool_call["args"]
        
        # Execute tool
        if tool_name in TOOL_FUNCTIONS:
            result = TOOL_FUNCTIONS[tool_name](**tool_args)
            responses.append({
                "tool_call_id": tool_call["id"],
                "name": tool_name,
                "content": str(result)
            })
    
    return {"messages": responses}

# Edge: Should continue or end?
def should_continue(state: AgentState):
    """Decide whether to continue or end"""
    messages = state["messages"]
    last_message = messages[-1]
    
    # Check step limit
    if state["step_count"] >= state["max_steps"]:
        return "end"
    
    # If no tool calls, we're done
    if not hasattr(last_message, "tool_calls") or not last_message.tool_calls:
        return "end"
    
    return "continue"

# Build the graph
workflow = StateGraph(AgentState)

# Add nodes
workflow.add_node("agent", call_model)
workflow.add_node("tools", call_tools)

# Set entry point
workflow.set_entry_point("agent")

# Add edges
workflow.add_conditional_edges(
    "agent",
    should_continue,
    {
        "continue": "tools",
        "end": END
    }
)
workflow.add_edge("tools", "agent")

# Compile graph
app = workflow.compile()

# Use the agent
def run_langgraph_agent(user_input: str, max_steps: int = 5):
    """Run the LangGraph agent"""
    initial_state = {
        "messages": [HumanMessage(content=user_input)],
        "step_count": 0,
        "max_steps": max_steps
    }
    
    # Run the graph
    final_state = app.invoke(initial_state)
    
    # Extract final response
    return final_state["messages"][-1].content
```

**Theory Coverage**:
- Graph-based agent architecture
- Node vs Edge concepts
- State management patterns
- Conditional workflows
- Production best practices
- Error handling strategies

---

## 5. Theory Documentation

### 5.1 What Are Agents?
**File**: `docs/01-theory/what-are-agents.md`

**Content Outline**:
- Definition: Software that perceives, decides, and acts
- Difference between agents and traditional programs
- Key components: Perception (input), Reasoning (LLM), Action (tools)
- Agent autonomy spectrum
- Real-world examples
- When to use agents vs simple LLM calls

### 5.2 Multi-Step Reasoning
**File**: `docs/01-theory/multi-step-reasoning.md`

**Content Outline**:
- What is multi-step reasoning?
- ReAct pattern (Reason + Act)
- Agent loop: Think → Act → Observe → Repeat
- Planning vs reactive agents
- Chain-of-thought prompting
- When agents need multiple steps
- Stopping conditions

### 5.3 Tool Calling Explained
**File**: `docs/01-theory/tool-calling-explained.md`

**Content Outline**:
- What is function/tool calling?
- How LLMs decide which tool to use
- Tool schema format (JSON Schema)
- Function calling flow diagram
- Parallel vs sequential tool calls
- Best practices for tool design
- Common pitfalls

---

## 6. Presentation Flow (90-120 minutes)

### Segment 1: Introduction & Setup (15 min)
- Welcome & agenda
- What we'll build today
- Quick API key demo (show aistudio.google.com)
- Environment check (students verify setup)

### Segment 2: Agent Fundamentals (20 min)
- What are AI agents? (slides + theory)
- Agent vs LLM call distinction
- Real-world agent examples
- **DEMO**: Example 1 - Hello Agent
  - Live coding walkthrough
  - Show API call
  - Discuss response handling

### Segment 3: Adding Tools (25 min)
- Introduction to function calling (slides)
- How agents "think" about tools
- Tool schema design
- **DEMO**: Example 2 - Weather Agent
  - Live coding walkthrough
  - Show tool definition
  - Execute tool call
  - Show multi-turn conversation

### Segment 4: Multi-Step Reasoning (30 min)
- Multi-step agent patterns (slides)
- ReAct loop explanation
- Managing conversation state
- **DEMO**: Example 3 - Research Agent
  - Live coding walkthrough
  - Show multiple tool calls
  - Explain agent decision-making
  - Show debugging output

### Segment 5: Production Patterns (20 min)
- Moving to production (slides)
- Why frameworks? (LangGraph intro)
- State management
- Error handling
- **DEMO**: Example 4 - LangGraph Agent
  - Show graph visualization
  - Explain nodes and edges
  - Run the agent
  - Compare with previous examples

### Segment 6: Q&A & Next Steps (10-20 min)
- Open questions from students
- Suggested exercises to try
- Resources for learning more
- Community links

---

## 7. Repository Configuration Files

### 7.1 pyproject.toml
```toml
[project]
name = "gemini-agent-codecamp"
version = "1.0.0"
description = "Learn to build multi-step AI agents with Google Gemini"
authors = [{name = "Your Name", email = "your.email@example.com"}]
readme = "README.md"
requires-python = ">=3.11"
dependencies = [
    "google-generativeai>=0.8.0",
    "langgraph>=0.2.0",
    "langchain-google-genai>=2.0.0",
    "langchain-core>=0.3.0",
    "python-dotenv>=1.0.0",
    "requests>=2.31.0",
]

[project.optional-dependencies]
dev = [
    "pytest>=8.0.0",
    "pytest-asyncio>=0.23.0",
    "black>=24.0.0",
    "ruff>=0.3.0",
    "mypy>=1.8.0",
    "pre-commit>=3.6.0",
]

[tool.black]
line-length = 100
target-version = ['py311']

[tool.ruff]
line-length = 100
target-version = "py311"

[tool.pytest.ini_options]
testpaths = ["examples"]
python_files = "test_*.py"
```

### 7.2 .pre-commit-config.yaml
```yaml
repos:
  - repo: https://github.com/pre-commit/pre-commit-hooks
    rev: v4.5.0
    hooks:
      - id: trailing-whitespace
      - id: end-of-file-fixer
      - id: check-yaml
      - id: check-added-large-files
      - id: check-json
      - id: check-toml
      
  - repo: https://github.com/psf/black
    rev: 24.1.1
    hooks:
      - id: black
        
  - repo: https://github.com/astral-sh/ruff-pre-commit
    rev: v0.2.1
    hooks:
      - id: ruff
        args: [--fix, --exit-non-zero-on-fix]
```

### 7.3 .env.example
```bash
# Google Gemini API Key
# Get yours at: https://aistudio.google.com
GEMINI_API_KEY=your_gemini_api_key_here

# Optional: Model selection (default: gemini-2.5-flash)
GEMINI_MODEL=gemini-2.5-flash

# Optional: Agent settings
MAX_AGENT_STEPS=5
AGENT_TEMPERATURE=0.7
```

### 7.4 .gitignore
```
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
venv/
env/
ENV/
.venv

# Environment variables
.env
.env.local

# IDE
.vscode/
.idea/
*.swp
*.swo
*~

# Testing
.pytest_cache/
.coverage
htmlcov/

# OS
.DS_Store
Thumbs.db

# Build
dist/
build/
*.egg-info/
```

### 7.5 .devcontainer/devcontainer.json
```json
{
  "name": "Gemini Agent Code Camp",
  "image": "mcr.microsoft.com/devcontainers/python:3.11",
  "features": {
    "ghcr.io/devcontainers/features/python:1": {
      "version": "3.11"
    }
  },
  "postCreateCommand": "pip install -e '.[dev]'",
  "customizations": {
    "vscode": {
      "extensions": [
        "ms-python.python",
        "ms-python.vscode-pylance",
        "ms-python.black-formatter",
        "charliermarsh.ruff"
      ],
      "settings": {
        "python.defaultInterpreterPath": "/usr/local/bin/python",
        "python.formatting.provider": "black",
        "python.linting.enabled": true,
        "python.linting.ruffEnabled": true,
        "editor.formatOnSave": true
      }
    }
  },
  "forwardPorts": [8000],
  "remoteUser": "vscode"
}
```

### 7.6 GitHub Actions CI/CD
**File**: `.github/workflows/tests.yml`
```yaml
name: Tests

on:
  push:
    branches: [ main, develop ]
  pull_request:
    branches: [ main ]

jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        python-version: ["3.11", "3.12"]

    steps:
    - uses: actions/checkout@v4
    
    - name: Set up Python ${{ matrix.python-version }}
      uses: actions/setup-python@v5
      with:
        python-version: ${{ matrix.python-version }}
    
    - name: Install dependencies
      run: |
        python -m pip install --upgrade pip
        pip install -e '.[dev]'
    
    - name: Lint with ruff
      run: ruff check .
    
    - name: Format check with black
      run: black --check .
    
    - name: Type check with mypy
      run: mypy examples/
      continue-on-error: true
    
    - name: Run tests
      run: pytest -v
```

---

## 8. Main README.md Structure

```markdown
# 🤖 Gemini Multi-Step Agent Code Camp

Learn to build powerful AI agents using Google's Gemini API in 90-120 minutes!

## 🎯 What You'll Learn

- Build your first AI agent from scratch
- Understand multi-step reasoning and tool calling
- Create agents that use multiple tools
- Deploy production-ready agent systems with LangGraph
- Best practices for agent development

## ✅ Prerequisites

- Basic Python knowledge
- Understanding of APIs
- Advanced IT/computing skills
- A Google account (for free API key)

## 🚀 Quick Start

### 1. Get Your Free API Key
Visit [Google AI Studio](https://aistudio.google.com) and get your free Gemini API key.

### 2. Choose Your Platform Setup
- [Windows (WSL)](docs/00-setup/windows-wsl.md) - Recommended
- [Windows (PowerShell)](docs/00-setup/windows-powershell.md)
- [macOS](docs/00-setup/mac.md)
- [Linux](docs/00-setup/linux.md)

### 3. Clone and Setup
```bash
git clone https://github.com/YOUR_USERNAME/gemini-agent-codecamp.git
cd gemini-agent-codecamp
python3.11 -m venv venv
source venv/bin/activate  # On Windows: .\venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env and add your GEMINI_API_KEY
```

### 4. Test Your Setup
```bash
python examples/01-hello-agent/simple_agent.py
```

## 📚 Learning Path

### Example 1: Hello Agent (Basic)
Your first agent - simple conversation with Gemini
```bash
python examples/01-hello-agent/simple_agent.py
```

### Example 2: Weather Agent (Tools)
Agent with tool calling capabilities
```bash
python examples/02-weather-agent/weather_agent.py
```

### Example 3: Research Agent (Multi-Step)
Advanced agent with multiple tools and reasoning
```bash
python examples/03-research-agent/research_agent.py
```

### Example 4: LangGraph Agent (Production)
Production-ready agent with state management
```bash
python examples/04-langgraph-agent/graph_agent.py
```

## 📖 Documentation

- [Theory: What Are Agents?](docs/01-theory/what-are-agents.md)
- [Theory: Multi-Step Reasoning](docs/01-theory/multi-step-reasoning.md)
- [Theory: Tool Calling](docs/01-theory/tool-calling-explained.md)
- [Troubleshooting Guide](docs/troubleshooting.md)

## 🎓 Code Camp Schedule

1. **Introduction** (15 min) - Setup and fundamentals
2. **Agent Basics** (20 min) - Your first agent
3. **Adding Tools** (25 min) - Function calling
4. **Multi-Step Agents** (30 min) - Advanced reasoning
5. **Production Patterns** (20 min) - LangGraph
6. **Q&A** (10-20 min) - Questions and next steps

## 🔧 Starter Template

Want to build your own agent? Start with our template:
```bash
cp -r starter-template/ my-agent/
cd my-agent
python main.py
```

## 🧪 Running Tests

```bash
# Run all tests
pytest

# Run specific example tests
pytest examples/01-hello-agent/test_simple_agent.py

# Run with coverage
pytest --cov=examples
```

## 🎨 Code Quality

```bash
# Format code
black .

# Lint code
ruff check .

# Type check
mypy examples/
```

## 📝 License

MIT License - feel free to use this for learning and teaching!

## 🤝 Contributing

Contributions welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 🌟 Resources

- [Google Gemini API Docs](https://ai.google.dev/gemini-api/docs)
- [LangGraph Documentation](https://langchain-ai.github.io/langgraph/)
- [Python Agent Frameworks](https://developers.googleblog.com/en/building-agents-google-gemini-open-source-frameworks/)

## ❓ Need Help?

- Check [Troubleshooting Guide](docs/troubleshooting.md)
- Open an issue on GitHub
- Join our Discord community [LINK]

## 🎉 What's Next?

After completing this code camp:
1. Build your own agent with custom tools
2. Explore other agent frameworks (CrewAI, LlamaIndex)
3. Deploy your agent to production
4. Join the AI agent community!

---

**Happy Agent Building! 🚀**
```

---

## 9. Key Teaching Points

### Conceptual Understanding
1. **Agents are autonomous software** - They perceive, decide, and act
2. **Tools extend agent capabilities** - Like giving an AI hands and eyes
3. **Multi-step = breaking down complex tasks** - Agents plan and execute
4. **State management matters** - Tracking context across steps
5. **Production needs structure** - Frameworks provide reliability

### Practical Skills
1. API key management and security
2. Function schema design
3. Debugging agent behavior
4. Error handling strategies
5. Testing agent systems

### Common Pitfalls to Address
1. API key exposure in code
2. Infinite agent loops
3. Poor tool descriptions
4. Ignoring rate limits
5. Not handling tool failures

---

## 10. Troubleshooting Guide Structure

**File**: `docs/troubleshooting.md`

### Common Issues
1. **API Key Not Found**
   - Check .env file exists
   - Verify environment variable loading
   - Test key at aistudio.google.com

2. **Rate Limit Errors**
   - Explain 5 RPM / 25 RPD limits
   - Add delays between requests
   - Consider caching responses

3. **Agent Loops Infinitely**
   - Check max_steps parameter
   - Verify termination conditions
   - Debug agent decision log

4. **Tool Not Being Called**
   - Review tool description clarity
   - Check parameter schema
   - Test tool independently

5. **Import Errors**
   - Verify virtual environment activated
   - Re-run pip install
   - Check Python version

---

## 11. Assessment & Learning Verification

### Checkpoint Questions (Throughout Presentation)
1. What makes something an "agent" vs a regular program?
2. When would an agent need multiple steps?
3. How does the agent decide which tool to use?
4. What happens if a tool fails?
5. Why use LangGraph instead of basic loops?

### Hands-On Challenges (For Students)
1. **Easy**: Modify Example 1 to remember previous conversation
2. **Medium**: Add a new tool to Example 2 (e.g., currency converter)
3. **Hard**: Build a new agent using Example 4 as template
4. **Challenge**: Create an agent that writes and saves files

---

## 12. Success Metrics

Students should be able to:
- [ ] Obtain and use a free Gemini API key
- [ ] Explain what an AI agent is
- [ ] Write a simple agent that calls Gemini
- [ ] Add a tool to an agent
- [ ] Understand multi-step agent loops
- [ ] Run and modify all 4 examples
- [ ] Debug common agent issues
- [ ] Use the starter template for their own agent

---

## 13. Post-Camp Resources

### Suggested Exercises
1. Build a "personal assistant" agent with 3+ tools
2. Create an agent that can read/write files
3. Build a web search agent using real APIs
4. Implement error recovery in agents
5. Deploy an agent to a web server

### Further Learning Paths
- Advanced LangGraph patterns
- CrewAI for multi-agent systems
- RAG (Retrieval Augmented Generation)
- Agent observability and monitoring
- Production deployment strategies

### Community & Support
- Google Gemini Discord
- LangChain community forums
- GitHub Discussions for this repo
- Weekly office hours (optional)

---

## 14. Building Instructions for AI CLI

### Step 1: Repository Structure
Create the exact directory structure shown in Section 2, including all folders and placeholder files.

### Step 2: Setup Files
Generate all configuration files from Section 7:
- pyproject.toml
- .pre-commit-config.yaml
- .env.example
- .gitignore
- devcontainer.json
- GitHub Actions workflow

### Step 3: Documentation
Create all markdown files in the `docs/` directory following the outlines in Sections 3 and 5.

### Step 4: Code Examples
Implement all four examples (Sections 4) with complete, runnable code:
- Each example should be self-contained
- Include comprehensive comments
- Add corresponding test files
- Create README.md for each example

### Step 5: Starter Template
Create a blank template with:
- Basic agent structure
- Configuration handling
- Tool placeholder
- README with instructions

### Step 6: Main README
Generate the main README.md using the structure from Section 8.

### Step 7: Tests
Create pytest test files for each example that:
- Test basic functionality
- Mock Gemini API calls
- Verify tool execution
- Check error handling

### Step 8: Requirements
Generate requirements.txt with pinned versions:
```
google-generativeai==0.8.0
langgraph==0.2.0
langchain-google-genai==2.0.0
langchain-core==0.3.0
python-dotenv==1.0.0
requests==2.31.0
pytest==8.0.0
pytest-asyncio==0.23.0
black==24.0.0
ruff==0.3.0
mypy==1.8.0
pre-commit==3.6.0
```

### Step 9: Validation
Ensure:
- All imports work
- All examples can run (with valid API key)
- All tests pass
- All documentation links work
- Code passes black and ruff checks

### Step 10: Final Polish
- Add emoji to READMEs for visual appeal
- Ensure consistent formatting
- Verify all cross-references
- Test on each platform (WSL, PowerShell, Mac, Linux)

---

## 15. Presentation Assets (Optional)

### Slides to Create
1. Title slide with code camp name and agenda
2. "What is an AI Agent?" diagram
3. Agent vs LLM comparison table
4. Tool calling flow diagram
5. Multi-step reasoning visualization
6. ReAct loop animation/diagram
7. LangGraph architecture diagram
8. Before/After code comparison
9. Real-world agent examples
10. Next steps and resources

### Visual Assets
- Agent decision flow diagram
- Tool calling sequence diagram
- State management visualization
- Graph structure for LangGraph example

---

## 16. Timeline & Deliverables

### Before Code Camp
- Repository published on GitHub
- All documentation complete
- Examples tested on all platforms
- Discord stage scheduled
- Participants have setup instructions

### During Code Camp
- Follow presentation flow (Section 6)
- Live demos of each example
- Interactive Q&A sessions
- Screen sharing from students (optional)
- Record session for later viewing

### After Code Camp
- Recording uploaded
- Additional exercises added
- Community feedback incorporated
- Office hours scheduled (optional)

---

## Summary

This specification provides everything needed to build a comprehensive code camp teaching beginners how to create multi-step AI agents using Google's free Gemini API. The progression from simple agents to production-ready LangGraph implementations gives students a complete learning journey while maintaining accessibility.

The repository structure supports all major development platforms (Windows WSL/PowerShell, Mac, Linux), includes proper testing and code quality tools, and provides clear documentation for self-paced learning beyond the live presentation.

**Total estimated code camp duration**: 90-120 minutes
**Target audience**: Beginners with advanced IT knowledge
**Cost**: $0 (using free Gemini API tier)
**Outcomes**: Students can build and deploy their own multi-step AI agents
