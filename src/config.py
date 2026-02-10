"""
Configuration management for the AI agent.
"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


class Config:
    """Application configuration."""
    
    # API Keys
    OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY", "")
    
    # LLM Settings
    LLM_MODEL = os.getenv("LLM_MODEL", "meta-llama/llama-3.1-70b-instruct")
    LLM_TEMPERATURE = float(os.getenv("LLM_TEMPERATURE", "0.3"))
    
    # OpenRouter API Settings
    OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1"
    
    # App Settings
    APP_TITLE = "🤖 AI Agent - Weather & News Assistant"
    APP_ICON = "🤖"
    
    @staticmethod
    def validate():
        """Check if required API keys are set."""
        warnings = []
        
        if not Config.OPENROUTER_API_KEY:
            warnings.append("⚠️ OPENROUTER_API_KEY not set - Agent will use mock responses")
        
        return warnings
