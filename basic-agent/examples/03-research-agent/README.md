# Example 3: Research Agent

A multi-step agent that can use multiple tools and perform complex reasoning to solve tasks.

## What This Example Teaches

- **Multi-Step Reasoning** - Breaking complex tasks into steps
- **Multiple Tools** - Using different tools in combination
- **Agent Loops** - The ReAct pattern (Reason + Act + Observe)
- **State Management** - Tracking conversation history across turns
- **Compositional Intelligence** - Combining tools to solve complex problems

## Key Concepts

### The ReAct Pattern

This agent follows the **ReAct** (Reason + Act) pattern:

```
Step 1: Reason
  ↓
Step 2: Act (call tools)
  ↓
Step 3: Observe (get results)
  ↓
Step 4: Repeat until done
```

### Multi-Step Example

**Query:** "Search for AI agents and calculate reading time for 3 articles at 15 min each"

```
Step 1:
  Agent reasons: "I need to search for information first"
  Action: web_search("AI agents")
  Result: [search results...]

Step 2:
  Agent reasons: "Now I need to calculate the reading time"
  Action: calculator("3 * 15")
  Result: "45"

Step 3:
  Agent reasons: "I have all the information I need"
  Final Answer: "I found information about AI agents. Reading 3 articles
                 at 15 minutes each would take 45 minutes."
```

### State Management

The agent maintains conversation history:
- User's original query
- Each model response
- All tool calls and results
- Final answer

This context allows the agent to:
- Reference previous tool results
- Build on earlier reasoning
- Maintain coherent multi-step plans

## Running This Example

```bash
# From project root
python examples/03-research-agent/research_agent.py
```

Watch the debug output to see the agent's decision-making process!

## Running the Tests

```bash
pytest examples/03-research-agent/test_research_agent.py -v
```

## Code Structure

### tools.py
- `web_search()` - Simulated web search
- `calculator()` - Math operations (with security warnings)
- `format_results()` - Format output in different styles
- `TOOL_SCHEMAS` - All tool definitions for Gemini
- `TOOL_FUNCTIONS` - Tool name → implementation mapping

### research_agent.py
- `research_agent()` - Multi-step agent loop
- Manages conversation history
- Executes tools and handles responses
- Implements termination conditions

## The Agent Loop

```python
for step in range(max_steps):
    # 1. Call model with current conversation history
    response = client.models.generate_content(
        model=model,
        contents=contents,  # Full conversation history
        tools=tools
    )

    # 2. Check if agent wants to use tools
    if no_tool_calls:
        return final_answer

    # 3. Execute all tool calls
    for tool_call in function_calls:
        result = execute_tool(tool_call)
        add_to_history(result)

    # 4. Continue loop (agent will see tool results)
```

## Try Modifying

1. **Add new tools**
   - Image search
   - File operations
   - API calls

2. **Improve tool composition**
   - Parallel tool execution
   - Tool result caching
   - Conditional tool chains

3. **Better state management**
   - Track which tools have been used
   - Limit redundant tool calls
   - Add cost tracking

4. **Smarter termination**
   - Check if query is fully answered
   - Ask user for clarification
   - Summarize findings at each step

5. **Real APIs**
   - Replace simulated search with real API
   - Use WolframAlpha for calculations
   - Add weather, news, etc.

## Debugging Multi-Step Agents

The example includes detailed logging:
- Step number
- Tools called with arguments
- Tool results (abbreviated)
- Final answer

Use this to understand:
- When agent decides to use tools
- How it chains tools together
- Why it stops (or doesn't stop)

## Important Notes

### Max Steps Prevent Infinite Loops

Without `max_steps`, an agent could loop forever. Always set a reasonable limit (3-10 steps typically).

### Conversation History Grows

Each tool call adds to the context. With many steps:
- Token usage increases
- Costs increase (for paid APIs)
- Response time increases

Consider summarizing or truncating old context.

### Tool Order Matters

The agent decides tool order. You can influence this with:
- Clear tool descriptions
- Good parameter descriptions
- Examples in descriptions
- System prompts (not shown in this example)

### Security Warning

The calculator uses `eval()` for simplicity. **Never use eval() in production!**

Use safe alternatives:
- `sympy.sympify()` with sandboxing
- `py_expression_eval` library
- mathjs parser
- Restricted AST evaluation

## What's Next?

Move on to [Example 4: LangGraph Agent](../04-langgraph-agent/README.md) to learn about:
- Production-ready agent patterns
- Graph-based workflows
- Proper state management with LangGraph
- Error handling and recovery
- Conditional workflows

## Theory Resources

- [Multi-Step Reasoning](../../docs/01-theory/multi-step-reasoning.md)
- [Tool Calling Explained](../../docs/01-theory/tool-calling-explained.md)
- [What Are Agents?](../../docs/01-theory/what-are-agents.md)

## Common Issues

**"Agent loops forever"**
- Check max_steps is set
- Verify termination condition works
- Look for tool calls that always return "need more info"

**"Agent doesn't use tools"**
- Improve tool descriptions
- Make query more specific
- Check tool parameters are clear

**"Agent calls same tool repeatedly"**
- Tool results might be unclear
- Agent might not understand it has enough info
- Consider adding "tools used" tracking

**"Too many steps needed"**
- Query might be too complex
- Break into smaller queries
- Add intermediate summarization
- Increase max_steps

**"Token limit exceeded"**
- Reduce max_steps
- Summarize old conversation history
- Use shorter tool descriptions
- Truncate large tool results
