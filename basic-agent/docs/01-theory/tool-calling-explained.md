# Tool Calling Explained

Understanding how AI agents use functions and tools to extend their capabilities.

## What is Tool Calling?

**Tool calling** (also called function calling) is when an AI agent calls external functions or APIs to perform tasks it can't do on its own.

### Why Agents Need Tools

LLMs like Gemini are great at:
- Understanding language
- Reasoning and planning
- Generating text

But they can't:
- Get real-time data (weather, stock prices, news)
- Perform exact calculations
- Access databases
- Control external systems
- Make API calls

**Tools bridge this gap.**

## The Tool Calling Flow

```
┌──────────────────────────────────────────────────────────┐
│ 1. User Query                                            │
│    "What's the weather in San Francisco?"                │
└───────────────────┬──────────────────────────────────────┘
                    │
                    ▼
┌──────────────────────────────────────────────────────────┐
│ 2. Agent Reasoning                                       │
│    "I need weather data. I have a get_weather tool.     │
│     I should call: get_weather(location='San Francisco')"│
└───────────────────┬──────────────────────────────────────┘
                    │
                    ▼
┌──────────────────────────────────────────────────────────┐
│ 3. Tool Execution                                        │
│    get_weather(location="San Francisco")                 │
│    → Returns: {"temp": 18, "condition": "Foggy"}        │
└───────────────────┬──────────────────────────────────────┘
                    │
                    ▼
┌──────────────────────────────────────────────────────────┐
│ 4. Agent Receives Results                                │
│    "Tool returned: 18°C, Foggy"                         │
└───────────────────┬──────────────────────────────────────┘
                    │
                    ▼
┌──────────────────────────────────────────────────────────┐
│ 5. Agent Responds                                        │
│    "It's currently 18°C and foggy in San Francisco."   │
└──────────────────────────────────────────────────────────┘
```

## Tool Schema Format

To use a tool, the agent needs a **schema** - a description of what the tool does and how to use it.

### Basic Tool Schema

```python
{
    "name": "get_weather",
    "description": "Get current weather for a location",
    "parameters": {
        "type": "object",
        "properties": {
            "location": {
                "type": "string",
                "description": "City name (e.g., 'San Francisco', 'Tokyo')"
            },
            "date": {
                "type": "string",
                "description": "Date in YYYY-MM-DD format"
            }
        },
        "required": ["location"]
    }
}
```

### Schema Components

**name**
- Short, descriptive identifier
- Used to call the function
- Should be clear and specific

**description**
- What the tool does
- When to use it
- Critical for agent decision-making

**parameters**
- JSON Schema format
- Type for each parameter
- Description for each parameter
- Which parameters are required

## How Agents Decide to Use Tools

The agent reasons based on:

### 1. Tool Description
```python
# Good description
"Get current weather conditions for a specific location and date"

# Bad description
"Weather function"
```

### 2. Parameter Descriptions
```python
# Good parameter description
"location": {
    "type": "string",
    "description": "City name or 'latitude,longitude' coordinates (e.g., 'Tokyo' or '35.6762,139.6503')"
}

# Bad parameter description
"location": {
    "type": "string",
    "description": "The location"
}
```

### 3. Query Match
```
User: "What's the weather in Tokyo?"
Match: "weather" + "Tokyo" → Call get_weather(location="Tokyo")

User: "Tell me a weather joke"
No match: Doesn't need actual weather data → Direct response
```

## Tool Calling in Code

### Define the Function

```python
def get_weather(location: str, date: str) -> dict:
    """
    Get weather forecast for a location.

    Args:
        location: City name
        date: Date in YYYY-MM-DD format

    Returns:
        Weather data dictionary
    """
    # Call actual weather API or return simulated data
    return {
        "temperature": 22,
        "condition": "Sunny",
        "humidity": 60
    }
```

### Define the Schema

```python
tool_schema = {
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
```

### Agent Uses the Tool

```python
# Agent receives user query
response = model.generate_content(
    prompt="What's the weather in Paris on 2024-03-15?",
    tools=[tool_schema]
)

# Agent decides to call tool
if response.has_function_call():
    function_name = response.function_call.name  # "get_weather"
    function_args = response.function_call.args  # {"location": "Paris", "date": "2024-03-15"}

    # Execute the tool
    result = get_weather(**function_args)

    # Send result back to agent
    final_response = model.generate_content(
        prompt="Original query...",
        function_response=result
    )
```

## Parallel vs Sequential Tool Calls

### Sequential
```
Step 1: get_weather("San Francisco")
        → Wait for result

Step 2: get_weather("Tokyo")
        → Wait for result

Step 3: compare_temperatures(sf_temp, tokyo_temp)
        → Wait for result
```

### Parallel
```
Step 1: Launch both:
        - get_weather("San Francisco")
        - get_weather("Tokyo")
        → Wait for both results

Step 2: compare_temperatures(sf_temp, tokyo_temp)
```

Parallel is faster when tools don't depend on each other.

## Multiple Tools

Agents can choose from many tools:

```python
tools = [
    web_search_tool,
    calculator_tool,
    weather_tool,
    database_query_tool,
    send_email_tool
]

# Agent picks the right one based on query
```

