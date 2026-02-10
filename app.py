"""
AI Agent Streamlit Application

An interactive chat interface for an AI agent with weather and news tools.
"""

import streamlit as st
from src.agent import AIAgent
from src.config import Config


# Page configuration
st.set_page_config(
    page_title=Config.APP_TITLE,
    page_icon=Config.APP_ICON,
    layout="centered",
    initial_sidebar_state="expanded"
)


def initialize_session_state():
    """Initialize session state variables."""
    if "messages" not in st.session_state:
        st.session_state.messages = []
    
    if "agent" not in st.session_state:
        st.session_state.agent = AIAgent()


def display_sidebar():
    """Display sidebar with configuration and info."""
    with st.sidebar:
        st.title("⚙️ Configuration")
        
        # Show API key status
        warnings = Config.validate()
        
        if not warnings:
            st.success("✅ All API keys configured!")
        else:
            st.warning("⚠️ Configuration Warnings")
            for warning in warnings:
                st.caption(warning)
        
        st.divider()
        
        st.subheader("🛠️ Available Tools")
        st.markdown("""
        - **🌤️ Weather Tool**: Get current weather for any city
        - **📰 News Tool**: Fetch latest news on any topic
        """)
        
        st.divider()
        
        st.subheader("💡 Example Queries")
        st.markdown("""
        - "What's the weather in Chennai?"
        - "Show me the latest AI news"
        - "How is the weather in London?"
        - "Tell me about space exploration news"
        - "Hello, how are you?"
        """)
        
        st.divider()
        
        # Clear chat button
        if st.button("🗑️ Clear Chat History", use_container_width=True):
            st.session_state.messages = []
            st.rerun()


def display_chat_history():
    """Display all chat messages."""
    for message in st.session_state.messages:
        role = message["role"]
        content = message["content"]
        
        with st.chat_message(role):
            st.markdown(content)
            
            # Show metadata for assistant messages
            if role == "assistant" and "metadata" in message:
                metadata = message["metadata"]
                
                if metadata.get("action") != "none":
                    with st.expander("🔍 Tool Selection Details", expanded=False):
                        st.json(metadata)


def get_tool_icon(action: str) -> str:
    """Get emoji icon for tool action."""
    icons = {
        "weather": "🌤️",
        "news": "📰",
        "none": "💬"
    }
    return icons.get(action, "🤖")


def main():
    """Main application function."""
    initialize_session_state()
    
    # Header
    st.title(Config.APP_TITLE)
    st.caption("Ask me about weather, news, or just chat! I'll intelligently select the right tool.")
    
    # Sidebar
    display_sidebar()
    
    # Display chat history
    display_chat_history()
    
    # Chat input
    if user_input := st.chat_input("Ask me anything..."):
        # Add user message to chat
        st.session_state.messages.append({
            "role": "user",
            "content": user_input
        })
        
        # Display user message
        with st.chat_message("user"):
            st.markdown(user_input)
        
        # Process query with agent
        with st.chat_message("assistant"):
            with st.spinner("🤔 Thinking..."):
                response, metadata = st.session_state.agent.process_query(user_input)
            
            # Show tool selection
            action = metadata.get("action", "none")
            argument = metadata.get("argument", "")
            
            if action != "none" and argument:
                tool_icon = get_tool_icon(action)
                st.caption(f"{tool_icon} Using **{action}_tool** with argument: `{argument}`")
            
            # Display response
            st.markdown(response)
        
        # Add assistant message to chat
        st.session_state.messages.append({
            "role": "assistant",
            "content": response,
            "metadata": metadata
        })


if __name__ == "__main__":
    main()
