# Multi-Step Reasoning

Understanding how agents break down complex tasks into steps.

## What is Multi-Step Reasoning?

**Multi-step reasoning** is when an agent breaks down a complex task into smaller steps, executing each step and using the results to inform the next step.

### Single-Step Example
```
User: "What is 2 + 2?"
Agent: "4"
```
Simple, one interaction.

### Multi-Step Example
```
User: "Research AI agents and calculate reading time for 3 articles at 15 min each"

Step 1: Agent reasons "I need to search for AI agents first"
        → Calls web_search("AI agents")

Step 2: Agent sees results, reasons "Now I need to calculate reading time"
        → Calls calculator("3 * 15")

Step 3: Agent reasons "I have all information needed"
        → Provides final answer: "I found information about AI agents (shows results).
           Reading 3 articles at 15 minutes each would take 45 minutes."
```

## The ReAct Pattern

Most multi-step agents follow the **ReAct** pattern (Reasoning + Acting):

```
┌─────────────────────────────────────┐
│          Start with Query           │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│   REASON: What should I do next?    │◄──┐
└──────────────┬──────────────────────┘   │
               │                           │
               ▼                           │
┌─────────────────────────────────────┐   │
│    ACT: Call tools or respond       │   │
└──────────────┬──────────────────────┘   │
               │                           │
               ▼                           │
┌─────────────────────────────────────┐   │
│   OBSERVE: What were the results?   │   │
└──────────────┬──────────────────────┘   │
               │                           │
               ▼                           │
       ┌───────────────┐                  │
       │ Done?         │                  │
       └───┬───────┬───┘                  │
           │       │                      │
          Yes      No─────────────────────┘
           │
           ▼
    Final Answer
```

## Example: Research Task

Let's trace through a multi-step reasoning example in detail:

**User Query:** "Find the population of Tokyo and calculate how many school buses would be needed if each holds 50 people"

### Step 1: Initial Reasoning
```
Agent thinks:
- "I need population data for Tokyo"
- "I'll need to search for this information"

Action: web_search("Tokyo population")
Result: "Tokyo has approximately 14 million people"
```

### Step 2: Next Reasoning
```
Agent thinks:
- "I have the population: 14 million"
- "Now I need to divide by 50 (bus capacity)"

Action: calculator("14000000 / 50")
Result: "280000"
```

### Step 3: Final Reasoning
```
Agent thinks:
- "I have all the information I need"
- "I can now provide a complete answer"

Action: Generate final response
Result: "Tokyo has approximately 14 million people.
         To transport everyone in buses holding 50 people each,
         you would need 280,000 buses."
```

## Planning vs Reactive Agents

### Reactive Agent
- Doesn't plan ahead
- Takes one step at a time
- Decides next action based on current state
- More flexible, can adapt to unexpected results

```
while not done:
    decide_next_action_based_on_current_state()
    execute_action()
    observe_results()
```

### Planning Agent
- Creates a plan upfront
- Executes all steps
- Less flexible, but more predictable
- Better for well-defined tasks

```
plan = create_full_plan(task)
for step in plan:
    execute_step(step)
    if step_failed:
        replan()
```

Most agents in this course are **reactive** - they decide each step based on what they've learned so far.

## Chain-of-Thought (CoT) Prompting

Chain-of-thought is a technique to improve reasoning:

### Without CoT
```
User: "What is 15% of 80?"
Agent: "12"
```

### With CoT
```
User: "What is 15% of 80? Think step by step."
Agent: "Let me think through this:
        1. 15% means 15/100 = 0.15
        2. 0.15 * 80 = 12
        Therefore, 15% of 80 is 12."
```

The explicit reasoning helps the agent:
- Make fewer mistakes
- Show its work
- Be more reliable

## When Agents Need Multiple Steps

### Single Step is Enough
- Simple factual questions
- Direct calculations
- Pre-existing knowledge
- No external data needed

### Multiple Steps Required
- Information must be gathered first
- Calculations depend on looked-up data
- Task requires multiple different tools
- Results from one step inform the next
- Complex reasoning chains

