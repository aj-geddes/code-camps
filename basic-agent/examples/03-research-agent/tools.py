"""
Tool definitions for the Research Agent

This module contains multiple tools that the agent can compose together
to perform complex research tasks.
"""

from typing import List, Dict, Any
import json


def web_search(query: str) -> List[Dict[str, str]]:
    """
    Simulate web search results.

    In a real application, you would use:
    - Google Custom Search API
    - Bing Search API
    - SerpAPI
    - DuckDuckGo API

    Args:
        query: The search query string

    Returns:
        List of search results with title, snippet, and URL
    """
    # Simulated search results based on common queries
    search_results = {
        "ai agents": [
            {
                "title": "What are AI Agents? A Complete Guide",
                "snippet": "AI agents are autonomous software that can perceive, reason, and act to achieve goals.",
                "url": "https://example.com/ai-agents-guide",
            },
            {
                "title": "Building AI Agents with LangChain",
                "snippet": "Learn how to build production-ready AI agents using modern frameworks.",
                "url": "https://example.com/langchain-agents",
            },
        ],
        "gemini api": [
            {
                "title": "Google Gemini API Documentation",
                "snippet": "Official documentation for the Gemini API including quickstarts and examples.",
                "url": "https://ai.google.dev/gemini-api/docs",
            },
            {
                "title": "Gemini Function Calling Tutorial",
                "snippet": "Learn how to use function calling with Gemini to build powerful agents.",
                "url": "https://example.com/gemini-functions",
            },
        ],
        "default": [
            {
                "title": f"Search result for: {query}",
                "snippet": f"Information about {query} can be found in various sources.",
                "url": "https://example.com/search",
            },
            {
                "title": f"More about {query}",
                "snippet": f"Additional details and context regarding {query}.",
                "url": "https://example.com/more-info",
            },
        ],
    }

    # Find matching results or use default
    for key in search_results:
        if key in query.lower():
            return search_results[key]

    return search_results["default"]


def calculator(expression: str) -> str:
    """
    Perform mathematical calculations.

    SECURITY WARNING: This uses eval() which is dangerous in production!
    For real applications, use:
    - sympy.sympify() with proper sandboxing
    - py_expression_eval library
    - mathjs parser

    Args:
        expression: Mathematical expression to evaluate (e.g., "2 + 2", "sqrt(16)")

    Returns:
        The calculated result as a string
    """
    try:
        # WARNING: eval is dangerous - this is for educational purposes only!
        # Restrict to math operations only
        allowed_names = {
            "abs": abs,
            "round": round,
            "min": min,
            "max": max,
            "sum": sum,
            "pow": pow,
        }

        # Evaluate with restricted namespace
        result = eval(expression, {"__builtins__": {}}, allowed_names)
        return str(result)

    except Exception as e:
        return f"Error: Invalid expression - {str(e)}"


def format_results(data: str, format_type: str) -> str:
    """
    Format data in different output styles.

    Args:
        data: The data to format (as string)
        format_type: Output format - 'markdown', 'json', or 'plain'

    Returns:
        Formatted string
    """
    if format_type == "markdown":
        # Format as markdown
        lines = data.split("\n")
        formatted = "## Results\n\n"
        for line in lines:
            if line.strip():
                formatted += f"- {line.strip()}\n"
        return formatted

    elif format_type == "json":
        # Try to parse and format as JSON
        try:
            # If data is already JSON string, parse and reformat
            data_obj = json.loads(data)
            return json.dumps(data_obj, indent=2)
        except json.JSONDecodeError:
            # If not JSON, create a simple structure
            return json.dumps({"result": data}, indent=2)

    else:  # plain
        return data


# Tool schemas for Gemini function calling
TOOL_SCHEMAS = {
    "function_declarations": [
        {
            "name": "web_search",
            "description": "Search the web for information. Returns a list of search results with titles, snippets, and URLs. Use this when you need to find information about a topic.",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "The search query string. Be specific and use keywords.",
                    }
                },
                "required": ["query"],
            },
        },
        {
            "name": "calculator",
            "description": "Perform mathematical calculations. Supports basic arithmetic operations (+, -, *, /), parentheses, and common functions (abs, round, min, max, sum, pow). Use this for any math operations.",
            "parameters": {
                "type": "object",
                "properties": {
                    "expression": {
                        "type": "string",
                        "description": "Mathematical expression to evaluate (e.g., '2 + 2', '(10 * 5) / 2', 'pow(2, 8)')",
                    }
                },
                "required": ["expression"],
            },
        },
        {
            "name": "format_results",
            "description": "Format data in different styles. Use this to present information in a structured way.",
            "parameters": {
                "type": "object",
                "properties": {
                    "data": {
                        "type": "string",
                        "description": "The data to format (as a string)",
                    },
                    "format_type": {
                        "type": "string",
                        "description": "Output format: 'markdown' for bulleted lists, 'json' for JSON format, 'plain' for plain text",
                        "enum": ["markdown", "json", "plain"],
                    },
                },
                "required": ["data", "format_type"],
            },
        },
    ]
}


# Map function names to their implementations
TOOL_FUNCTIONS = {
    "web_search": web_search,
    "calculator": calculator,
    "format_results": format_results,
}
