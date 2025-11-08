# Gemini Multi-Step Agent Code Camp

Learn to build powerful AI agents using Google's Gemini API in 90-120 minutes!

## What You'll Learn

- Build your first AI agent from scratch
- Understand multi-step reasoning and tool calling
- Create agents that use multiple tools
- Deploy production-ready agent systems with LangGraph
- Best practices for agent development

## Prerequisites

- Basic Python knowledge
- Understanding of APIs and HTTP requests
- Advanced IT/computing skills
- A Google account (for free API key - no credit card required!)

## Quick Start

### 1. Get Your Free API Key

Visit [Google AI Studio](https://aistudio.google.com) and get your free Gemini API key. No credit card required!

**Free Tier Includes:**
- 5 requests per minute
- 25 requests per day
- Access to Gemini 2.5 Flash
- 1 million token context window

### 2. Choose Your Platform Setup

- [Windows (WSL)](docs/00-setup/windows-wsl.md) - Recommended for Windows
- [Windows (PowerShell)](docs/00-setup/windows-powershell.md) - Native Windows
- [macOS](docs/00-setup/mac.md)
- [Linux](docs/00-setup/linux.md)

### 3. Clone and Setup

```bash
git clone https://github.com/YOUR_USERNAME/gemini-agent-codecamp.git
cd gemini-agent-codecamp
python3.11 -m venv venv
source venv/bin/activate  # On Windows: .\venv\Scripts\activate
pip install -r requirements.txt
```

### 4. Configure Your API Key

```bash
cp .env.example .env
# Edit .env and add your GEMINI_API_KEY
```

### 5. Test Your Setup

```bash
python examples/01-hello-agent/simple_agent.py
```

If you see the agent respond, you're ready to go! 🎉

## Learning Path

This code camp follows a progressive learning path from simple to production-ready agents:

### Example 1: Hello Agent (15 minutes)

Your first agent - simple conversation with Gemini.

**What You'll Learn:**
- What is an AI agent?
- Basic Gemini API setup
- Request/response pattern
- Environment variable management

```bash
python examples/01-hello-agent/simple_agent.py
```

📖 [Example 1 README](examples/01-hello-agent/README.md)

### Example 2: Weather Agent (20 minutes)

Agent with tool calling capabilities.

**What You'll Learn:**
- Function/tool calling
- Structured outputs
- Tool definition schemas
- Multi-turn conversations

```bash
python examples/02-weather-agent/weather_agent.py
```

📖 [Example 2 README](examples/02-weather-agent/README.md)

### Example 3: Research Agent (30 minutes)

Advanced agent with multiple tools and reasoning.

**What You'll Learn:**
- Multi-step reasoning (ReAct pattern)
- Using multiple tools
- Conversation state management
- Agent decision-making process

```bash
python examples/03-research-agent/research_agent.py
```

📖 [Example 3 README](examples/03-research-agent/README.md)

### Example 4: LangGraph Agent (30 minutes)

Production-ready agent with state management.

**What You'll Learn:**
- Graph-based agent architecture
- Production patterns with LangGraph
- Proper error handling
- Conditional workflows
- State management

```bash
python examples/04-langgraph-agent/graph_agent.py
```

📖 [Example 4 README](examples/04-langgraph-agent/README.md)

## Documentation

### Theory & Concepts

- [What Are AI Agents?](docs/01-theory/what-are-agents.md) - Understanding agent fundamentals
- [Multi-Step Reasoning](docs/01-theory/multi-step-reasoning.md) - The ReAct pattern
- [Tool Calling Explained](docs/01-theory/tool-calling-explained.md) - How agents use tools

### Setup Guides

- [Windows WSL Setup](docs/00-setup/windows-wsl.md)
- [Windows PowerShell Setup](docs/00-setup/windows-powershell.md)
- [macOS Setup](docs/00-setup/mac.md)
- [Linux Setup](docs/00-setup/linux.md)

### Additional Resources

- [Troubleshooting Guide](docs/troubleshooting.md)
- [SETUP.md](SETUP.md) - Quick setup reference

## Code Camp Schedule

If you're following this as a structured code camp:

1. **Introduction** (15 min) - Setup and fundamentals
2. **Agent Basics** (20 min) - Your first agent (Example 1)
3. **Adding Tools** (25 min) - Function calling (Example 2)
4. **Multi-Step Agents** (30 min) - Advanced reasoning (Example 3)
5. **Production Patterns** (20 min) - LangGraph (Example 4)
6. **Q&A** (10-20 min) - Questions and next steps

**Total:** 90-120 minutes

## Starter Template

Want to build your own agent? Start with our template:

```bash
cp -r starter-template/ my-agent/
cd my-agent
python main.py
```

The template includes:
- Basic agent structure
- Configuration management
- Interactive mode
- Ready to customize!

📖 [Starter Template README](starter-template/README.md)

## Running Tests

```bash
# Run all tests
pytest

# Run specific example tests
pytest examples/01-hello-agent/test_simple_agent.py -v

# Run with coverage
pytest --cov=examples

# Run tests for a specific example
pytest examples/02-weather-agent/ -v
```

## Code Quality

```bash
# Format code
black .

# Lint code
ruff check .

# Fix linting issues automatically
ruff check . --fix

# Type check (optional)
mypy examples/
```

## Project Structure

```
gemini-agent-codecamp/
├── examples/              # 4 progressive examples
│   ├── 01-hello-agent/    # Basic agent
│   ├── 02-weather-agent/  # Tool calling
│   ├── 03-research-agent/ # Multi-step reasoning
│   └── 04-langgraph-agent/ # Production-ready
├── docs/                  # Documentation
│   ├── 00-setup/          # Platform setup guides
│   ├── 01-theory/         # Conceptual documentation
│   └── troubleshooting.md # Common issues
├── starter-template/      # Template for your own agent
├── requirements.txt       # Python dependencies
├── pyproject.toml         # Project configuration
└── README.md              # This file!
```

## Technology Stack

- **Python 3.11+** - Programming language
- **Google Gemini API** - AI model (free tier!)
- **google-generativeai** - Official Gemini SDK
- **LangGraph** - Production agent framework
- **pytest** - Testing framework

## Common Issues

**"GEMINI_API_KEY not found"**
- Make sure you have a `.env` file with your API key
- Get your key at https://aistudio.google.com

**"Rate limit exceeded"**
- Free tier: 5 requests/minute, 25/day
- Wait a minute before trying again

**"Module not found"**
- Activate your virtual environment: `source venv/bin/activate`
- Install dependencies: `pip install -r requirements.txt`

**More help:** See the [Troubleshooting Guide](docs/troubleshooting.md)

## Contributing

Contributions welcome! Please:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

MIT License - feel free to use this for learning and teaching!

## Resources

### Official Documentation
- [Google Gemini API Docs](https://ai.google.dev/gemini-api/docs)
- [LangGraph Documentation](https://langchain-ai.github.io/langgraph/)
- [LangChain Documentation](https://python.langchain.com/)

### Learning More
- [Google AI Studio](https://aistudio.google.com) - Test Gemini API
- [Building Agents with Gemini](https://developers.googleblog.com/en/building-agents-google-gemini-open-source-frameworks/)
- [ReAct Pattern Paper](https://arxiv.org/abs/2210.03629)

### Community
- Open an issue on GitHub
- Check existing examples and discussions
- Share what you've built!

## What's Next?

After completing this code camp:

### Build Your Own Agent
- Use the starter template
- Add custom tools
- Solve a real problem

### Explore Advanced Topics
- Multi-agent systems
- RAG (Retrieval Augmented Generation)
- Streaming responses
- Agent observability and monitoring
- Cost optimization

### Deploy to Production
- Add proper error handling
- Implement rate limiting
- Set up monitoring
- Deploy to cloud (AWS Lambda, Google Cloud Run, etc.)

### Join the Community
- Share your agent on GitHub
- Contribute improvements
- Help others learn

---

**Happy Agent Building! 🤖**

Built with ❤️ for developers learning AI agents

**Get Started:** [Example 1: Hello Agent](examples/01-hello-agent/)