## Managing Conversation State

Multi-step agents must track:

### Conversation History
```python
messages = [
    "User: Find weather in SF and calculate...",
    "Assistant: [calls web_search]",
    "Tool: [weather results]",
    "Assistant: [calls calculator]",
    "Tool: [calculation result]",
    "Assistant: Final answer..."
]
```

### Intermediate Results
- What tools have been called
- What results were returned
- What information is still needed
- How many steps have been taken

### State Management Patterns

**Simple List (Example 3)**
```python
messages = []
for step in range(max_steps):
    response = call_model(messages)
    messages.append(response)
    if has_tool_calls:
        results = execute_tools(response)
        messages.append(results)
    else:
        return final_answer
```

**Structured State (Example 4 - LangGraph)**
```python
class AgentState(TypedDict):
    messages: List[Message]
    step_count: int
    tools_used: List[str]
    error: Optional[str]
```

## Stopping Conditions

Agents need to know when to stop:

### 1. Task Complete
- Agent determines it has enough information
- No more tools needed
- Can provide final answer

### 2. Max Steps Reached
- Prevents infinite loops
- Force termination after N steps
- Usually 3-10 steps is reasonable

### 3. Error Occurred
- Tool fails
- Invalid input
- API rate limit
- Stop and report error

### 4. User Interruption
- User cancels
- Timeout
- External signal

## Example: Bad Stopping

```
Step 1: web_search("AI agents")
Step 2: web_search("AI agents definition") <- redundant
Step 3: web_search("what are AI agents") <- redundant
Step 4: web_search("AI agents explained") <- redundant
...
Step 50: MAX_STEPS reached!
```

**Problem:** Agent doesn't recognize it has enough information.

**Solutions:**
- Better prompts: "Once you have enough information, provide your answer"
- Smaller max_steps: Forces agent to work efficiently
- Tool result tracking: Prevent calling same tool repeatedly
- Cost limits: Stop after spending too much on API calls

## Optimizing Multi-Step Reasoning

### Reduce Unnecessary Steps
- Clear prompts about when to stop
- Good tool descriptions
- Provide context upfront

### Parallel Tool Execution
```python
# Sequential (slow)
result1 = tool_a()
result2 = tool_b()
result3 = tool_c()

# Parallel (fast)
results = await asyncio.gather(
    tool_a(),
    tool_b(),
    tool_c()
)
```

### Caching Results
```python
tool_cache = {}

def cached_tool(query):
    if query in tool_cache:
        return tool_cache[query]

    result = expensive_tool(query)
    tool_cache[query] = result
    return result
```

## Debugging Multi-Step Agents

### Add Logging
```python
print(f"Step {step}: Calling {tool_name}")
print(f"Result: {result[:100]}...")
```

### Track Decision Points
```
Step 1: Agent decided to use web_search
        Reason: Need population data
Step 2: Agent decided to use calculator
        Reason: Have data, need to compute
Step 3: Agent decided to finish
        Reason: Have complete answer
```

### Visualize the Flow
```
Query → Search → Calculate → Format → Answer
         ↓         ↓          ↓
      Results   Number    Markdown
```

## Common Patterns

### Search → Calculate → Respond
```
1. Search for information
2. Do math on the results
3. Format and return answer
```

### Verify → Act → Confirm
```
1. Check if action is safe
2. Execute the action
3. Verify it worked
```

### Gather → Synthesize → Present
```
1. Collect data from multiple sources
2. Combine and analyze
3. Format for presentation
```

## Summary

Multi-step reasoning:
- Breaks complex tasks into steps
- Follows the ReAct pattern (Reason → Act → Observe)
- Requires state management
- Needs clear stopping conditions
- Can be optimized with parallelization and caching

Mastering multi-step reasoning is key to building powerful, production-ready agents.

## Next Steps

- Understand [Tool Calling](./tool-calling-explained.md)
- Build a multi-step agent in [Example 3](../../examples/03-research-agent/)
- Learn production patterns in [Example 4](../../examples/04-langgraph-agent/)
