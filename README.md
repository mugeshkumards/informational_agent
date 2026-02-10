# 🤖 AI Agent - Weather & News Assistant

An intelligent AI agent with Streamlit interface that automatically selects the right tool (weather or news) based on user queries using LLM-powered decision making.

![AI Agent](https://img.shields.io/badge/AI-Agent-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-1.30+-red)
![Groq](https://img.shields.io/badge/LLM-Groq-purple)

## ✨ Features

- 🧠 **Intelligent Tool Selection**: Uses LLM to automatically decide which tool to use
- 🌤️ **Weather Tool**: Real-time weather data from OpenWeatherMap API
- 📰 **News Tool**: Latest news headlines from NewsAPI
- 💬 **Natural Conversation**: Handles general queries gracefully
- 🎨 **Beautiful UI**: Clean Streamlit chat interface with emoji support
- 🔄 **Graceful Fallbacks**: Mock data available when API keys are not configured
- 📊 **Transparency**: Shows tool selection decisions and metadata

## 🏗️ Architecture

The application uses **5 specialized prompts** for different tasks:

1. **System Prompt** - Agent brain and tool descriptions
2. **Tool Selection Prompt** - JSON-based routing logic
3. **Weather Response Prompt** - Formats weather data beautifully
4. **News Response Prompt** - Presents news headlines
5. **Fallback Prompt** - Handles errors gracefully

```
User Query → Tool Selection (LLM) → Tool Execution → Response Formatting (LLM) → User
```

## 📁 Project Structure

```
informational_agent/
├── src/
│   ├── __init__.py
│   ├── prompts.py          # All 5 prompt templates
│   ├── tools.py            # Weather & news API integrations
│   ├── agent.py            # Core agent logic with LLM
│   └── config.py           # Configuration management
├── app.py                  # Streamlit application
├── requirements.txt        # Python dependencies
├── .env.example           # Environment variables template
└── README.md              # This file
```

## 🚀 Quick Start

### 1. Clone or Navigate to Project

```bash
cd "c:\Users\mugesh\Data Science\Projects\informational_agent"
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure API Keys

Copy `.env.example` to `.env` and add your API keys:

```bash
copy .env.example .env
```

Edit `.env` with your API keys:
```env
GROQ_API_KEY=your_groq_api_key_here
OPENWEATHER_API_KEY=your_openweather_api_key_here  # Optional
NEWS_API_KEY=your_news_api_key_here                # Optional
```

**Get API Keys:**
- **Groq** (Required): https://console.groq.com
- **OpenWeatherMap** (Optional): https://openweathermap.org/api
- **NewsAPI** (Optional): https://newsapi.org

> **Note**: Without API keys, the agent will use mock data for testing.

### 4. Run the Application

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

## 💡 Usage Examples

### Weather Queries
```
"What's the weather in Chennai?"
"How is the weather in London?"
"Tell me the temperature in New York"
```

### News Queries
```
"Show me the latest AI news"
"What's happening in space exploration?"
"Give me tech news"
```

### General Conversation
```
"Hello, how are you?"
"What can you do?"
"Tell me a joke"
```

## 🎯 How It Works

### 1. Tool Selection
The agent uses an LLM to analyze your query and returns a JSON decision:
```json
{
  "action": "weather",
  "argument": "Chennai"
}
```

### 2. Tool Execution
Based on the decision, the appropriate tool is called:
- `weather_tool(city)` → Fetches weather data
- `news_tool(topic)` → Fetches news headlines
- No tool → Direct LLM response

### 3. Response Formatting
Another LLM call formats the data into a friendly, emoji-rich response:
```
🌤️ Today in Chennai it's 31°C with clear skies. Stay hydrated!
```

## 🛠️ Configuration

### Environment Variables

| Variable | Required | Description | Default |
|----------|----------|-------------|---------|
| `GROQ_API_KEY` | Yes | Groq API key for LLM | - |
| `OPENWEATHER_API_KEY` | No | OpenWeatherMap API key | Mock data |
| `NEWS_API_KEY` | No | NewsAPI key | Mock data |
| `LLM_MODEL` | No | Groq model name | `llama-3.1-70b-versatile` |
| `LLM_TEMPERATURE` | No | LLM temperature | `0.3` |

### Available Groq Models
- `llama-3.1-70b-versatile` (recommended)
- `llama-3.1-8b-instant`
- `mixtral-8x7b-32768`

## 🎨 Features Showcase

### Sidebar
- ✅ API key configuration status
- 🛠️ Available tools list
- 💡 Example queries
- 🗑️ Clear chat history button

### Chat Interface
- 💬 Chat message history
- 🔍 Tool selection metadata (expandable)
- 🎯 Visual tool indicators
- ⚡ Real-time responses

### Tool Selection Display
```
🌤️ Using weather_tool with argument: Chennai
```

## 🔧 Troubleshooting

### Issue: "No Groq API key found"
**Solution**: Make sure you've created a `.env` file and added `GROQ_API_KEY`

### Issue: Mock data showing instead of real data
**Solution**: Add `OPENWEATHER_API_KEY` and/or `NEWS_API_KEY` to `.env`

### Issue: Import errors
**Solution**: Ensure you're running from the project root directory

### Issue: API rate limits
**Solution**: Free API tiers have limits. Upgrade or wait for reset.

## 📝 Development

### Adding a New Tool

1. **Add prompt in `src/prompts.py`**:
```python
MYTOOL_RESPONSE_PROMPT = """..."""
```

2. **Implement tool in `src/tools.py`**:
```python
def mytool_tool(argument: str) -> Optional[Dict]:
    # Your implementation
    return {"key": "value"}

TOOLS["mytool"] = mytool_tool
```

3. **Update `src/agent.py`** to handle the new tool in `process_query()`

4. **Update system prompt** to include the new tool description

## 🤝 Contributing

Feel free to submit issues or pull requests!

## 📄 License

MIT License - feel free to use this project for learning or commercial purposes.

## 🙏 Acknowledgments

- **Groq** for fast LLM inference
- **OpenWeatherMap** for weather data
- **NewsAPI** for news headlines
- **Streamlit** for the beautiful UI framework

---

Built with ❤️ using Streamlit and Groq
