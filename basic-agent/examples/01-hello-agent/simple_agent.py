"""
Example 1: Hello Agent - Simplest possible AI agent

This example demonstrates the most basic agent - just a conversation with Gemini.
No tools, no state, just a simple request/response pattern.

Learning Goals:
- What is an agent?
- Basic Gemini API setup
- Single-turn conversation
- Environment variable management
"""

import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai

# Load environment variables from .env file
env_path = Path(__file__).parent.parent.parent / ".env"
load_dotenv(env_path)


def simple_agent(user_prompt: str) -> str:
    """
    The simplest possible agent - just talks to Gemini.

    Args:
        user_prompt: The user's input query

    Returns:
        The agent's text response
    """
    # Get API key from environment
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError(
            "GEMINI_API_KEY not found. Please set it in your .env file.\n"
            "Get your free API key at: https://aistudio.google.com"
        )

    # Initialize Gemini client
    client = genai.Client(api_key=api_key)
    model = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

    # Make a single agent call
    try:
        response = client.models.generate_content(model=model, contents=user_prompt)
        return response.text
    except Exception as e:
        return f"Error: {str(e)}"


def main():
    """Run the simple agent with example prompts."""
    print("=" * 60)
    print("Example 1: Hello Agent")
    print("=" * 60)
    print("\nThis is the simplest possible AI agent.")
    print("It takes your input and generates a response using Gemini.\n")

    # Example 1: Basic question
    print("Example Query 1:")
    print("Q: Explain what an AI agent is in one sentence.")
    result = simple_agent("Explain what an AI agent is in one sentence.")
    print(f"Agent: {result}\n")

    # Example 2: Another question
    print("Example Query 2:")
    print("Q: What's the difference between an AI agent and a regular program?")
    result = simple_agent("What's the difference between an AI agent and a regular program?")
    print(f"Agent: {result}\n")

    # Interactive mode
    print("-" * 60)
    print("Try it yourself! (Type 'quit' to exit)")
    print("-" * 60)

    while True:
        user_input = input("\nYou: ").strip()
        if user_input.lower() in ["quit", "exit", "q"]:
            print("Goodbye!")
            break

        if not user_input:
            print("Please enter a question.")
            continue

        response = simple_agent(user_input)
        print(f"Agent: {response}")


if __name__ == "__main__":
    main()
