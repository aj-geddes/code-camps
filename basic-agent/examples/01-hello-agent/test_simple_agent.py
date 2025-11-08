"""
Tests for Example 1: Hello Agent
"""

import os
import pytest
from unittest.mock import Mock, patch
from simple_agent import simple_agent


class TestSimpleAgent:
    """Test suite for the simple agent."""

    @patch("simple_agent.genai.Client")
    def test_simple_agent_basic_response(self, mock_client_class):
        """Test that the agent returns a basic response."""
        # Mock the Gemini API response
        mock_response = Mock()
        mock_response.text = "An AI agent is software that perceives and acts autonomously."

        mock_client = Mock()
        mock_client.models.generate_content.return_value = mock_response
        mock_client_class.return_value = mock_client

        # Set API key
        os.environ["GEMINI_API_KEY"] = "test_key"

        # Test the agent
        result = simple_agent("What is an AI agent?")

        assert result == "An AI agent is software that perceives and acts autonomously."
        mock_client.models.generate_content.assert_called_once()

    def test_simple_agent_missing_api_key(self):
        """Test that the agent raises an error when API key is missing."""
        # Temporarily remove API key
        original_key = os.environ.get("GEMINI_API_KEY")
        if "GEMINI_API_KEY" in os.environ:
            del os.environ["GEMINI_API_KEY"]

        try:
            with pytest.raises(ValueError, match="GEMINI_API_KEY not found"):
                simple_agent("Test prompt")
        finally:
            # Restore original key if it existed
            if original_key:
                os.environ["GEMINI_API_KEY"] = original_key

    @patch("simple_agent.genai.Client")
    def test_simple_agent_handles_errors(self, mock_client_class):
        """Test that the agent handles API errors gracefully."""
        # Mock an API error
        mock_client = Mock()
        mock_client.models.generate_content.side_effect = Exception("API Error")
        mock_client_class.return_value = mock_client

        os.environ["GEMINI_API_KEY"] = "test_key"

        # Test error handling
        result = simple_agent("Test prompt")

        assert "Error:" in result
        assert "API Error" in result

    @patch("simple_agent.genai.Client")
    def test_simple_agent_uses_custom_model(self, mock_client_class):
        """Test that the agent uses custom model from environment."""
        mock_response = Mock()
        mock_response.text = "Test response"

        mock_client = Mock()
        mock_client.models.generate_content.return_value = mock_response
        mock_client_class.return_value = mock_client

        os.environ["GEMINI_API_KEY"] = "test_key"
        os.environ["GEMINI_MODEL"] = "gemini-pro"

        simple_agent("Test prompt")

        # Check that generate_content was called with the custom model
        call_args = mock_client.models.generate_content.call_args
        assert call_args[1]["model"] == "gemini-pro"
