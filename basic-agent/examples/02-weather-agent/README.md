# Example 2: Weather Agent

An agent that can use tools (functions) to access external information - in this case, weather data.

## What This Example Teaches

- **Function/Tool Calling** - How agents decide to use tools
- **Tool Definition Schema** - Structuring tool descriptions for the LLM
- **Multi-turn Conversations** - Agent → Tool → Agent flow
- **Structured Outputs** - Working with JSON data from tools

## Key Concepts

### How Tool Calling Works

```
1. User: "What's the weather in San Francisco?"
   ↓
2. Agent thinks: "I need to use the get_weather tool"
   ↓
3. Agent calls: get_weather(location="San Francisco", date="2024-03-15")
   ↓
4. Tool returns: {"temperature": 18, "condition": "Foggy", ...}
   ↓
5. Agent: "It's 18°C and foggy in San Francisco"
```

### When Agents DON'T Use Tools

The agent is smart enough to know when it doesn't need tools:
- User: "Tell me a joke about weather"
- Agent responds directly without calling get_weather

### Tool Schema Design

The schema tells the agent:
- What the tool does
- What parameters it needs
- What type each parameter is
- Which parameters are required

```python
{
    "name": "get_weather",
    "description": "Get weather forecast...",  # Clear description is key!
    "parameters": {
        "type": "object",
        "properties": {
            "location": {"type": "string", "description": "City name..."},
            "date": {"type": "string", "description": "Date in YYYY-MM-DD..."}
        },
        "required": ["location", "date"]
    }
}
```

## Running This Example

```bash
# From project root
python examples/02-weather-agent/weather_agent.py
```

## Running the Tests

```bash
pytest examples/02-weather-agent/test_weather_agent.py -v
```

## Code Structure

### tools.py
- `get_weather()` - The actual tool function
- `WEATHER_TOOL_SCHEMA` - Tool description for Gemini
- `TOOL_FUNCTIONS` - Maps tool names to implementations

### weather_agent.py
- `weather_agent()` - Main agent logic
- Handles tool calling flow
- Manages multi-turn conversation

## Try Modifying

1. **Add a new tool** - Try adding `get_forecast_5day(location)`
2. **Real API** - Replace simulated data with OpenWeatherMap API
3. **Multiple tools in one query** - "What's the weather in SF and NYC?"
4. **Tool error handling** - What if the API is down?
5. **Caching** - Cache tool results to avoid duplicate calls

## Debugging Tips

The example includes debug output showing:
- When the agent decides to call a tool
- What parameters it passes
- What the tool returns
- The final response

This helps you understand the agent's decision-making process.

## Important Notes

### Tool Description Quality Matters

The agent's ability to use tools correctly depends heavily on clear descriptions:
- ✅ Good: "Get weather forecast for a specific location and date"
- ❌ Bad: "Gets weather"

### Parameter Descriptions Are Critical

```python
# Good - agent knows exactly what format to use
"date": {"type": "string", "description": "Date in YYYY-MM-DD format"}

# Bad - agent might use wrong format
"date": {"type": "string", "description": "The date"}
```

## What's Next?

Move on to [Example 3: Research Agent](../03-research-agent/README.md) to learn about:
- Multi-step reasoning
- Using multiple different tools
- Agent loops and state management
- Compositional tool calling

## Theory Resources

- [Tool Calling Explained](../../docs/01-theory/tool-calling-explained.md)
- [Multi-Step Reasoning](../../docs/01-theory/multi-step-reasoning.md)

## Common Issues

**"Agent isn't calling the tool"**
- Check your tool description - is it clear?
- Make sure your query actually needs the tool
- Verify the tool schema is properly formatted

**"Tool called with wrong parameters"**
- Improve parameter descriptions
- Add examples in the description
- Check parameter types match your expectations

**"AttributeError: 'Part' object has no attribute 'function_call'"**
- Not all parts have function_calls
- Use `hasattr(part, 'function_call')` to check first
