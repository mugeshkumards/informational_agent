"""
Tool implementations for weather and news queries.
"""

from typing import Dict, Optional


def weather_tool(city: str) -> Optional[Dict]:
    """
    Fetch weather data for a given city.
    
    Args:
        city: Name of the city
        
    Returns:
        Dictionary with temperature, condition, and city
        or None if request fails
    """
    # Mock response (no external API used)
    return {
        "temperature": 31,
        "condition": "Clear skies",
        "city": city
    }


def news_tool(topic: str) -> Optional[Dict]:
    """
    Fetch news headlines for a given topic.
    
    Args:
        topic: News topic or keyword
        
    Returns:
        Dictionary with topic and list of headlines
        or None if request fails
    """
    # Mock response (no external API used)
    return {
        "topic": topic,
        "headlines": [
            f"Latest developments in {topic}",
            f"Experts discuss future of {topic}",
            f"New research findings about {topic}"
        ]
    }


# Tool registry for easy access
TOOLS = {
    "weather": weather_tool,
    "news": news_tool
}
