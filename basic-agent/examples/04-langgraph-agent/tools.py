"""
Tool definitions for the LangGraph Agent

These are the same tools from Example 3, but wrapped as LangChain tools
for use with LangGraph.
"""

from typing import List, Dict
from langchain_core.tools import tool


@tool
def web_search(query: str) -> List[Dict[str, str]]:
    """
    Search the web for information.

    Use this when you need to find information about a topic.
    Returns a list of search results with titles, snippets, and URLs.

    Args:
        query: The search query string. Be specific and use keywords.

    Returns:
        List of search results
    """
    # Simulated search results
    search_results = {
        "ai agents": [
            {
                "title": "What are AI Agents? A Complete Guide",
                "snippet": "AI agents are autonomous software that can perceive, reason, and act.",
                "url": "https://example.com/ai-agents-guide",
            },
            {
                "title": "Building AI Agents with LangGraph",
                "snippet": "Learn how to build production-ready agents with graph-based workflows.",
                "url": "https://example.com/langgraph-guide",
            },
        ],
        "langgraph": [
            {
                "title": "LangGraph Documentation",
                "snippet": "Official LangGraph docs: stateful, graph-based agent workflows.",
                "url": "https://langchain-ai.github.io/langgraph/",
            },
            {
                "title": "LangGraph Tutorial",
                "snippet": "Step-by-step tutorial for building agents with LangGraph.",
                "url": "https://example.com/langgraph-tutorial",
            },
        ],
        "default": [
            {
                "title": f"Search result for: {query}",
                "snippet": f"Information about {query}.",
                "url": "https://example.com/search",
            }
        ],
    }

    # Find matching results
    for key in search_results:
        if key in query.lower():
            return search_results[key]

    return search_results["default"]


@tool
def calculator(expression: str) -> str:
    """
    Perform mathematical calculations.

    Supports basic arithmetic (+, -, *, /), parentheses, and functions
    (abs, round, min, max, sum, pow).

    Args:
        expression: Mathematical expression (e.g., "2 + 2", "pow(2, 8)")

    Returns:
        The calculated result as a string
    """
    try:
        allowed_names = {
            "abs": abs,
            "round": round,
            "min": min,
            "max": max,
            "sum": sum,
            "pow": pow,
        }
        result = eval(expression, {"__builtins__": {}}, allowed_names)
        return str(result)
    except Exception as e:
        return f"Error: Invalid expression - {str(e)}"


@tool
def format_results(data: str, format_type: str) -> str:
    """
    Format data in different output styles.

    Args:
        data: The data to format
        format_type: Output format - 'markdown', 'json', or 'plain'

    Returns:
        Formatted string
    """
    import json

    if format_type == "markdown":
        lines = data.split("\n")
        formatted = "## Results\n\n"
        for line in lines:
            if line.strip():
                formatted += f"- {line.strip()}\n"
        return formatted

    elif format_type == "json":
        try:
            data_obj = json.loads(data)
            return json.dumps(data_obj, indent=2)
        except json.JSONDecodeError:
            return json.dumps({"result": data}, indent=2)

    else:  # plain
        return data


# List of all tools for the agent
TOOLS = [web_search, calculator, format_results]
