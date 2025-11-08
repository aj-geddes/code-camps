"""
Example 3: Research Agent - Multi-Step Reasoning with Multiple Tools

This example demonstrates an agent that can:
- Use multiple different tools
- Perform multi-step reasoning (think → act → observe → repeat)
- Manage conversation state across multiple turns
- Compose tools together to solve complex tasks

Learning Goals:
- Multi-step reasoning patterns
- Using multiple tools in sequence
- Conversation history management
- Termination conditions
- Agent decision-making process
"""

import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from google.genai import types
from tools import TOOL_SCHEMAS, TOOL_FUNCTIONS

# Load environment variables
env_path = Path(__file__).parent.parent.parent / ".env"
load_dotenv(env_path)


def research_agent(user_prompt: str, max_steps: int = 5) -> str:
    """
    Multi-step research agent that can use multiple tools.

    The agent follows the ReAct pattern (Reason + Act):
    1. Reason about what to do next
    2. Act by calling tools if needed
    3. Observe the results
    4. Repeat until task is complete or max steps reached

    Args:
        user_prompt: The user's research query
        max_steps: Maximum number of reasoning steps (prevents infinite loops)

    Returns:
        The agent's final response
    """
    # Get API key
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY not found. Set it in your .env file.")

    # Initialize client
    client = genai.Client(api_key=api_key)
    model = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

    # Track conversation history
    contents = [types.Content(role="user", parts=[types.Part.from_text(user_prompt)])]

    print(f"\n{'='*70}")
    print(f"Research Query: {user_prompt}")
    print(f"{'='*70}\n")

    try:
        # Multi-step reasoning loop
        for step in range(max_steps):
            print(f"→ Step {step + 1}/{max_steps}")

            # Call the model with tools
            response = client.models.generate_content(
                model=model, contents=contents, config=types.GenerateContentConfig(tools=[TOOL_SCHEMAS])
            )

            # Get the response parts
            parts = response.candidates[0].content.parts

            # Check if agent wants to use tools
            function_calls = [
                part for part in parts if hasattr(part, "function_call") and part.function_call
            ]

            # If no function calls, agent has reached final answer
            if not function_calls:
                print("→ Agent reached final answer\n")
                return response.text

            # Agent wants to use tools
            print(f"  • Agent is calling {len(function_calls)} tool(s)")

            # Add model's response to conversation
            contents.append(types.Content(role="model", parts=parts))

            # Execute all tool calls
            function_responses = []

            for part in function_calls:
                function_call = part.function_call
                tool_name = function_call.name
                tool_args = dict(function_call.args)

                print(f"    - {tool_name}({tool_args})")

                # Execute the tool
                if tool_name in TOOL_FUNCTIONS:
                    tool_result = TOOL_FUNCTIONS[tool_name](**tool_args)

                    # Show abbreviated result for readability
                    result_preview = str(tool_result)[:100]
                    if len(str(tool_result)) > 100:
                        result_preview += "..."
                    print(f"      Result: {result_preview}")

                    # Add function response
                    function_responses.append(
                        types.Part.from_function_response(
                            name=tool_name,
                            response={"result": tool_result},
                        )
                    )
                else:
                    print(f"      Error: Unknown tool '{tool_name}'")
                    function_responses.append(
                        types.Part.from_function_response(
                            name=tool_name,
                            response={"error": f"Unknown tool: {tool_name}"},
                        )
                    )

            # Add tool responses to conversation
            contents.append(types.Content(role="user", parts=function_responses))

            print()  # Blank line for readability

        # Max steps reached
        print("→ Max steps reached, requesting final answer\n")

        # One final call to get the answer
        final_response = client.models.generate_content(
            model=model,
            contents=contents
            + [
                types.Content(
                    role="user",
                    parts=[
                        types.Part.from_text(
                            "Please provide your final answer based on the information gathered."
                        )
                    ],
                )
            ],
        )

        return final_response.text

    except Exception as e:
        return f"Error: {str(e)}"


def main():
    """Run the research agent with example queries."""
    print("=" * 70)
    print("Example 3: Research Agent (Multi-Step with Multiple Tools)")
    print("=" * 70)
    print("\nThis agent can use multiple tools and perform multi-step reasoning.")
    print("Watch how it breaks down complex tasks!\n")

    # Example queries that require multiple steps
    examples = [
        "Search for information about AI agents and calculate how many hours it would take to read 3 articles if each takes 15 minutes.",
        "What is 2 to the power of 10, and format the result in markdown?",
        "Find information about the Gemini API.",
    ]

    for i, query in enumerate(examples, 1):
        print(f"\n\n{'#'*70}")
        print(f"# Example Query {i}")
        print(f"{'#'*70}\n")

        result = research_agent(query, max_steps=5)

        print(f"\n{'='*70}")
        print("FINAL ANSWER:")
        print(f"{'='*70}")
        print(result)
        print(f"{'='*70}\n")

        if i < len(examples):
            input("\nPress Enter to continue to next example...")

    # Interactive mode
    print("\n" + "=" * 70)
    print("Try it yourself! (Type 'quit' to exit)")
    print("=" * 70)
    print("\nThe agent can:")
    print("  • Search the web for information")
    print("  • Perform calculations")
    print("  • Format results in different styles")
    print("\nTry combining tools in your queries!\n")

    while True:
        user_input = input("You: ").strip()
        if user_input.lower() in ["quit", "exit", "q"]:
            print("Goodbye!")
            break

        if not user_input:
            continue

        response = research_agent(user_input, max_steps=5)

        print(f"\n{'='*70}")
        print("FINAL ANSWER:")
        print(f"{'='*70}")
        print(response)
        print(f"{'='*70}\n")


if __name__ == "__main__":
    main()
