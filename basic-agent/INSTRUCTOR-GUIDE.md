# Gemini Multi-Step Agent Code Camp: Instructor Guide

**Duration:** 90-120 minutes
**Format:** Discord stage presentation + hands-on examples
**Target Audience:** Beginners with advanced IT knowledge

## Table of Contents
- [Overview](#overview)
- [Pre-Camp Preparation](#pre-camp-preparation)
- [Schedule & Timing](#schedule--timing)
- [Segment-by-Segment Guide](#segment-by-segment-guide)
- [Common Student Questions](#common-student-questions)
- [Troubleshooting Tips](#troubleshooting-tips)
- [Post-Camp Follow-up](#post-camp-follow-up)

---

## Overview

### Learning Objectives

By the end of this code camp, students will be able to:
1. Explain what AI agents are and how they differ from regular programs
2. Set up and call the Gemini API
3. Implement basic tool calling for agents
4. Understand and implement multi-step reasoning patterns
5. Use LangGraph for production-ready agents
6. Build their own custom agent using the starter template

### Teaching Philosophy

**Theory-First Approach:**
- Explain the "why" before the "how"
- Use analogies and real-world examples
- Show, don't just tell (live demos are crucial)
- Encourage questions throughout

**Progressive Complexity:**
- Start with simplest possible agent
- Add one concept at a time
- Build on previous examples
- Celebrate small wins

---

## Pre-Camp Preparation

### 1 Week Before

**Repository Setup:**
- [ ] Fork/clone the repository
- [ ] Test all 4 examples work correctly
- [ ] Verify examples run on Windows, Mac, and Linux (or have helpers test)
- [ ] Set up Discord stage channel
- [ ] Prepare screen sharing setup

**API Keys:**
- [ ] Create test Gemini API key
- [ ] Verify free tier limits (5 RPM, 25 RPD)
- [ ] Test all examples respect rate limits
- [ ] Have backup key ready

**Communications:**
- [ ] Send setup instructions to participants 3 days before
- [ ] Include links to platform-specific setup guides
- [ ] Remind students to get API keys before camp
- [ ] Share Discord link and schedule

### 1 Day Before

**Technical Check:**
- [ ] Test Discord stage audio/video
- [ ] Verify screen sharing quality (code readable)
- [ ] Test all example scripts run without errors
- [ ] Have backup examples ready (in case of live demo issues)
- [ ] Clear terminal history for clean demos

**Materials Ready:**
- [ ] Slides loaded (if using)
- [ ] Browser tabs open:
  - Google AI Studio (https://aistudio.google.com)
  - Repository on GitHub
  - Documentation pages
- [ ] Code editor ready with examples
- [ ] Terminal windows prepared

### 30 Minutes Before

**Final Prep:**
- [ ] Test microphone and camera
- [ ] Join Discord stage early
- [ ] Share repository link in chat
- [ ] Post setup instructions again
- [ ] Have water nearby (you'll be talking a lot!)

---

## Schedule & Timing

### Suggested Timeline (120 min version)

| Time | Duration | Section | Key Points |
|------|----------|---------|------------|
| 0:00 | 15 min | Introduction & Setup Check | Welcome, agenda, verify setups |
| 0:15 | 20 min | Agent Fundamentals + Example 1 | Theory + simple agent demo |
| 0:35 | 25 min | Adding Tools + Example 2 | Tool calling concepts + weather agent |
| 1:00 | 30 min | Multi-Step Reasoning + Example 3 | ReAct pattern + research agent |
| 1:30 | 20 min | Production Patterns + Example 4 | LangGraph + production tips |
| 1:50 | 20 min | Q&A + Next Steps | Questions, exercises, resources |
| 2:00 | END | Wrap-up | Thank you, office hours info |

### Compressed Timeline (90 min version)

**Adjustments:**
- Reduce Q&A breaks between sections (save for end)
- Skip some interactive portions
- Show fewer example variations
- Focus on core concepts only
- Extend post-camp office hours instead

---

## Segment-by-Segment Guide

### Segment 1: Introduction & Setup (15 min)

#### Opening (5 min)

**Welcome Script:**
```
"Welcome to the Gemini Multi-Step Agent Code Camp! I'm [Your Name],
and over the next [90-120] minutes, we're going to build AI agents
together—from the absolute basics to production-ready systems.

By the end of today, you'll understand how agents work, how to build
them, and you'll have working code you can customize for your own projects."
```

**Agenda Overview:**
- Show the 4-example progression
- Emphasize hands-on, practical focus
- Mention this is recorded (if applicable)
- Set expectations: theory + live coding

**Housekeeping:**
- Mute when not asking questions
- Use raise hand feature for questions
- Repository link in chat
- Recording will be shared afterward

#### Setup Verification (10 min)

**Quick Poll:** "Who has their environment set up?"
- Python 3.11+ installed? ✓
- Virtual environment created? ✓
- Dependencies installed? ✓
- API key configured? ✓

**For those not ready:**
```
"If you're not set up yet, that's okay! Follow along with the
concepts today, and use the setup guides afterward. The examples
will still be valuable even without running the code yourself."
```

**Live Demo Setup Verification:**
```bash
# Show your screen
cd gemini-agent-codecamp
source venv/bin/activate  # or Windows equivalent
python --version  # Should be 3.11+
python -c "from starter_template.config import Config; Config.display()"
```

#### Why Gemini API? (2 min)

**Key Points:**
- Completely free (no credit card!)
- 5 requests/min, 25/day free tier
- Excellent function calling
- 1M token context window
- Easy to get started

**Show API Studio:** Navigate to https://aistudio.google.com
- "This is where you get your key"
- "Takes 30 seconds, no billing info needed"
- "You can test prompts here too"

---

### Segment 2: Agent Fundamentals + Example 1 (20 min)

#### Theory: What Are Agents? (8 min)

**Core Concept:**
```
"An agent is software that perceives, reasons, and acts.
Think of it like the difference between a calculator and a research assistant.

Calculator: You ask '2+2', it says '4'. Fixed logic.
Assistant: You ask 'help me plan a trip', it figures out what
            information it needs, gathers it, and helps you decide.
            Adaptive reasoning."
```

**The Three Components:**

1. **Perceive** (Input)
   - User queries
   - Tool results
   - Environment data

2. **Reason** (Think)
   - LLM as the "brain"
   - Decision making
   - Planning next steps

3. **Act** (Output)
   - Generate responses
   - Call tools/functions
   - Take actions

**Real-World Examples:**
- "Customer support bot that can check order status"
- "Research agent that can search, read, and summarize"
- "Code assistant that can write, test, and debug"

**Agent vs LLM Distinction:**
- LLM: Just text generation
- Agent: LLM + tools + autonomy

#### Example 1: Hello Agent Demo (12 min)

**Setup:**
```
"Let's build the simplest possible agent. All it does is talk to
Gemini, but it's still technically an agent because it perceives
(your input), reasons (with Gemini), and acts (responds)."
```

**Code Walkthrough:** (Open `examples/01-hello-agent/simple_agent.py`)

**Key Points to Highlight:**

1. **Environment Variables** (lines 10-15)
```python
from dotenv import load_dotenv
load_dotenv()
```
- "Never hardcode API keys!"
- "Always use environment variables"
- "This is why we created .env file"

2. **Client Initialization** (lines 30-35)
```python
client = genai.Client(api_key=api_key)
model = "gemini-2.5-flash"
```
- "One client for all requests"
- "gemini-2.5-flash is fastest, cheapest"
- "Flash is perfect for learning"

3. **Simple Generate** (lines 38-40)
```python
response = client.models.generate_content(
    model=model,
    contents=user_prompt
)
return response.text
```
- "That's it! One API call."
- "Send text, get text back"
- "Foundation for everything else"

**Live Demo:**
```bash
python examples/01-hello-agent/simple_agent.py
```

**Run These Queries:**
1. "Explain what an AI agent is in one sentence"
2. "What's the difference between an agent and a program?"

**After Demo:**
```
"Notice how natural the responses are? The LLM handles all the
language understanding. We just provide the infrastructure."
```

**Checkpoint Questions:**
- "What are the three components of an agent?"
- "Why do we use environment variables for API keys?"
- "What's the difference between an agent and a regular program?"

**Transition:**
```
"This agent can talk, but it can't DO anything. It doesn't know
today's weather, can't calculate things, can't access data.
That's where tools come in. Let's add some!"
```

---

### Segment 3: Adding Tools + Example 2 (25 min)

#### Theory: Tool Calling (10 min)

**Core Concept:**
```
"LLMs are great at language but can't:
- Get real-time data (weather, stocks, news)
- Do precise math (try asking ChatGPT to multiply 2 large numbers)
- Access databases
- Control systems

Tools solve this by letting agents call external functions."
```

**The Tool Calling Flow:**

**Visual Explanation:**
```
User: "What's the weather in Tokyo?"
  ↓
Agent: "I need weather data. I have a get_weather tool.
        Let me call: get_weather(location='Tokyo')"
  ↓
System: Executes function → Returns: {temp: 22, condition: "Sunny"}
  ↓
Agent: "It's 22°C and sunny in Tokyo."
```

**Tool Schema Importance:**

Show this comparison:
```python
# Bad tool description
"description": "Weather function"

# Good tool description
"description": "Get current weather for any city. Returns temperature
                in Celsius, condition, and humidity. Use when user
                asks about weather."
```

**Emphasize:**
- "The agent decides when to use tools based on the description"
- "Clear descriptions = better tool selection"
- "Parameters need good descriptions too"

**When Agents DON'T Use Tools:**

Important point:
```
User: "Tell me a joke about weather"
Agent: [responds directly, no tool call]

Why? Agent knows it doesn't need real weather data for a joke.
```

#### Example 2: Weather Agent Demo (15 min)

**Setup:**
```
"Now let's give our agent a superpower: the ability to check weather.
We'll see how the agent decides when to use this tool."
```

**Code Walkthrough:** (Open `examples/02-weather-agent/weather_agent.py`)

**1. Tool Definition** (show `tools.py` first)

```python
def get_weather(location: str, date: str) -> Dict[str, Any]:
    """Get weather forecast..."""
    # Implementation
```

**Key Points:**
- "This is just a Python function"
- "Could call real weather API (OpenWeatherMap, etc.)"
- "We're simulating for simplicity"

**2. Tool Schema** (lines 75-95 in tools.py)

```python
WEATHER_TOOL_SCHEMA = {
    "function_declarations": [{
        "name": "get_weather",
        "description": "Get weather forecast for a specific location and date",
        "parameters": {
            "type": "object",
            "properties": {
                "location": {
                    "type": "string",
                    "description": "City name (e.g., 'San Francisco', 'Tokyo')"
                }
            }
        }
    }]
}
```

**Highlight:**
- "This tells Gemini about the tool"
- "Name must match function name exactly"
- "Description is how agent decides to use it"
- "Parameters follow JSON Schema format"

**3. Agent Logic** (weather_agent.py lines 40-70)

Walk through the flow:

```python
# 1. First call with tools
response = client.models.generate_content(
    model=model,
    contents=user_prompt,
    config=types.GenerateContentConfig(tools=[WEATHER_TOOL_SCHEMA])
)

# 2. Check if agent wants to call tool
if response.candidates[0].content.parts[0].function_call:
    # 3. Execute the tool
    tool_call = response.candidates[0].content.parts[0].function_call
    result = get_weather(**tool_call.args)

    # 4. Send results back to agent
    final_response = client.models.generate_content(...)
```

**Emphasize the Multi-Turn Pattern:**
```
Turn 1: User → Agent (with tools available)
        Agent decides: "I need the weather tool"
Turn 2: Tool executes → Agent
        Agent gets result
Turn 3: Agent → User
        Agent formulates natural response
```

**Live Demo:**
```bash
python examples/02-weather-agent/weather_agent.py
```

**Run These Queries:**
1. "What's the weather in San Francisco on 2024-03-15?"
   - Watch it call the tool
2. "Tell me a joke about the weather"
   - Watch it NOT call the tool
3. "Compare weather in Miami and Seattle on 2024-03-20"
   - If time allows, show it can call tool multiple times

**Point Out the Debug Output:**
```
→ Sending query to agent: What's the weather...
→ Agent is calling 1 tool(s)
  • Calling tool: get_weather({'location': 'San Francisco', 'date': '2024-03-15'})
  • Tool result: {'temperature': 18, 'condition': 'Foggy', ...}
→ Sending tool results back to agent for final response
```

"This is why we added logging—you can see the agent's decision process!"

**Interactive Moment:**
```
"What query should we try? Anyone have a city they want to check?"
[Take 1-2 suggestions from students]
```

**Checkpoint Questions:**
- "What's the difference between the tool function and the tool schema?"
- "Why doesn't the agent call the tool for joke questions?"
- "What happens between the first and final response?"

**Transition:**
```
"Now we can use ONE tool. But what if a task needs multiple steps?
Like: search for information, then calculate something with it,
then format the result? That's multi-step reasoning!"
```

---

### Segment 4: Multi-Step Reasoning + Example 3 (30 min)

#### Theory: Multi-Step Reasoning (12 min)

**Core Concept:**
```
"Multi-step reasoning is when an agent breaks down a complex task
into smaller steps, executes each step, and uses the results to
inform the next step."
```

**The ReAct Pattern:**

**Visual on screen/slides:**
```
┌─────────────────┐
│  User Query     │
└────────┬────────┘
         ↓
    ┌────────────┐
    │  REASON    │  "What should I do next?"
    └────┬───────┘
         ↓
    ┌────────────┐
    │   ACT      │  Call tools or respond
    └────┬───────┘
         ↓
    ┌────────────┐
    │  OBSERVE   │  What were the results?
    └────┬───────┘
         ↓
      ┌──────┐
      │ Done?│
      └─┬──┬─┘
       NO YES
        ↓  ↓
    (loop) Final Answer
```

**Real Example Walkthrough:**

"Let's trace through this query:
'Find Tokyo's population and calculate how many buses are needed if each holds 50 people'"

**Step-by-step:**
```
Step 1:
  Reason: "I need population data"
  Act: web_search("Tokyo population")
  Observe: "14 million people"

Step 2:
  Reason: "Now I can calculate buses needed"
  Act: calculator("14000000 / 50")
  Observe: "280000"

Step 3:
  Reason: "I have all the info I need"
  Act: Generate final answer
```

**Key Concepts:**

**1. State Management**
```
"The agent needs to remember:
- What tools it's called
- What results it got
- What it still needs to do
This is conversation history."
```

**2. Stopping Conditions**
```
"How does it know when to stop?
1. Task is complete (no more tools needed)
2. Max steps reached (safety limit)
3. Error occurred"
```

Show code for max_steps:
```python
for step in range(max_steps):  # Usually 3-10
    # agent logic
```

"Without max_steps, agent could loop forever!"

**3. Planning vs Reactive**

```
Reactive (what we're doing):
- Decide next step based on current state
- More flexible
- Can adapt to unexpected results

Planning:
- Create full plan upfront
- Execute all steps
- Less flexible but more predictable
```

#### Example 3: Research Agent Demo (18 min)

**Setup:**
```
"Let's build an agent with THREE tools that can work together:
1. web_search - Find information
2. calculator - Do math
3. format_results - Present nicely

Watch how it composes these to solve complex tasks."
```

**Code Walkthrough:** (Open `examples/03-research-agent/research_agent.py`)

**1. Multiple Tools** (show tools.py briefly)

```
"Three tools, three schemas, one TOOL_FUNCTIONS dictionary:
- web_search: Simulated search results
- calculator: Math operations (with security warnings!)
- format_results: Output formatting"
```

**Emphasize Security:**
```python
# WARNING: eval is dangerous - this is for educational purposes only!
```

"In production, NEVER use eval()! Use sympy, mathjs, or restricted AST evaluation."

**2. The Agent Loop** (lines 40-100)

Key parts to show:

```python
# Track conversation
contents = [types.Content(role="user", parts=[...])]

for step in range(max_steps):
    # 1. Call model
    response = client.models.generate_content(
        model=model,
        contents=contents,  # Full history
        config=types.GenerateContentConfig(tools=[TOOL_SCHEMAS])
    )

    # 2. Check for tool calls
    if not function_calls:
        return final_answer  # We're done!

    # 3. Execute all tools
    for tool_call in function_calls:
        result = TOOL_FUNCTIONS[tool_name](**tool_args)
        function_responses.append(result)

    # 4. Add to conversation
    contents.append(types.Content(role="user", parts=function_responses))

    # Loop continues with updated context
```

**Highlight:**
- "Each iteration, agent sees ALL previous messages"
- "Tool results become part of the conversation"
- "Agent builds on previous knowledge"

**Live Demo:**
```bash
python examples/03-research-agent/research_agent.py
```

**Example 1:** (Watch multi-step reasoning)
```
Query: "Search for information about AI agents and calculate
        reading time for 3 articles at 15 minutes each"

Expected flow:
Step 1: web_search("AI agents")
Step 2: calculator("3 * 15")
Step 3: Final answer with both results
```

**Point out the logging:**
```
→ Step 1/5
  • Agent is calling 1 tool(s)
    - web_search({'query': 'AI agents'})
      Result: [search results...]

→ Step 2/5
  • Agent is calling 1 tool(s)
    - calculator({'expression': '3 * 15'})
      Result: 45

→ Agent reached final answer
```

"See how it planned the steps? First gather info, then calculate!"

**Example 2:** (If time allows)
```
Query: "What is 2 to the power of 10, and format the result in markdown?"

Expected:
Step 1: calculator("pow(2, 10)")
Step 2: format_results("1024", "markdown")
```

**Interactive Moment:**
```
"What's a task that would need multiple steps? Give me ideas!"
[Take 1-2 suggestions and try them if time allows]
```

**Common Patterns to Point Out:**

1. **Search → Calculate → Format**
   - Information gathering → Processing → Presentation

2. **Tool Chaining**
   - Output of one tool → Input to next tool

3. **Parallel vs Sequential**
   - Some tools can run in parallel
   - Others depend on previous results

**Troubleshooting Demo (if time):**

Show what happens with unclear queries:
```
Query: "Do something"
Result: Agent might not know what to do, reaches max steps
```

"This is why clear user queries help!"

**Checkpoint Questions:**
- "What's the ReAct pattern?"
- "Why do we need max_steps?"
- "How does the agent remember previous tool results?"

**Transition:**
```
"You now know how to build functional multi-step agents! But if
you're going to production, you want better structure, error
handling, and maintainability. That's where LangGraph comes in."
```

---

### Segment 5: Production Patterns + Example 4 (20 min)

#### Theory: Why Frameworks? (8 min)

**The Problem with Manual Loops:**

Show Example 3 code again:
```python
for step in range(max_steps):
    response = call_model()
    if has_tool_calls:
        execute_tools()
    # etc...
```

**Issues:**
- Hard to test individual steps
- Error handling is messy
- Difficult to add features (retries, validation, etc.)
- State management is manual
- Not visualizable

**LangGraph Solution:**

**Visual diagram:**
```
     START
       ↓
  call_model (node)
       ↓
  [should_continue?] (conditional edge)
    ↙    ↘
continue   end
   ↓       ↓
call_tools END
   ↓
call_model (edge back)
```

**Benefits:**
1. **Clear Structure** - Nodes = actions, Edges = flow
2. **Easy Testing** - Test each node independently
3. **Error Handling** - Built-in error propagation
4. **State Management** - Typed state object
5. **Extensibility** - Easy to add nodes/edges
6. **Visualization** - Can generate flow diagrams

**When to Use Each Approach:**

```
Simple Loop (Examples 1-3):
- Prototyping
- Simple agents (< 10 steps)
- Learning
- One-off scripts

LangGraph (Example 4):
- Production systems
- Complex workflows
- Multiple developers
- Long-term maintenance
- Anything customer-facing
```

#### Example 4: LangGraph Agent Demo (12 min)

**Setup:**
```
"Let's see the same multi-step agent, but production-ready with
LangGraph. Same capabilities, better structure."
```

**Code Walkthrough:** (Open `examples/04-langgraph-agent/graph_agent.py`)

**1. State Definition** (show state.py first)

```python
class AgentState(TypedDict):
    messages: Annotated[Sequence[BaseMessage], add_messages]
    step_count: int
    max_steps: int
    error: str | None
```

**Key points:**
- "Typed state = fewer bugs"
- "add_messages is special reducer (appends, doesn't replace)"
- "Can add any fields you need"

**2. Nodes** (lines 30-80)

Show call_model node:
```python
def call_model(state: AgentState) -> dict:
    """Node that calls the LLM"""
    messages = state["messages"]
    response = model_with_tools.invoke(messages)
    return {
        "messages": [response],
        "step_count": state["step_count"] + 1
    }
```

"Nodes are just functions that take state and return updates."

Show call_tools node:
```python
def call_tools(state: AgentState) -> dict:
    """Node that executes tools"""
    # Extract and execute tool calls
    return {"messages": tool_responses}
```

"Each node has one job. Clean and testable!"

**3. Conditional Edge** (lines 90-110)

```python
def should_continue(state: AgentState) -> str:
    """Decide whether to continue or end"""
    if state["error"]:
        return "end"
    if state["step_count"] >= state["max_steps"]:
        return "end"
    if has_tool_calls:
        return "continue"
    return "end"
```

"This is where decision logic lives. Returns next step name."

**4. Graph Construction** (lines 120-140)

```python
workflow = StateGraph(AgentState)

# Add nodes
workflow.add_node("call_model", call_model)
workflow.add_node("call_tools", call_tools)

# Set entry
workflow.set_entry_point("call_model")

# Add edges
workflow.add_conditional_edges(
    "call_model",
    should_continue,
    {"continue": "call_tools", "end": END}
)
workflow.add_edge("call_tools", "call_model")

# Compile
app = workflow.compile()
```

**Visual walkthrough:**
```
"Let's trace the flow:
1. Start at call_model
2. should_continue decides: continue or end?
3. If continue: go to call_tools
4. From call_tools: always back to call_model
5. Loop until should_continue says 'end'"
```

**Comparison with Example 3:**

| Example 3 (Loop) | Example 4 (LangGraph) |
|------------------|----------------------|
| One big function | Separate node functions |
| Manual state tracking | Typed state object |
| if/else for flow | Conditional edges |
| Hard to visualize | Can generate diagrams |
| Harder to test | Easy to unit test |

**Live Demo:**
```bash
python examples/04-langgraph-agent/graph_agent.py
```

**Run Example:**
```
Query: "Search for LangGraph information and calculate 15 * 24"

Expected flow:
→ Step 1: Calling model
  → Tool calls found, continuing
  • Executing tools
    - web_search(...)
→ Step 2: Calling model
  → Tool calls found, continuing
  • Executing tools
    - calculator(...)
→ Step 3: Calling model
  → No tool calls, ending with final answer
```

**Production Features to Highlight:**

1. **Error Handling:**
```python
try:
    response = model_with_tools.invoke(messages)
    return {"messages": [response], "error": None}
except Exception as e:
    return {"messages": [...], "error": str(e)}
```

2. **Logging:**
"Notice all the status messages? Makes debugging easy!"

3. **State Inspection:**
"At any point, you can inspect state to see what's happening"

4. **Extensibility:**
```
"Want to add a validation node?
  workflow.add_node('validate', validate_func)
  workflow.add_edge('call_model', 'validate')

Easy to extend without breaking existing code!"
```

**When You'd Use This:**

- Customer-facing applications
- Long-running agents
- Team projects
- Anything that needs maintenance
- Production deployments

**Checkpoint Questions:**
- "What's the difference between a node and an edge?"
- "Why use LangGraph instead of a simple loop?"
- "What goes in the AgentState?"

**Transition to Q&A:**
```
"That's the complete progression! You've now seen:
1. Simple agent (Hello)
2. Tool calling (Weather)
3. Multi-step reasoning (Research)
4. Production patterns (LangGraph)

Let's open it up for questions!"
```

---

### Segment 6: Q&A + Next Steps (20 min)

#### Structured Q&A (15 min)

**Q&A Strategy:**
- Take 3-5 questions
- Group similar questions
- Demo answers when possible
- Keep responses concise (2-3 min each)

**If No Questions Initially:**

Prompt with common ones:
```
"Here are questions I often get:
- How do I add my own custom tool?
- Can I use other LLM APIs besides Gemini?
- How do I handle rate limits in production?
- What's the best way to test agents?
Who wants to hear about any of these?"
```

#### Next Steps & Exercises (5 min)

**Immediate Next Steps:**

**1. Build Something Today:**
```
"Use the starter template right now:
  cp -r starter-template/ my-agent/
  cd my-agent/
  python main.py

Start simple, add complexity gradually."
```

**2. Suggested Exercises:**

**Easy (1-2 hours):**
- Modify Example 1 to remember conversation history
- Add a new city to Example 2's weather data
- Create a custom calculator function in Example 3

**Medium (3-5 hours):**
- Build a "personal assistant" agent with 3 custom tools
- Create a research agent that can summarize articles
- Add real API calls (OpenWeatherMap, NewsAPI, etc.)

**Hard (Full day):**
- Build a multi-agent system with LangGraph
- Create an agent that can read and analyze files
- Deploy an agent to AWS Lambda or Google Cloud Run

**3. Learning Path:**
```
Week 1: Master the 4 examples
Week 2: Build your own agent with starter template
Week 3: Add real APIs and tools
Week 4: Deploy to production
```

**4. Resources:**

Point to:
- Theory documentation in repo
- Gemini API docs
- LangGraph tutorials
- Community Discord/forum

**5. Office Hours (if applicable):**
```
"I'll be available for office hours:
- [Day/Time]
- Link: [Discord/Zoom link]
- Come with specific questions or show your projects!"
```

#### Wrap-up

**Final Message:**
```
"You now have everything you need to build AI agents:

✓ Understanding of what agents are
✓ 4 working examples (simple → production)
✓ Starter template to build your own
✓ Documentation for reference
✓ Community support

The best way to learn is to build. Start with something simple
that solves a real problem for you. Then share it!

Thank you for joining, and I can't wait to see what you build!"
```

**Post-Camp:**
- Share recording link
- Post additional resources in chat
- Encourage students to share their projects
- Schedule follow-up session (optional)

---

## Common Student Questions

### Setup & Environment

**Q: "Can I use Python 3.10 instead of 3.11?"**
A: Python 3.11+ is required for some type hints (especially in LangGraph). You could modify the code to work with 3.10, but it's easier to upgrade Python.

**Q: "Do I need to use a virtual environment?"**
A: Highly recommended! It prevents dependency conflicts and makes the project portable. Show how to create one quickly.

**Q: "My API key isn't working."**
A: Common issues:
1. Not in `.env` file (show file location)
2. Spaces in the key (show correct format)
3. `.env` not in root directory
4. Need to restart terminal after creating `.env`

**Q: "I'm getting rate limit errors."**
A: Free tier is 5 req/min, 25 req/day. Solutions:
- Add `time.sleep(12)` between requests
- Use fewer examples
- Wait for reset (next minute/day)
- Consider upgrading if needed long-term

### Conceptual Questions

**Q: "What's the difference between an agent and ChatGPT?"**
A: Great question! ChatGPT is a chatbot interface. Our agents can:
- Call external functions (tools)
- Access real-time data
- Perform actions
- Be customized for specific tasks

**Q: "When should I use agents vs regular code?"**
A: Use agents when:
- Tasks require reasoning/adaptation
- Natural language input
- Complex, multi-step workflows
- Requirements change frequently

Use regular code when:
- Fixed workflow
- Performance critical (< 100ms)
- 100% accuracy required
- No language understanding needed

**Q: "Are agents reliable enough for production?"**
A: They're getting there! Tips for production:
- Extensive testing
- Human approval for critical actions
- Retry logic and error handling
- Monitoring and logging
- Start with low-risk tasks

**Q: "How do agents compare to AutoGPT or LangChain?"**
A: Different approaches:
- Our examples: Educational, foundational understanding
- LangChain: Framework with many pre-built components
- AutoGPT: Autonomous agent that sets its own goals
- Each has pros/cons depending on use case

### Tool Calling

**Q: "Can I call real APIs instead of simulated data?"**
A: Absolutely! Replace the simulated functions with real API calls:
```python
def get_weather(location: str, date: str):
    response = requests.get(
        f"https://api.openweathermap.org/data/2.5/weather?q={location}"
    )
    return response.json()
```
Keep the same schema, just change the implementation.

**Q: "How many tools can an agent have?"**
A: Technical limit is high (dozens). Practical limit:
- 5-10 tools: Agent chooses reliably
- 10-20 tools: Group by category or use routing
- 20+: Consider specialized sub-agents

**Q: "What if my tool takes a long time to execute?"**
A: Options:
- Async/parallel execution (await multiple tools)
- Streaming updates to user ("Searching...")
- Break into smaller tools
- Cache results when possible

**Q: "How do I test tools without hitting APIs?"**
A: Use mocking:
```python
from unittest.mock import Mock, patch

@patch('my_module.api_call')
def test_tool(mock_api):
    mock_api.return_value = {"result": "test"}
    assert my_tool("query") == expected
```

### Multi-Step Reasoning

**Q: "Why does my agent loop forever?"**
A: Common causes:
1. No max_steps set (always set it!)
2. Tools return unclear results
3. Agent doesn't recognize completion

Solutions:
- Set reasonable max_steps (3-10)
- Improve tool descriptions
- Add clearer termination logic
- Check logs to see where it's stuck

**Q: "How does the agent decide what to do next?"**
A: The LLM reasons based on:
- Original user query
- Tools available (descriptions!)
- Results from previous tools
- Its training on reasoning patterns

It's not perfect, but improves with:
- Better prompts
- Clearer tool descriptions
- Examples in descriptions

**Q: "Can I control the order of tool calls?"**
A: Not directly, but you can influence it:
- System prompts ("First search, then calculate")
- Tool descriptions ("Use this after gathering data")
- Chain tools explicitly (output of one → input of next)
- Use LangGraph with explicit node ordering

**Q: "What if a tool fails?"**
A: Agent should handle gracefully:
```python
try:
    result = tool_function(params)
    return {"result": result, "error": None}
except Exception as e:
    return {"result": None, "error": str(e)}
```
Agent can then decide whether to retry, use different tool, or inform user.

### LangGraph & Production

**Q: "Do I need to use LangGraph?"**
A: No! It's optional:
- Learning: Start with simple loops (Examples 1-3)
- Prototypes: Simple loops are fine
- Production: LangGraph recommended
- Complex workflows: LangGraph is very helpful

**Q: "Can I deploy these agents?"**
A: Yes! Deployment options:
- AWS Lambda (serverless)
- Google Cloud Run (containers)
- Heroku/Railway (simple hosting)
- Traditional VPS (DigitalOcean, etc.)

Key considerations:
- Environment variables (API keys)
- Dependency management
- Error handling
- Monitoring/logging
- Rate limiting

**Q: "How do I handle costs in production?"**
A: Important for production:
- Track API usage
- Set budget limits
- Implement request caps
- Cache repeated queries
- Use cheaper models when possible (Gemini Flash)
- Monitor and alert on unusual usage

**Q: "What about security?"**
A: Critical considerations:
1. Never expose API keys
2. Validate all user inputs
3. Limit tool permissions (don't let agents delete data!)
4. Rate limiting
5. Audit logs of all actions
6. Human approval for critical operations

### Advanced Topics

**Q: "Can I use other LLMs besides Gemini?"**
A: Yes! The patterns work with any LLM:
- OpenAI (GPT-4, GPT-3.5)
- Anthropic (Claude)
- Open-source (Llama, Mistral)
- Just change the client and API calls
- LangChain makes this easier (unified interface)

**Q: "What about streaming responses?"**
A: Gemini supports streaming:
```python
response = client.models.generate_content(
    model=model,
    contents=prompt,
    stream=True
)
for chunk in response:
    print(chunk.text, end='')
```
Makes UX better for long responses!

**Q: "Can agents work with images/video/audio?"**
A: Gemini is multimodal!
```python
response = client.models.generate_content(
    model="gemini-pro-vision",
    contents=[prompt, image_data]
)
```
Agents can analyze images, extract information, and reason about them.

**Q: "How do I make agents more reliable?"**
A: Best practices:
1. Extensive testing (unit + integration tests)
2. Clear, specific prompts
3. Good tool descriptions
4. Error handling everywhere
5. Validation of tool outputs
6. Retry logic for transient failures
7. Human review for critical decisions
8. Start with low-risk tasks
9. Monitor and iterate

---

## Troubleshooting Tips

### During Presentation

**Demo Fails:**
- Stay calm ("Let me show you the expected output from earlier")
- Have screenshots ready as backup
- Explain what SHOULD happen
- Move on quickly

**Audio/Video Issues:**
- Have backup communication channel (Discord chat)
- Prepare slides/notes students can follow independently
- Consider breaking and resuming

**Student Can't Follow Along:**
- Remind them recording will be available
- Encourage following concepts, not live coding
- Offer office hours for setup help

**Running Over Time:**
- Skip Example 4 demo (show code only)
- Reduce Q&A during segments
- Extend Q&A session afterward

**Too Much Time Remaining:**
- Take more questions
- Show additional example variations
- Live code a custom tool
- Discuss advanced topics

### Technical Issues

**API Rate Limits During Demo:**
Prevention:
- Use a separate API key just for demos
- Space out example runs
- Pre-run examples and have output ready

If it happens:
- Show pre-recorded output
- Use cached responses
- Skip to next example

**Code Doesn't Run:**
- Always test everything before starting
- Have backup workspace ready
- Know how to quickly rollback changes

**Student Reports Bug:**
- Note it for later investigation
- Don't spend > 2 minutes debugging during camp
- Offer to help in office hours
- Continue with lesson

---

## Post-Camp Follow-up

### Immediately After (Same Day)

- [ ] Share recording link in Discord/email
- [ ] Post slides/resources
- [ ] Thank participants
- [ ] Ask for feedback (quick survey)

### Within 1 Week

- [ ] Review feedback and questions
- [ ] Create FAQ document from Q&A
- [ ] Share student projects (with permission)
- [ ] Schedule office hours if needed
- [ ] Update materials based on feedback

### Ongoing

- [ ] Maintain community channel
- [ ] Share interesting agent projects
- [ ] Post updates when new features added
- [ ] Consider advanced follow-up sessions

---

## Instructor Self-Assessment

After each code camp, reflect:

**What Went Well:**
- Which examples resonated most?
- What analogies worked?
- Were demos smooth?
- Good questions from students?

**What to Improve:**
- Timing issues?
- Confusing explanations?
- Technical problems?
- Missing content?

**Action Items:**
- Update materials
- Refine talking points
- Fix bugs in examples
- Add clarifications to docs

---

## Quick Reference

### Essential Commands

```bash
# Setup verification
python --version
which python
source venv/bin/activate

# Run examples
python examples/01-hello-agent/simple_agent.py
python examples/02-weather-agent/weather_agent.py
python examples/03-research-agent/research_agent.py
python examples/04-langgraph-agent/graph_agent.py

# Testing
pytest examples/ -v

# Code quality
black .
ruff check .
```

### Key Files

- `plan.md` - Full specification
- `CLAUDE.md` - Development guidelines
- `README.md` - Student-facing documentation
- `SETUP.md` - Quick setup guide
- `docs/troubleshooting.md` - Common issues

### Key URLs

- Gemini API Studio: https://aistudio.google.com
- Repository: [Your GitHub URL]
- LangGraph Docs: https://langchain-ai.github.io/langgraph/
- Discord: [Your Discord Link]

---

## Final Tips for Instructors

### Presentation Style

**Energy & Enthusiasm:**
- Show genuine excitement about agents
- Use "we" language ("let's build", "we're going to")
- Celebrate small wins ("It works!")

**Clarity:**
- Speak clearly and not too fast
- Define jargon before using it
- Repeat important concepts
- Use analogies liberally

**Engagement:**
- Ask questions frequently
- Encourage questions anytime
- Use students' names if possible
- Share personal experiences

**Technical Demos:**
- Zoom in (make code readable!)
- Type slowly or have code ready to paste
- Explain as you go
- Point to specific lines of code

### Common Pitfalls to Avoid

- Going too fast (check in regularly)
- Assuming knowledge (define everything)
- Skipping errors (acknowledge and explain them)
- Not testing demos beforehand
- Reading slides word-for-word
- Ignoring questions
- Going over time

### Making It Memorable

- Start and end strong
- Tell stories (when you built your first agent, etc.)
- Show real-world applications
- Make it practical and applicable
- Leave them excited to build

### Remember

**Your Goal:** Students leave understanding agents and feeling empowered to build their own.

**Success Metrics:**
- Students can explain what agents are
- Students can run all 4 examples
- Students feel confident to try building their own
- Students know where to get help

**Most Important:** Have fun! Your enthusiasm is contagious.

---

## Emergency Contacts

**Technical Issues:**
- [IT Support Contact]
- [Backup Presenter]

**Platform Issues:**
- [Discord Admin]
- [Alternative Platform]

**Last Resort:**
- Reschedule and send apology + rescheduled date
- Share materials for self-study in the meantime

---

Good luck with your code camp! You've got this. 🚀
