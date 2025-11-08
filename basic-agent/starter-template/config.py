"""
Configuration management for your agent

This module handles loading configuration from environment variables
and providing defaults.
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from .env file
env_path = Path(__file__).parent.parent / ".env"
load_dotenv(env_path)


class Config:
    """Configuration settings for the agent."""

    # Gemini API settings
    GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY", "")
    GEMINI_MODEL: str = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

    # Agent settings
    MAX_AGENT_STEPS: int = int(os.getenv("MAX_AGENT_STEPS", "5"))
    AGENT_TEMPERATURE: float = float(os.getenv("AGENT_TEMPERATURE", "0.7"))

    # Add your own configuration here
    # Example:
    # DATABASE_URL: str = os.getenv("DATABASE_URL", "")
    # API_TIMEOUT: int = int(os.getenv("API_TIMEOUT", "30"))

    @classmethod
    def validate(cls) -> None:
        """
        Validate that required configuration is present.

        Raises:
            ValueError: If required configuration is missing
        """
        if not cls.GEMINI_API_KEY:
            raise ValueError(
                "GEMINI_API_KEY is required. Set it in your .env file.\n"
                "Get your free API key at: https://aistudio.google.com"
            )

    @classmethod
    def display(cls) -> None:
        """Display current configuration (excluding sensitive data)."""
        print("=" * 60)
        print("Agent Configuration")
        print("=" * 60)
        print(f"Model: {cls.GEMINI_MODEL}")
        print(f"Max Steps: {cls.MAX_AGENT_STEPS}")
        print(f"Temperature: {cls.AGENT_TEMPERATURE}")
        print(f"API Key: {'✓ Set' if cls.GEMINI_API_KEY else '✗ Not Set'}")
        print("=" * 60)


# Validate configuration on import
Config.validate()
