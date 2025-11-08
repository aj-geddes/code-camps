"""
Example 4: LangGraph Agent - Production-Ready Agent with Graph Workflows

This example demonstrates production patterns using LangGraph:
- Stateful workflows with typed state
- Graph-based agent architecture (nodes and edges)
- Proper error handling and recovery
- Conditional workflows
- Clean separation of concerns

Learning Goals:
- Graph-based agent architecture
- Node vs Edge concepts
- State management patterns
- Conditional workflows
- Production best practices
"""

import os
from pathlib import Path
from dotenv import load_dotenv

from langgraph.graph import StateGraph, END
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, AIMessage, ToolMessage

from state import AgentState
from tools import TOOLS

# Load environment variables
env_path = Path(__file__).parent.parent.parent / ".env"
load_dotenv(env_path)


def create_agent_graph():
    """
    Create the LangGraph agent workflow.

    The graph structure:
        START → call_model → [decision] → call_tools → call_model
                              ↓
                             END

    Returns:
        Compiled LangGraph application
    """

    # Initialize model with tools
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY not found. Set it in your .env file.")

    model_name = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
    temperature = float(os.getenv("AGENT_TEMPERATURE", "0.7"))

    llm = ChatGoogleGenerativeAI(model=model_name, temperature=temperature)
    model_with_tools = llm.bind_tools(TOOLS)

    # Define nodes
    def call_model(state: AgentState) -> dict:
        """
        Node that calls the LLM with tools.

        This is where the agent "thinks" and decides what to do next.

        Args:
            state: Current agent state

        Returns:
            Updated state with new message and incremented step count
        """
        print(f"\n→ Step {state['step_count'] + 1}/{state['max_steps']}: Calling model")

        try:
            messages = state["messages"]
            response = model_with_tools.invoke(messages)

            return {"messages": [response], "step_count": state["step_count"] + 1, "error": None}

        except Exception as e:
            error_msg = f"Error calling model: {str(e)}"
            print(f"  ✗ {error_msg}")
            return {
                "messages": [AIMessage(content=f"Error: {str(e)}")],
                "step_count": state["step_count"] + 1,
                "error": error_msg,
            }

    def call_tools(state: AgentState) -> dict:
        """
        Node that executes tool calls.

        Extracts tool calls from the last message and executes them.

        Args:
            state: Current agent state

        Returns:
            Updated state with tool results
        """
        print("  • Executing tools")

        messages = state["messages"]
        last_message = messages[-1]

        if not hasattr(last_message, "tool_calls") or not last_message.tool_calls:
            return {"messages": [], "error": "No tool calls found"}

        # Execute all tool calls
        tool_messages = []

        for tool_call in last_message.tool_calls:
            tool_name = tool_call["name"]
            tool_args = tool_call["args"]

            print(f"    - {tool_name}({tool_args})")

            try:
                # Find and execute the tool
                tool_func = next((t for t in TOOLS if t.name == tool_name), None)

                if tool_func:
                    result = tool_func.invoke(tool_args)

                    # Show abbreviated result
                    result_preview = str(result)[:100]
                    if len(str(result)) > 100:
                        result_preview += "..."
                    print(f"      Result: {result_preview}")

                    # Create tool message
                    tool_messages.append(
                        ToolMessage(
                            content=str(result), tool_call_id=tool_call["id"], name=tool_name
                        )
                    )
                else:
                    error_msg = f"Tool not found: {tool_name}"
                    print(f"      Error: {error_msg}")
                    tool_messages.append(
                        ToolMessage(content=error_msg, tool_call_id=tool_call["id"], name=tool_name)
                    )

            except Exception as e:
                error_msg = f"Error executing {tool_name}: {str(e)}"
                print(f"      Error: {error_msg}")
                tool_messages.append(
                    ToolMessage(content=error_msg, tool_call_id=tool_call["id"], name=tool_name)
                )

        return {"messages": tool_messages, "error": None}

    # Define conditional edges
    def should_continue(state: AgentState) -> str:
        """
        Decide whether to continue or end.

        Args:
            state: Current agent state

        Returns:
            "continue" to call tools, "end" to finish
        """
        messages = state["messages"]
        last_message = messages[-1]

        # Check for errors
        if state.get("error"):
            print("  → Error detected, ending")
            return "end"

        # Check step limit
        if state["step_count"] >= state["max_steps"]:
            print("  → Max steps reached, ending")
            return "end"

        # Check if there are tool calls
        if hasattr(last_message, "tool_calls") and last_message.tool_calls:
            print("  → Tool calls found, continuing")
            return "continue"

        # No tool calls means we have the final answer
        print("  → No tool calls, ending with final answer")
        return "end"

    # Build the graph
    workflow = StateGraph(AgentState)

    # Add nodes
    workflow.add_node("call_model", call_model)
    workflow.add_node("call_tools", call_tools)

    # Set entry point
    workflow.set_entry_point("call_model")

    # Add conditional edges
    workflow.add_conditional_edges(
        "call_model",
        should_continue,
        {
            "continue": "call_tools",
            "end": END,
        },
    )

    # After calling tools, always go back to the model
    workflow.add_edge("call_tools", "call_model")

    # Compile the graph
    return workflow.compile()


def run_agent(user_input: str, max_steps: int = 5) -> str:
    """
    Run the LangGraph agent.

    Args:
        user_input: User's query
        max_steps: Maximum reasoning steps

    Returns:
        Agent's final response
    """
    print("=" * 70)
    print(f"Query: {user_input}")
    print("=" * 70)

    # Create the agent
    app = create_agent_graph()

    # Create initial state
    initial_state: AgentState = {
        "messages": [HumanMessage(content=user_input)],
        "step_count": 0,
        "max_steps": max_steps,
        "error": None,
    }

    try:
        # Run the graph
        final_state = app.invoke(initial_state)

        # Extract final response
        last_message = final_state["messages"][-1]

        if isinstance(last_message, AIMessage):
            return last_message.content
        else:
            return str(last_message.content)

    except Exception as e:
        return f"Error running agent: {str(e)}"


def main():
    """Run the LangGraph agent with example queries."""
    print("=" * 70)
    print("Example 4: LangGraph Agent (Production-Ready)")
    print("=" * 70)
    print("\nThis agent uses LangGraph for production-ready workflows.")
    print("Features: State management, error handling, graph structure\n")

    # Example queries
    examples = [
        "Search for information about LangGraph and tell me what it's used for.",
        "Calculate 15 * 24 and format the result in markdown.",
        "What is 2 to the power of 16?",
    ]

    for i, query in enumerate(examples, 1):
        print(f"\n\n{'#'*70}")
        print(f"# Example Query {i}")
        print(f"{'#'*70}\n")

        result = run_agent(query, max_steps=5)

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
    print("\nThe LangGraph agent can:")
    print("  • Search the web")
    print("  • Perform calculations")
    print("  • Format results")
    print("  • Handle errors gracefully")
    print("  • Track state across multiple steps")
    print("\nNotice the clean graph-based architecture!\n")

    while True:
        user_input = input("You: ").strip()
        if user_input.lower() in ["quit", "exit", "q"]:
            print("Goodbye!")
            break

        if not user_input:
            continue

        response = run_agent(user_input, max_steps=5)

        print(f"\n{'='*70}")
        print("FINAL ANSWER:")
        print(f"{'='*70}")
        print(response)
        print(f"{'='*70}\n")


if __name__ == "__main__":
    main()