### Tool Selection Example

```
Query: "Find population of Tokyo and calculate density"

Step 1: Agent selects web_search
        Calls: web_search("Tokyo population")

Step 2: Agent selects calculator
        Calls: calculator("14000000 / 2194")

Step 3: Agent responds with answer
```

## Best Practices for Tool Design

### 1. Clear, Specific Names
```python
# Good
get_current_weather()
calculate_percentage()
search_database()

# Bad
weather()
calc()
search()
```

### 2. Detailed Descriptions
```python
# Good
"Search the web for recent information. Returns top 10 results with titles, snippets, and URLs. Use this when you need up-to-date information not in your training data."

# Bad
"Searches the web"
```

### 3. Good Parameter Descriptions
```python
# Good
"temperature": {
    "type": "number",
    "description": "Temperature in Celsius (-50 to 60). For Fahrenheit, use temperature_f parameter instead."
}

# Bad
"temperature": {
    "type": "number",
    "description": "The temperature"
}
```

### 4. Include Examples
```python
"date": {
    "type": "string",
    "description": "Date in ISO 8601 format (YYYY-MM-DD). Examples: '2024-03-15', '2024-12-31'"
}
```

### 5. Specify Constraints
```python
"page_size": {
    "type": "integer",
    "description": "Number of results per page (1-100). Default: 10"
}
```

## Common Tool Calling Pitfalls

### 1. Ambiguous Tool Names
```python
# Agent confused between these:
get_data()
fetch_data()
retrieve_data()

# Better: Be specific
get_weather_data()
fetch_user_profile()
retrieve_database_record()
```

### 2. Missing Parameter Info
```python
# Bad: Agent doesn't know format
"date": {"type": "string"}

# Good: Clear format
"date": {
    "type": "string",
    "description": "Date in YYYY-MM-DD format (e.g., '2024-03-15')"
}
```

### 3. Tool Does Too Much
```python
# Bad: One tool does everything
def do_everything(action, params):
    if action == "weather": ...
    elif action == "calculate": ...
    elif action == "search": ...

# Good: Separate tools
def get_weather(location): ...
def calculator(expression): ...
def web_search(query): ...
```

### 4. No Error Handling
```python
# Bad: Crashes on error
def get_weather(location):
    return api.call(location)  # What if API is down?

# Good: Handle errors
def get_weather(location):
    try:
        return api.call(location)
    except APIError as e:
        return {"error": f"Weather service unavailable: {e}"}
```

## Testing Tools

### Test Tools Independently
```python
def test_weather_tool():
    result = get_weather("San Francisco", "2024-03-15")
    assert "temperature" in result
    assert "condition" in result
```

### Test Tool Integration
```python
def test_agent_uses_weather_tool():
    response = agent("What's the weather in Tokyo?")
    # Verify tool was called
    assert "get_weather" in response.tools_used
```

### Mock Tool Calls
```python
def test_agent_with_mock_tools():
    mock_weather = Mock(return_value={"temp": 20})
    agent = create_agent(tools=[mock_weather])
    result = agent("What's the weather?")
    mock_weather.assert_called_once()
```

## Security Considerations

### 1. Validate Input
```python
def delete_file(filename):
    # Prevent path traversal
    if ".." in filename or filename.startswith("/"):
        raise ValueError("Invalid filename")

    # Only allow specific directory
    safe_path = os.path.join(SAFE_DIR, filename)
    os.remove(safe_path)
```

### 2. Limit Permissions
```python
# Don't give agents tools for:
- Deleting critical data
- Accessing credentials
- Making financial transactions
- Sending emails without approval
```

### 3. Rate Limiting
```python
@rate_limit(max_calls=10, per_seconds=60)
def expensive_api_call(query):
    return api.search(query)
```

### 4. Cost Tracking
```python
def tracked_tool(query):
    cost = calculate_cost(query)
    if total_cost + cost > BUDGET:
        raise BudgetExceeded()

    result = tool(query)
    total_cost += cost
    return result
```

## Advanced Tool Patterns

### Tool Chaining
```python
# Output of one tool feeds into another
search_results = web_search("Python tutorials")
first_url = search_results[0]["url"]
content = fetch_webpage(first_url)
summary = summarize_text(content)
```

### Conditional Tools
```python
# Tool availability based on context
if user.is_premium:
    tools = [basic_tools + premium_tools]
else:
    tools = [basic_tools]
```

### Dynamic Tools
```python
# Generate tools on-the-fly
def create_database_tool(table_name):
    return {
        "name": f"query_{table_name}",
        "description": f"Query the {table_name} table",
        ...
    }
```

## Summary

Tool calling:
- Extends agent capabilities with external functions
- Requires clear schemas (name, description, parameters)
- Agent decides which tools to use based on query
- Can be sequential or parallel
- Needs good error handling and security
- Critical for building useful agents

Well-designed tools are the difference between a chatbot and a truly useful agent.

## Next Steps

- Build a tool-using agent in [Example 2](../../examples/02-weather-agent/)
- See multi-step tool usage in [Example 3](../../examples/03-research-agent/)
- Learn production patterns in [Example 4](../../examples/04-langgraph-agent/)
