# Example 1: Hello Agent

The simplest possible AI agent - just a conversation with Gemini.

## What This Example Teaches

- **What is an agent?** - Understanding the basic concept of AI agents
- **API Setup** - How to connect to the Gemini API
- **Request/Response Pattern** - Single-turn conversation flow
- **Environment Variables** - Secure API key management

## Key Concepts

### What Makes This an "Agent"?

Even though this is simple, it's still technically an agent because it:
1. **Perceives** - Takes user input (the prompt)
2. **Reasons** - Uses Gemini's LLM to process the input
3. **Acts** - Returns a response

This is the foundation that all more complex agents build upon.

### The Flow

```
User Input → Gemini API → Agent Response
```

## Running This Example

```bash
# Make sure you're in the project root and have activated your virtual environment
cd gemini-agent-codecamp
source venv/bin/activate  # On Windows: .\venv\Scripts\activate

# Run the example
python examples/01-hello-agent/simple_agent.py
```

## Running the Tests

```bash
pytest examples/01-hello-agent/test_simple_agent.py -v
```

## Code Structure

```python
def simple_agent(user_prompt: str) -> str:
    # 1. Get API key from environment
    api_key = os.getenv("GEMINI_API_KEY")

    # 2. Initialize Gemini client
    client = genai.Client(api_key=api_key)

    # 3. Make a single API call
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=user_prompt
    )

    # 4. Return the text response
    return response.text
```

## Try Modifying

1. **Add conversation history** - Make the agent remember previous messages
2. **Add system prompts** - Give the agent a personality or role
3. **Stream responses** - Show responses as they're generated
4. **Add retry logic** - Handle rate limits gracefully

## Important Notes

- **API Key Security** - Never commit your API key to git
- **Rate Limits** - Free tier has 5 requests/minute, 25/day
- **Error Handling** - The code includes basic error handling for missing keys and API errors

## What's Next?

Move on to [Example 2: Weather Agent](../02-weather-agent/README.md) to learn about:
- Tool/function calling
- Multi-turn conversations
- Structured outputs

## Theory Resources

- [What Are Agents?](../../docs/01-theory/what-are-agents.md)
- [Tool Calling Explained](../../docs/01-theory/tool-calling-explained.md)

## Common Issues

**"GEMINI_API_KEY not found"**
- Make sure you have a `.env` file in the project root
- Verify the API key is set: `GEMINI_API_KEY=your_key_here`
- Get a free key at https://aistudio.google.com

**"Rate limit exceeded"**
- Wait a minute before trying again
- Free tier: 5 requests/minute, 25/day
- Consider adding delays between requests

**Import errors**
- Make sure virtual environment is activated
- Run: `pip install -r requirements.txt`
