"""
Core agent logic with LLM integration.
"""

import json
import re
from typing import Dict, Tuple
from openai import OpenAI
from .config import Config
from .prompts import (
    SYSTEM_PROMPT,
    TOOL_SELECTION_PROMPT,
    WEATHER_RESPONSE_PROMPT,
    NEWS_RESPONSE_PROMPT,
    FALLBACK_PROMPT
)
from .tools import TOOLS


class AIAgent:
    """AI Agent with tool selection and LLM integration."""
    
    def __init__(self):
        """Initialize the AI agent."""
        if Config.OPENROUTER_API_KEY:
            self.client = OpenAI(
                base_url=Config.OPENROUTER_BASE_URL,
                api_key=Config.OPENROUTER_API_KEY
            )
        else:
            self.client = None
            print("Warning: No OpenRouter API key found. Using mock responses.")
    
    def _call_llm(self, prompt: str, system_prompt: str = None) -> str:
        """
        Call the LLM with a prompt.
        
        Args:
            prompt: User prompt
            system_prompt: Optional system prompt
            
        Returns:
            LLM response text
        """
        if not self.client:
            # Mock response for testing
            return '{"action": "none", "argument": ""}'
        
        try:
            messages = []
            
            if system_prompt:
                messages.append({
                    "role": "system",
                    "content": system_prompt
                })
            
            messages.append({
                "role": "user",
                "content": prompt
            })
            
            response = self.client.chat.completions.create(
                model=Config.LLM_MODEL,
                messages=messages,
                temperature=Config.LLM_TEMPERATURE,
                max_tokens=500
            )
            
            return response.choices[0].message.content.strip()
            
        except Exception as e:
            print(f"LLM error: {e}")
            return ""
    
    def select_tool(self, user_query: str) -> Dict:
        """
        Use LLM to select the appropriate tool.
        
        Args:
            user_query: User's question
            
        Returns:
            Dictionary with 'action' and 'argument'
        """
        prompt = TOOL_SELECTION_PROMPT.format(user_query=user_query)
        response = self._call_llm(prompt, SYSTEM_PROMPT)
        
        try:
            # Extract JSON from response (handle markdown code blocks)
            json_match = re.search(r'\{[^}]+\}', response)
            if json_match:
                decision = json.loads(json_match.group())
            else:
                decision = json.loads(response)
            
            # Validate response
            if "action" not in decision:
                decision = {"action": "none", "argument": ""}
            
            return decision
            
        except json.JSONDecodeError:
            # Fallback if JSON parsing fails
            return {"action": "none", "argument": ""}
    
    def format_weather_response(self, weather_data: Dict) -> str:
        """
        Format weather data into a friendly response.
        
        Args:
            weather_data: Dictionary with temperature, condition, city
            
        Returns:
            Formatted response string
        """
        prompt = WEATHER_RESPONSE_PROMPT.format(
            temperature=weather_data["temperature"],
            condition=weather_data["condition"],
            city=weather_data["city"]
        )
        
        response = self._call_llm(prompt)
        
        # Fallback if LLM fails
        if not response:
            temp = weather_data["temperature"]
            cond = weather_data["condition"]
            city = weather_data["city"]
            return f"🌤️ Today in {city} it's {temp}°C with {cond.lower()}."
        
        return response
    
    def format_news_response(self, news_data: Dict) -> str:
        """
        Format news data into a friendly response.
        
        Args:
            news_data: Dictionary with topic and headlines
            
        Returns:
            Formatted response string
        """
        headlines_text = "\n".join([
            f"• {headline}" for headline in news_data["headlines"]
        ])
        
        prompt = NEWS_RESPONSE_PROMPT.format(
            topic=news_data["topic"],
            headlines=headlines_text
        )
        
        response = self._call_llm(prompt)
        
        # Fallback if LLM fails
        if not response:
            return f"📰 Top {news_data['topic']} News:\n{headlines_text}"
        
        return response
    
    def get_fallback_response(self) -> str:
        """
        Get a graceful fallback response for errors.
        
        Returns:
            Fallback message string
        """
        response = self._call_llm(FALLBACK_PROMPT)
        
        if not response:
            return "⚠️ I couldn't fetch that information right now. Please try again in a few minutes."
        
        return response
    
    def process_query(self, user_query: str) -> Tuple[str, Dict]:
        """
        Process a user query end-to-end.
        
        Args:
            user_query: User's question
            
        Returns:
            Tuple of (response_text, metadata_dict)
        """
        # Step 1: Tool selection
        decision = self.select_tool(user_query)
        action = decision.get("action", "none")
        argument = decision.get("argument", "")
        
        metadata = {
            "action": action,
            "argument": argument,
            "tool_used": action if action != "none" else None
        }
        
        # Step 2: Execute tool if needed
        if action in ["weather", "news"] and argument:
            tool_function = TOOLS.get(action)
            
            if tool_function:
                tool_result = tool_function(argument)
                
                if tool_result:
                    # Step 3: Format response
                    if action == "weather":
                        response = self.format_weather_response(tool_result)
                    else:  # news
                        response = self.format_news_response(tool_result)
                    
                    metadata["success"] = True
                    return response, metadata
        
        # If no tool or tool failed
        if action == "none":
            # General conversation - use LLM directly
            response = self._call_llm(user_query, SYSTEM_PROMPT)
            if response:
                metadata["success"] = True
                return response, metadata
        
        # Fallback for errors
        metadata["success"] = False
        return self.get_fallback_response(), metadata
