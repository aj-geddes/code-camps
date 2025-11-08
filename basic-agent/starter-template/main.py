"""
Starter Template for Building Your Own Agent

This template provides a basic structure for creating your own agent.
Customize it to add your own tools, logic, and functionality.

Quick Start:
1. Copy this template to a new location
2. Modify the agent logic below
3. Add your own tools
4. Test and iterate!
"""

from google import genai
from google.genai import types
from config import Config


def my_agent(user_prompt: str, max_steps: int = None) -> str:
    """
    Your custom agent implementation.

    Modify this function to add your own agent logic, tools, and behavior.

    Args:
        user_prompt: The user's query
        max_steps: Maximum reasoning steps (uses Config.MAX_AGENT_STEPS if None)

    Returns:
        The agent's response
    """
    if max_steps is None:
        max_steps = Config.MAX_AGENT_STEPS

    # Initialize Gemini client
    client = genai.Client(api_key=Config.GEMINI_API_KEY)

    try:
        # Simple single-step agent (like Example 1)
        # TODO: Modify this to add tools, multi-step reasoning, etc.
        response = client.models.generate_content(
            model=Config.GEMINI_MODEL, contents=user_prompt
        )

        return response.text

    except Exception as e:
        return f"Error: {str(e)}"


# TODO: Add your tool functions here
# Example:
#
# def my_custom_tool(param1: str, param2: int) -> dict:
#     """
#     Description of what your tool does.
#
#     Args:
#         param1: Description
#         param2: Description
#
#     Returns:
#         Tool result
#     """
#     # Your tool implementation
#     return {"result": "something"}


# TODO: Add your tool schemas here
# Example:
#
# MY_TOOL_SCHEMA = {
#     "function_declarations": [
#         {
#             "name": "my_custom_tool",
#             "description": "What the tool does",
#             "parameters": {
#                 "type": "object",
#                 "properties": {
#                     "param1": {
#                         "type": "string",
#                         "description": "Parameter description"
#                     }
#                 },
#                 "required": ["param1"]
#             }
#         }
#     ]
# }


def main():
    """Main function to run your agent."""
    print("=" * 60)
    print("Your Custom Agent")
    print("=" * 60)
    print()

    # Display configuration
    Config.display()
    print()

    # Example queries
    examples = [
        "Hello! What can you do?",
        # Add your own example queries here
    ]

    # Run examples
    print("Running example queries:\n")
    for i, query in enumerate(examples, 1):
        print(f"Query {i}: {query}")
        result = my_agent(query)
        print(f"Response: {result}\n")

    # Interactive mode
    print("=" * 60)
    print("Interactive Mode (Type 'quit' to exit)")
    print("=" * 60)
    print()

    while True:
        user_input = input("You: ").strip()

        if user_input.lower() in ["quit", "exit", "q"]:
            print("Goodbye!")
            break

        if not user_input:
            continue

        response = my_agent(user_input)
        print(f"Agent: {response}\n")


if __name__ == "__main__":
    main()
