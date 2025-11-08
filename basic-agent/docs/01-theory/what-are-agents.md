# What Are AI Agents?

An introduction to AI agents and how they differ from traditional programs.

## Definition

An **AI agent** is software that:
1. **Perceives** its environment (receives input)
2. **Reasons** about what to do (uses AI/LLM to decide)
3. **Acts** to achieve goals (produces output or calls tools)

## Agent vs Traditional Program

### Traditional Program
```python
def weather_app(city):
    # Fixed logic, no reasoning
    if city == "San Francisco":
        return "Foggy"
    elif city == "Miami":
        return "Sunny"
    else:
        return "Unknown"
```

### AI Agent
```python
def weather_agent(query):
    # Agent reasons about what to do
    # Can handle: "What's the weather in SF?"
    #             "Is it nice in Miami today?"
    #             "Should I bring an umbrella to Seattle?"

    # Agent decides:
    # - What information it needs
    # - Which tools to use
    # - How to respond naturally
```

**Key Difference:** Agents use AI to reason and adapt, not just follow fixed rules.

## The Agent Spectrum

Agents exist on a spectrum of autonomy:

### Level 1: Simple Agent
- Takes input
- Generates response
- No tools, no memory
- Example: ChatGPT in chat mode

### Level 2: Tool-Using Agent
- Can call functions/tools
- Decides when to use them
- Single-step reasoning
- Example: Weather agent (Example 2)

### Level 3: Multi-Step Agent
- Breaks down complex tasks
- Uses multiple tools in sequence
- Maintains conversation state
- Example: Research agent (Example 3)

### Level 4: Production Agent
- Structured workflows
- Error handling and recovery
- State management
- Example: LangGraph agent (Example 4)

### Level 5: Multi-Agent Systems (Beyond this course)
- Multiple agents working together
- Specialized roles
- Coordination and communication

## Key Components of an Agent

### 1. Perception
How the agent receives information:
- User input (text, voice, images)
- Tool results
- External data sources
- System state

### 2. Reasoning
How the agent decides what to do:
- Large Language Model (LLM) - the "brain"
- Prompts and instructions
- Context and memory
- Decision-making logic

### 3. Action
What the agent can do:
- Generate text responses
- Call tools/functions
- Query databases
- Make API calls
- Control systems

### 4. Memory (for advanced agents)
What the agent remembers:
- Conversation history
- Tool results
- User preferences
- Previous interactions

## Real-World Agent Examples

### Customer Support Agent
```
User: "My order hasn't arrived"
Agent:
  1. Perceives: User has an issue
  2. Reasons: Need to check order status
  3. Acts: Calls lookup_order(user_id)
  4. Perceives: Order is delayed
  5. Reasons: Should offer solution
  6. Acts: Provides refund options
```

### Research Agent
```
User: "Summarize recent AI news"
Agent:
  1. Reasons: Need to search for AI news
  2. Acts: Calls web_search("recent AI news")
  3. Perceives: Gets search results
  4. Reasons: Should read top articles
  5. Acts: Calls fetch_article(url) multiple times
  6. Reasons: Now can summarize
  7. Acts: Generates summary
```

### Code Generation Agent
```
User: "Create a function to validate emails"
Agent:
  1. Reasons: Need to write Python code
  2. Acts: Generates code
  3. Reasons: Should test it
  4. Acts: Calls run_tests(code)
  5. Perceives: Test fails
  6. Reasons: Need to fix bug
  7. Acts: Generates fixed version
  8. Acts: Returns working code
```

## When to Use Agents

### Good Use Cases
- Customer support automation
- Research and information gathering
- Code generation and debugging
- Data analysis and insights
- Personal assistants
- Content creation with tools

### When NOT to Use Agents
- Simple fixed workflows (use regular code)
- Real-time requirements (< 100ms response)
- Tasks requiring 100% accuracy
- When explainability is critical
- Very cost-sensitive operations

## Agent Autonomy and Control

### Levels of Human Involvement

**Fully Automated**
- Agent operates independently
- Humans review results later
- Example: Log analysis agent

**Human-in-the-Loop**
- Agent proposes actions
- Human approves before execution
- Example: Email draft agent

**Human-on-the-Loop**
- Agent acts autonomously
- Human can intervene if needed
- Example: Trading agent with stop-loss

**Co-Pilot Mode**
- Agent assists human
- Human makes all decisions
- Example: Code completion

## The Future of Agents

### Trends
- Multi-agent systems (agents working together)
- Embodied agents (robots, IoT devices)
- Persistent agents (always-on assistants)
- Domain-specialized agents (medical, legal, etc.)

### Challenges
- Reliability and accuracy
- Cost and performance
- Security and safety
- Ethics and bias
- Trust and adoption

## Summary

AI agents are:
- Software that perceives, reasons, and acts
- Different from traditional programs (adaptive vs fixed)
- Exist on a spectrum of autonomy
- Powerful for complex, adaptive tasks
- Growing rapidly in capability and adoption

The agents you'll build in this course demonstrate the fundamental patterns that scale to production systems.

## Next Steps

- Learn about [Multi-Step Reasoning](./multi-step-reasoning.md)
- Understand [Tool Calling](./tool-calling-explained.md)
- Build your first agent in [Example 1](../../examples/01-hello-agent/)
