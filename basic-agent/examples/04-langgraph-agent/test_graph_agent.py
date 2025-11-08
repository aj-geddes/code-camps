"""
Tests for Example 4: LangGraph Agent
"""

import os
import pytest
from unittest.mock import Mock, patch
from tools import web_search, calculator, format_results, TOOLS
from state import AgentState


class TestTools:
    """Test suite for LangGraph tools."""

    def test_web_search_tool(self):
        """Test web search tool returns results."""
        results = web_search.invoke({"query": "ai agents"})

        assert isinstance(results, list)
        assert len(results) > 0
        assert "title" in results[0]

    def test_calculator_tool(self):
        """Test calculator tool performs calculations."""
        result = calculator.invoke({"expression": "10 * 5"})
        assert result == "50"

    def test_format_results_tool(self):
        """Test format results tool."""
        result = format_results.invoke({"data": "Test", "format_type": "plain"})
        assert result == "Test"

    def test_all_tools_have_required_attributes(self):
        """Test that all tools have proper LangChain tool structure."""
        for tool in TOOLS:
            assert hasattr(tool, "name")
            assert hasattr(tool, "description")
            assert hasattr(tool, "invoke")


class TestAgentState:
    """Test suite for agent state structure."""

    def test_agent_state_structure(self):
        """Test that AgentState has correct type annotations."""
        from langchain_core.messages import HumanMessage

        # Create a valid state
        state: AgentState = {
            "messages": [HumanMessage(content="test")],
            "step_count": 0,
            "max_steps": 5,
            "error": None,
        }

        assert "messages" in state
        assert "step_count" in state
        assert "max_steps" in state
        assert "error" in state


class TestGraphAgent:
    """Test suite for the LangGraph agent."""

    @patch("graph_agent.ChatGoogleGenerativeAI")
    def test_create_agent_graph(self, mock_llm_class):
        """Test that agent graph can be created."""
        from graph_agent import create_agent_graph

        os.environ["GEMINI_API_KEY"] = "test_key"

        # Mock the LLM
        mock_llm = Mock()
        mock_llm.bind_tools.return_value = mock_llm
        mock_llm_class.return_value = mock_llm

        app = create_agent_graph()

        # Check that graph was compiled
        assert app is not None

    @patch("graph_agent.ChatGoogleGenerativeAI")
    def test_run_agent_with_direct_answer(self, mock_llm_class):
        """Test agent with a query that doesn't need tools."""
        from graph_agent import run_agent
        from langchain_core.messages import AIMessage

        os.environ["GEMINI_API_KEY"] = "test_key"

        # Mock LLM to return direct answer (no tool calls)
        mock_response = AIMessage(content="This is a direct answer.")

        mock_llm = Mock()
        mock_llm.invoke.return_value = mock_response
        mock_llm.bind_tools.return_value = mock_llm
        mock_llm_class.return_value = mock_llm

        result = run_agent("Simple question?", max_steps=3)

        assert "direct answer" in result.lower()

    @patch("graph_agent.ChatGoogleGenerativeAI")
    def test_run_agent_with_tools(self, mock_llm_class):
        """Test agent using tools."""
        from graph_agent import run_agent
        from langchain_core.messages import AIMessage

        os.environ["GEMINI_API_KEY"] = "test_key"

        # First response: tool call
        mock_response_1 = AIMessage(
            content="",
            tool_calls=[{"name": "calculator", "args": {"expression": "2+2"}, "id": "call_1"}],
        )

        # Second response: final answer after tool
        mock_response_2 = AIMessage(content="The answer is 4.")

        mock_llm = Mock()
        mock_llm.invoke.side_effect = [mock_response_1, mock_response_2]
        mock_llm.bind_tools.return_value = mock_llm
        mock_llm_class.return_value = mock_llm

        result = run_agent("What is 2+2?", max_steps=3)

        assert "4" in result or "answer" in result.lower()

    @patch("graph_agent.ChatGoogleGenerativeAI")
    def test_run_agent_respects_max_steps(self, mock_llm_class):
        """Test that agent respects max_steps limit."""
        from graph_agent import run_agent
        from langchain_core.messages import AIMessage

        os.environ["GEMINI_API_KEY"] = "test_key"

        # Always return tool calls (to test max steps)
        mock_response = AIMessage(
            content="",
            tool_calls=[{"name": "calculator", "args": {"expression": "1+1"}, "id": "call_1"}],
        )

        mock_llm = Mock()
        mock_llm.invoke.return_value = mock_response
        mock_llm.bind_tools.return_value = mock_llm
        mock_llm_class.return_value = mock_llm

        # Run with max_steps=2
        result = run_agent("Test query", max_steps=2)

        # Should stop after max steps
        assert mock_llm.invoke.call_count <= 3  # max_steps + 1 for safety

    def test_run_agent_missing_api_key(self):
        """Test that agent raises error when API key is missing."""
        from graph_agent import run_agent

        original_key = os.environ.get("GEMINI_API_KEY")
        if "GEMINI_API_KEY" in os.environ:
            del os.environ["GEMINI_API_KEY"]

        try:
            with pytest.raises(ValueError, match="GEMINI_API_KEY not found"):
                run_agent("Test query")
        finally:
            if original_key:
                os.environ["GEMINI_API_KEY"] = original_key

    @patch("graph_agent.ChatGoogleGenerativeAI")
    def test_agent_handles_tool_errors(self, mock_llm_class):
        """Test that agent handles tool execution errors gracefully."""
        from graph_agent import run_agent
        from langchain_core.messages import AIMessage

        os.environ["GEMINI_API_KEY"] = "test_key"

        # Mock tool call to non-existent tool
        mock_response_1 = AIMessage(
            content="",
            tool_calls=[
                {"name": "nonexistent_tool", "args": {}, "id": "call_1"}
            ],
        )

        # Final response after error
        mock_response_2 = AIMessage(content="I encountered an error.")

        mock_llm = Mock()
        mock_llm.invoke.side_effect = [mock_response_1, mock_response_2]
        mock_llm.bind_tools.return_value = mock_llm
        mock_llm_class.return_value = mock_llm

        result = run_agent("Test query", max_steps=3)

        # Should complete without crashing
        assert result is not None
