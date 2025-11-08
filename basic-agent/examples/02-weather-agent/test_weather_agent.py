"""
Tests for Example 2: Weather Agent
"""

import os
import pytest
from unittest.mock import Mock, patch, MagicMock
from tools import get_weather, WEATHER_TOOL_SCHEMA


class TestWeatherTools:
    """Test suite for weather tool functions."""

    def test_get_weather_san_francisco(self):
        """Test weather lookup for San Francisco."""
        result = get_weather("San Francisco, CA", "2024-03-15")

        assert result["location"] == "San Francisco, CA"
        assert result["date"] == "2024-03-15"
        assert "temperature_celsius" in result
        assert "temperature_fahrenheit" in result
        assert result["condition"] == "Foggy"

    def test_get_weather_unknown_location(self):
        """Test weather lookup for unknown location uses default."""
        result = get_weather("Unknown City", "2024-03-15")

        assert result["location"] == "Unknown City"
        assert result["condition"] == "Partly cloudy"

    def test_weather_tool_schema_structure(self):
        """Test that the tool schema has the correct structure."""
        assert "function_declarations" in WEATHER_TOOL_SCHEMA
        assert len(WEATHER_TOOL_SCHEMA["function_declarations"]) == 1

        tool = WEATHER_TOOL_SCHEMA["function_declarations"][0]
        assert tool["name"] == "get_weather"
        assert "description" in tool
        assert "parameters" in tool
        assert tool["parameters"]["type"] == "object"
        assert "location" in tool["parameters"]["properties"]
        assert "date" in tool["parameters"]["properties"]


class TestWeatherAgent:
    """Test suite for the weather agent."""

    @patch("weather_agent.genai.Client")
    def test_agent_direct_response_no_tool(self, mock_client_class):
        """Test that agent can respond without using tools."""
        from weather_agent import weather_agent

        # Mock response without function call
        mock_part = Mock()
        mock_part.function_call = None
        mock_part.text = "Here's a weather joke: Why did the weather go to school?"

        mock_candidate = Mock()
        mock_candidate.content.parts = [mock_part]

        mock_response = Mock()
        mock_response.candidates = [mock_candidate]
        mock_response.text = "Here's a weather joke: Why did the weather go to school?"

        mock_client = Mock()
        mock_client.models.generate_content.return_value = mock_response
        mock_client_class.return_value = mock_client

        os.environ["GEMINI_API_KEY"] = "test_key"

        result = weather_agent("Tell me a joke about weather")

        assert "joke" in result.lower() or "weather" in result.lower()

    @patch("weather_agent.genai.Client")
    def test_agent_uses_tool(self, mock_client_class):
        """Test that agent calls weather tool when appropriate."""
        from weather_agent import weather_agent
        from google.genai import types

        # Mock function call
        mock_function_call = Mock()
        mock_function_call.name = "get_weather"
        mock_function_call.args = {"location": "San Francisco", "date": "2024-03-15"}

        mock_part_with_call = Mock()
        mock_part_with_call.function_call = mock_function_call

        mock_candidate1 = Mock()
        mock_candidate1.content.parts = [mock_part_with_call]

        mock_response1 = Mock()
        mock_response1.candidates = [mock_candidate1]

        # Mock final response after tool execution
        mock_response2 = Mock()
        mock_response2.text = "It's 18°C and foggy in San Francisco."

        mock_client = Mock()
        mock_client.models.generate_content.side_effect = [mock_response1, mock_response2]
        mock_client_class.return_value = mock_client

        os.environ["GEMINI_API_KEY"] = "test_key"

        result = weather_agent("What's the weather in San Francisco on 2024-03-15?")

        assert "18" in result or "foggy" in result.lower()
        assert mock_client.models.generate_content.call_count == 2

    def test_agent_missing_api_key(self):
        """Test that agent raises error when API key is missing."""
        from weather_agent import weather_agent

        original_key = os.environ.get("GEMINI_API_KEY")
        if "GEMINI_API_KEY" in os.environ:
            del os.environ["GEMINI_API_KEY"]

        try:
            with pytest.raises(ValueError, match="GEMINI_API_KEY not found"):
                weather_agent("Test prompt")
        finally:
            if original_key:
                os.environ["GEMINI_API_KEY"] = original_key
