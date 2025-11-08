# Example 4: LangGraph Agent

A production-ready agent built with LangGraph, featuring stateful workflows, graph-based architecture, and proper error handling.

## What This Example Teaches

- **Graph-Based Architecture** - Nodes, edges, and workflows
- **State Management** - Typed state with LangGraph
- **Production Patterns** - Error handling, logging, structure
- **Conditional Workflows** - Dynamic decision-making in graphs
- **Clean Code** - Separation of concerns, modularity

## Key Concepts

### Graph Architecture

LangGraph represents agent workflows as graphs:

```
     START
       ↓
  call_model (node)
       ↓
  [decision] (conditional edge)
    ↙    ↘
continue   end
   ↓       ↓
call_tools END
   ↓
call_model (loop back)
```

### Nodes vs Edges

**Nodes** = Actions
- `call_model` - Invoke the LLM
- `call_tools` - Execute tools

**Edges** = Flow Control
- Conditional edge - Decides next step
- Normal edge - Fixed connection

### State Management

LangGraph uses typed state that flows through the graph:

```python
class AgentState(TypedDict):
    messages: Annotated[Sequence[BaseMessage], add_messages]
    step_count: int
    max_steps: int
    error: str | None
```

Benefits:
- Type safety
- Clear structure
- Easy debugging
- Built-in message handling

### Comparison with Example 3

**Example 3 (Manual Loop)**
```python
for step in range(max_steps):
    response = call_model()
    if has_tool_calls:
        results = execute_tools()
        add_to_history(results)
    else:
        return final_answer
```

**Example 4 (LangGraph)**
```python
workflow = StateGraph(AgentState)
workflow.add_node("call_model", call_model)
workflow.add_node("call_tools", call_tools)
workflow.add_conditional_edges("call_model", should_continue)
workflow.add_edge("call_tools", "call_model")
app = workflow.compile()
```

LangGraph provides:
- Clearer structure
- Better error handling
- Easier testing
- Graph visualization
- State management
- Checkpointing (for advanced use)

## Running This Example

```bash
# From project root
python examples/04-langgraph-agent/graph_agent.py
```

## Running the Tests

```bash
pytest examples/04-langgraph-agent/test_graph_agent.py -v
```

## Code Structure

### state.py
- `AgentState` - Typed state definition
- Clear documentation of state fields

### tools.py
- LangChain tool wrappers
- Same functionality as Example 3, different interface
- Tool list for binding to model

### graph_agent.py
- `create_agent_graph()` - Build the workflow
- `call_model()` - Node for LLM invocation
- `call_tools()` - Node for tool execution
- `should_continue()` - Conditional edge logic
- `run_agent()` - Execute the graph

## Production Benefits

### 1. Error Handling

Each node can catch and handle errors:
```python
try:
    response = model_with_tools.invoke(messages)
    return {"messages": [response], "error": None}
except Exception as e:
    return {"messages": [AIMessage(...)], "error": str(e)}
```

### 2. State Tracking

Always know where you are:
- Which step
- How many steps taken
- Any errors encountered
- Full message history

### 3. Debugging

LangGraph provides:
- Step-by-step execution
- State inspection
- Graph visualization (with additional tools)
- Clear error messages

### 4. Testing

Easy to test individual nodes:
```python
def test_call_model_node():
    state = {"messages": [...], "step_count": 0, ...}
    result = call_model(state)
    assert result["step_count"] == 1
```

### 5. Extensibility

Easy to add:
- New nodes (e.g., summarization, validation)
- New edges (e.g., retry logic, escalation)
- New state fields (e.g., user preferences, context)

## Try Modifying

### 1. Add a Summarization Node

```python
def summarize(state: AgentState) -> dict:
    # Summarize conversation when it gets long
    if len(state["messages"]) > 10:
        summary = summarize_messages(state["messages"])
        return {"messages": [summary]}
    return {}

workflow.add_node("summarize", summarize)
workflow.add_edge("call_tools", "summarize")
workflow.add_edge("summarize", "call_model")
```

### 2. Add Retry Logic

```python
def should_retry(state: AgentState) -> str:
    if state["error"] and state["step_count"] < state["max_steps"]:
        return "retry"
    return "continue"

workflow.add_conditional_edges(
    "call_model",
    should_retry,
    {"retry": "call_model", "continue": "call_tools", "end": END}
)
```

### 3. Add Validation Node

```python
def validate_response(state: AgentState) -> dict:
    last_message = state["messages"][-1]
    if is_valid(last_message):
        return {"error": None}
    return {"error": "Invalid response"}

workflow.add_node("validate", validate_response)
workflow.add_edge("call_model", "validate")
workflow.add_conditional_edges("validate", ...)
```

### 4. Add Checkpointing

```python
from langgraph.checkpoint.memory import MemorySaver

checkpointer = MemorySaver()
app = workflow.compile(checkpointer=checkpointer)

# Can now resume from any point
```

## When to Use LangGraph

**Use LangGraph when:**
- Building production agents
- Need complex workflows
- Want easy testing and debugging
- Require error recovery
- Need state persistence
- Building team/multi-agent systems

**Stick with simple loops when:**
- Prototyping quickly
- Very simple agent (< 5 steps)
- Learning basics
- No complex branching needed

## What's Next?

You've completed all four examples! Now you can:

1. **Build Your Own Agent**
   - Use the [starter template](../../starter-template/)
   - Combine concepts from all examples
   - Add your own tools and logic

2. **Explore Advanced Topics**
   - Multi-agent systems with LangGraph
   - RAG (Retrieval Augmented Generation)
   - Streaming responses
   - Agent observability
   - Cost tracking and optimization

3. **Deploy to Production**
   - Add proper error handling
   - Implement rate limiting
   - Add monitoring and logging
   - Set up CI/CD
   - Consider cloud deployment (AWS Lambda, Cloud Run, etc.)

## Theory Resources

- [Multi-Step Reasoning](../../docs/01-theory/multi-step-reasoning.md)
- [What Are Agents?](../../docs/01-theory/what-are-agents.md)

## Additional Resources

- [LangGraph Documentation](https://langchain-ai.github.io/langgraph/)
- [LangGraph Tutorials](https://langchain-ai.github.io/langgraph/tutorials/)
- [Agent Patterns](https://blog.langchain.dev/langgraph-multi-agent-workflows/)

## Common Issues

**"Module 'langgraph' not found"**
- Run: `pip install langgraph langchain-google-genai langchain-core`
- Ensure virtual environment is activated

**"Type errors with AgentState"**
- Make sure you're using Python 3.11+
- Import TypedDict from typing
- Check Annotated usage is correct

**"Graph doesn't terminate"**
- Verify should_continue logic
- Check max_steps is being respected
- Ensure conditional edges return valid values

**"Tool calls not executing"**
- Verify tools are bound to model: `llm.bind_tools(TOOLS)`
- Check tool names match exactly
- Ensure ToolMessage is created correctly

## Performance Considerations

- Each graph invocation creates overhead
- State gets passed between nodes (memory usage)
- Consider batching tool calls
- Use checkpointing sparingly (adds overhead)
- Profile your agent to find bottlenecks
