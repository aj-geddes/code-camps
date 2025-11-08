"""
Tool definitions for the Weather Agent

This module contains the actual tool implementations and their schemas
for Gemini's function calling.
"""

from typing import Dict, Any
from datetime import datetime


def get_weather(location: str, date: str) -> Dict[str, Any]:
    """
    Get weather forecast for a location.

    This is a simulated weather API - in a real application, you would
    call an actual weather service like OpenWeatherMap, Weather.gov, etc.

    Args:
        location: City name or coordinates (e.g., "San Francisco, CA")
        date: Date in YYYY-MM-DD format

    Returns:
        Weather information dictionary with temperature, condition, humidity
    """
    # Simulate different weather based on location (for demo purposes)
    weather_data = {
        "san francisco": {
            "temperature": 18,
            "condition": "Foggy",
            "humidity": 75,
            "wind_speed": 15,
        },
        "new york": {
            "temperature": 22,
            "condition": "Partly cloudy",
            "humidity": 65,
            "wind_speed": 20,
        },
        "miami": {
            "temperature": 30,
            "condition": "Sunny",
            "humidity": 80,
            "wind_speed": 10,
        },
        "seattle": {
            "temperature": 15,
            "condition": "Rainy",
            "humidity": 85,
            "wind_speed": 25,
        },
        "default": {
            "temperature": 20,
            "condition": "Partly cloudy",
            "humidity": 60,
            "wind_speed": 12,
        },
    }

    # Normalize location for lookup
    location_key = location.lower().split(",")[0].strip()

    # Get weather data or use default
    weather = weather_data.get(location_key, weather_data["default"])

    return {
        "location": location,
        "date": date,
        "temperature_celsius": weather["temperature"],
        "temperature_fahrenheit": round(weather["temperature"] * 9 / 5 + 32),
        "condition": weather["condition"],
        "humidity": weather["humidity"],
        "wind_speed_kmh": weather["wind_speed"],
    }


# Tool schema for Gemini function calling
# This tells Gemini what the function does and what parameters it needs
WEATHER_TOOL_SCHEMA = {
    "function_declarations": [
        {
            "name": "get_weather",
            "description": "Get weather forecast for a specific location and date. Returns temperature, conditions, humidity, and wind speed.",
            "parameters": {
                "type": "object",
                "properties": {
                    "location": {
                        "type": "string",
                        "description": "City name or coordinates (e.g., 'San Francisco, CA', 'New York', 'Miami')",
                    },
                    "date": {
                        "type": "string",
                        "description": "Date in YYYY-MM-DD format (e.g., '2024-03-15')",
                    },
                },
                "required": ["location", "date"],
            },
        }
    ]
}


# Map function names to their implementations
TOOL_FUNCTIONS = {"get_weather": get_weather}
