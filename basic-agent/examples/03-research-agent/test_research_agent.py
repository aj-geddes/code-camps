"""
Tests for Example 3: Research Agent
"""

import os
import pytest
from unittest.mock import Mock, patch
from tools import web_search, calculator, format_results, TOOL_SCHEMAS


class TestResearchTools:
    """Test suite for research tool functions."""

    def test_web_search_ai_agents(self):
        """Test web search for AI agents topic."""
        results = web_search("ai agents")

        assert isinstance(results, list)
        assert len(results) > 0
        assert "title" in results[0]
        assert "snippet" in results[0]
        assert "url" in results[0]
        assert "agents" in results[0]["snippet"].lower()

    def test_web_search_default(self):
        """Test web search with unknown query uses default."""
        results = web_search("unknown topic xyz123")

        assert isinstance(results, list)
        assert len(results) > 0
        assert "unknown topic xyz123" in results[0]["title"]

    def test_calculator_basic_arithmetic(self):
        """Test calculator with basic arithmetic."""
        assert calculator("2 + 2") == "4"
        assert calculator("10 * 5") == "50"
        assert calculator("100 / 4") == "25.0"

    def test_calculator_with_functions(self):
        """Test calculator with allowed functions."""
        assert calculator("abs(-5)") == "5"
        assert calculator("max(10, 20, 5)") == "20"
        assert calculator("pow(2, 8)") == "256"

    def test_calculator_invalid_expression(self):
        """Test calculator with invalid expression."""
        result = calculator("invalid expression")
        assert "Error" in result

    def test_calculator_security(self):
        """Test that calculator blocks dangerous operations."""
        # Should not allow importing modules or accessing builtins
        result = calculator("__import__('os').system('echo test')")
        assert "Error" in result

    def test_format_results_markdown(self):
        """Test formatting results as markdown."""
        data = "Item 1\nItem 2\nItem 3"
        result = format_results(data, "markdown")

        assert "## Results" in result
        assert "- Item 1" in result
        assert "- Item 2" in result

    def test_format_results_json(self):
        """Test formatting results as JSON."""
        data = "Test data"
        result = format_results(data, "json")

        assert '"result"' in result or '"Test data"' in result
        assert "{" in result and "}" in result

    def test_format_results_plain(self):
        """Test formatting results as plain text."""
        data = "Plain text data"
        result = format_results(data, "plain")

        assert result == data

    def test_tool_schemas_structure(self):
        """Test that tool schemas have correct structure."""
        assert "function_declarations" in TOOL_SCHEMAS
        assert len(TOOL_SCHEMAS["function_declarations"]) == 3

        tool_names = [tool["name"] for tool in TOOL_SCHEMAS["function_declarations"]]
        assert "web_search" in tool_names
        assert "calculator" in tool_names
        assert "format_results" in tool_names


class TestResearchAgent:
    """Test suite for the research agent."""

    @patch("research_agent.genai.Client")
    def test_agent_direct_response(self, mock_client_class):
        """Test agent providing direct answer without tools."""
        from research_agent import research_agent

        # Mock response without function calls
        mock_part = Mock()
        mock_part.function_call = None

        mock_candidate = Mock()
        mock_candidate.content.parts = [mock_part]

        mock_response = Mock()
        mock_response.candidates = [mock_candidate]
        mock_response.text = "Here is a direct answer."

        mock_client = Mock()
        mock_client.models.generate_content.return_value = mock_response
        mock_client_class.return_value = mock_client

        os.environ["GEMINI_API_KEY"] = "test_key"

        result = research_agent("Simple question?", max_steps=3)

        assert result == "Here is a direct answer."

    @patch("research_agent.genai.Client")
    def test_agent_uses_multiple_tools(self, mock_client_class):
        """Test agent using multiple tools in sequence."""
        from research_agent import research_agent

        # First response: agent calls web_search
        mock_func_call_1 = Mock()
        mock_func_call_1.name = "web_search"
        mock_func_call_1.args = {"query": "ai agents"}

        mock_part_1 = Mock()
        mock_part_1.function_call = mock_func_call_1

        mock_candidate_1 = Mock()
        mock_candidate_1.content.parts = [mock_part_1]

        mock_response_1 = Mock()
        mock_response_1.candidates = [mock_candidate_1]

        # Second response: agent calls calculator
        mock_func_call_2 = Mock()
        mock_func_call_2.name = "calculator"
        mock_func_call_2.args = {"expression": "2 + 2"}

        mock_part_2 = Mock()
        mock_part_2.function_call = mock_func_call_2

        mock_candidate_2 = Mock()
        mock_candidate_2.content.parts = [mock_part_2]

        mock_response_2 = Mock()
        mock_response_2.candidates = [mock_candidate_2]

        # Third response: final answer
        mock_part_3 = Mock()
        mock_part_3.function_call = None

        mock_candidate_3 = Mock()
        mock_candidate_3.content.parts = [mock_part_3]

        mock_response_3 = Mock()
        mock_response_3.candidates = [mock_candidate_3]
        mock_response_3.text = "Based on research and calculation, here's the answer."

        mock_client = Mock()
        mock_client.models.generate_content.side_effect = [
            mock_response_1,
            mock_response_2,
            mock_response_3,
        ]
        mock_client_class.return_value = mock_client

        os.environ["GEMINI_API_KEY"] = "test_key"

        result = research_agent("Complex query requiring multiple steps", max_steps=5)

        assert "answer" in result.lower()
        assert mock_client.models.generate_content.call_count == 3

    @patch("research_agent.genai.Client")
    def test_agent_respects_max_steps(self, mock_client_class):
        """Test that agent respects max_steps limit."""
        from research_agent import research_agent

        # Always return function call (to test max steps)
        mock_func_call = Mock()
        mock_func_call.name = "web_search"
        mock_func_call.args = {"query": "test"}

        mock_part = Mock()
        mock_part.function_call = mock_func_call

        mock_candidate = Mock()
        mock_candidate.content.parts = [mock_part]

        mock_response = Mock()
        mock_response.candidates = [mock_candidate]

        # Final response after max steps
        mock_part_final = Mock()
        mock_part_final.function_call = None

        mock_candidate_final = Mock()
        mock_candidate_final.content.parts = [mock_part_final]

        mock_response_final = Mock()
        mock_response_final.candidates = [mock_candidate_final]
        mock_response_final.text = "Final answer after max steps."

        mock_client = Mock()
        # Return function call for max_steps, then final answer
        mock_client.models.generate_content.side_effect = [mock_response] * 2 + [
            mock_response_final
        ]
        mock_client_class.return_value = mock_client

        os.environ["GEMINI_API_KEY"] = "test_key"

        result = research_agent("Test query", max_steps=2)

        # Should make exactly max_steps + 1 calls (max_steps loop calls + final answer call)
        assert mock_client.models.generate_content.call_count == 3

    def test_agent_missing_api_key(self):
        """Test that agent raises error when API key is missing."""
        from research_agent import research_agent

        original_key = os.environ.get("GEMINI_API_KEY")
        if "GEMINI_API_KEY" in os.environ:
            del os.environ["GEMINI_API_KEY"]

        try:
            with pytest.raises(ValueError, match="GEMINI_API_KEY not found"):
                research_agent("Test query")
        finally:
            if original_key:
                os.environ["GEMINI_API_KEY"] = original_key
