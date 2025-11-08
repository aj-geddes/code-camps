"""
Example 2: Weather Agent - Agent with Tool Calling

This example demonstrates an agent that can use tools (functions) to access
external information. The agent decides when to call the weather tool based
on the user's query.

Learning Goals:
- Function/tool calling
- Structured outputs
- Tool definition schema
- Multi-turn conversations
"""

import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from google.genai import types
from tools import get_weather, WEATHER_TOOL_SCHEMA, TOOL_FUNCTIONS

# Load environment variables
env_path = Path(__file__).parent.parent.parent / ".env"
load_dotenv(env_path)


def weather_agent(user_prompt: str) -> str:
    """
    Agent that can check weather using tools.

    The agent will:
    1. Receive the user's query
    2. Decide if it needs to call the weather tool
    3. If yes, call the tool with appropriate parameters
    4. Use the tool results to form a natural language response

    Args:
        user_prompt: The user's query about weather

    Returns:
        The agent's response (either direct or using tool results)
    """
    # Get API key
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY not found. Set it in your .env file.")

    # Initialize client
    client = genai.Client(api_key=api_key)
    model = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

    try:
        # First call - agent decides if it needs to use tools
        print(f"\n→ Sending query to agent: {user_prompt}")

        response = client.models.generate_content(
            model=model, contents=user_prompt, config=types.GenerateContentConfig(tools=[WEATHER_TOOL_SCHEMA])
        )

        # Check if agent wants to call a tool
        parts = response.candidates[0].content.parts

        # Look for function calls in the response
        function_calls = [part for part in parts if hasattr(part, "function_call") and part.function_call]

        if not function_calls:
            # Agent didn't need to use tools - just return the text
            print("→ Agent provided direct answer (no tool needed)")
            return response.text

        # Agent wants to use a tool
        print(f"→ Agent is calling {len(function_calls)} tool(s)")

        # Execute all function calls
        function_responses = []

        for part in function_calls:
            function_call = part.function_call
            tool_name = function_call.name
            tool_args = dict(function_call.args)

            print(f"  • Calling tool: {tool_name}({tool_args})")

            # Execute the tool
            if tool_name in TOOL_FUNCTIONS:
                tool_result = TOOL_FUNCTIONS[tool_name](**tool_args)
                print(f"  • Tool result: {tool_result}")

                # Create function response
                function_responses.append(
                    types.Part.from_function_response(
                        name=tool_name,
                        response={"result": tool_result},
                    )
                )

        # Send tool results back to agent for final answer
        print("→ Sending tool results back to agent for final response")

        final_response = client.models.generate_content(
            model=model,
            contents=[
                types.Content(role="user", parts=[types.Part.from_text(user_prompt)]),
                types.Content(role="model", parts=parts),
                types.Content(role="user", parts=function_responses),
            ],
        )

        return final_response.text

    except Exception as e:
        return f"Error: {str(e)}"


def main():
    """Run the weather agent with example queries."""
    print("=" * 60)
    print("Example 2: Weather Agent (with Tool Calling)")
    print("=" * 60)
    print("\nThis agent can use a weather tool to look up forecasts.")
    print("Watch how it decides when to use the tool!\n")

    # Example queries
    examples = [
        "What's the weather like in San Francisco on 2024-03-15?",
        "Tell me a joke about the weather",  # Should NOT use tool
        "Compare the weather in Miami and Seattle on 2024-03-20",
    ]

    for i, query in enumerate(examples, 1):
        print(f"\n{'='*60}")
        print(f"Example Query {i}:")
        print(f"Q: {query}")
        print("=" * 60)

        result = weather_agent(query)
        print(f"\nAgent Response:\n{result}\n")

    # Interactive mode
    print("=" * 60)
    print("Try it yourself! (Type 'quit' to exit)")
    print("=" * 60)
    print("\nTry asking about weather in different cities:")
    print("  - San Francisco, New York, Miami, Seattle")
    print("  - Or try general weather questions!\n")

    while True:
        user_input = input("You: ").strip()
        if user_input.lower() in ["quit", "exit", "q"]:
            print("Goodbye!")
            break

        if not user_input:
            continue

        response = weather_agent(user_input)
        print(f"\nAgent: {response}\n")


if __name__ == "__main__":
    main()
