"""Simple Streamlit application for Video RAG Agent."""

import streamlit as st
import os
from pathlib import Path

# Import from the package structure
from video_rag_agent.agents.video_rag_agent import VideoRAGAgent
from video_rag_agent.models.conversation import Message, MessageRole, MessageType

# Import UI components using absolute imports
from ui.utils.session_state import (
    initialize_session_state,
    get_agent,
    get_conversation_history,
    add_message_to_history,
    get_current_video,
    set_agent_initialized,
    is_agent_initialized,
    set_current_video,
    get_uploaded_files,
    add_uploaded_file
)

from ui.components.sidebar import display_sidebar
from ui.components.chat_interface import (
    display_conversation_history,
    chat_input,
    display_typing_indicator,
    display_error_message
)
from ui.components.video_upload import (
    display_video_upload,
    display_video_selection,
    display_current_video_info,
    display_video_preview
)


# Configure Streamlit page
st.set_page_config(
    page_title="Video RAG Agent",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        text-align: center;
        padding: 1rem 0;
        border-bottom: 2px solid #e0e0e0;
        margin-bottom: 2rem;
    }
    
    .chat-container {
        max-height: 600px;
        overflow-y: auto;
        padding: 1rem;
        border: 1px solid #e0e0e0;
        border-radius: 10px;
        margin-bottom: 1rem;
    }
    
    .video-preview {
        border-radius: 10px;
        overflow: hidden;
    }
    
    .status-indicator {
        display: inline-block;
        width: 10px;
        height: 10px;
        border-radius: 50%;
        margin-right: 8px;
    }
    
    .status-ready {
        background-color: #4CAF50;
    }
    
    .status-error {
        background-color: #f44336;
    }
    
    .status-loading {
        background-color: #ff9800;
    }
</style>
""", unsafe_allow_html=True)


def initialize_agent():
    """Initialize the agent synchronously."""
    try:
        agent = get_agent()
        agent.initialize()
        set_agent_initialized(True)
        return True
    except Exception as e:
        st.error(f"Failed to initialize agent: {e}")
        return False


def process_user_message(message: str):
    """Process a user message and get agent response."""
    try:
        agent = get_agent()
        current_video = get_current_video()
        
        # Process message through agent
        responses = agent.process_user_message(message, current_video)
        
        # Add responses to conversation history
        for response in responses:
            add_message_to_history(response)
        
        return True
        
    except Exception as e:
        st.error(f"Error processing message: {e}")
        return False


def upload_and_process_video(video_path: str):
    """Upload and process a video."""
    try:
        agent = get_agent()
        success = agent.upload_video(video_path)
        
        if success:
            st.success("✅ Video processed successfully!")
            # Set the current video
            set_current_video(video_path)
        else:
            st.error("❌ Failed to process video")
        
        return success
        
    except Exception as e:
        st.error(f"Error uploading video: {e}")
        return False


def main():
    """Main application function."""
    # Initialize session state
    initialize_session_state()
    
    # Header
    st.markdown("""
    <div class="main-header">
        <h1>🎬 Video RAG Agent</h1>
        <p>Chat with your videos using AI-powered retrieval and generation</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Initialize agent if not already done
    if not is_agent_initialized():
        with st.spinner("Initializing agent..."):
            success = initialize_agent()
            if not success:
                st.error("Failed to initialize agent. Please check your configuration.")
                return
    
    # Create main layout
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Video upload and selection
        st.subheader("📹 Video Management")
        
        # Video upload
        uploaded_video_path = display_video_upload()
        
        # Process uploaded video - simplified logic
        if uploaded_video_path:
            # Check if this is a new upload by checking if it's different from current video
            current_video = get_current_video()
            if uploaded_video_path != current_video:
                with st.spinner("Processing video..."):
                    success = upload_and_process_video(uploaded_video_path)
                    if success:
                        # Add to uploaded files to prevent reprocessing
                        add_uploaded_file(os.path.basename(uploaded_video_path), uploaded_video_path)
                        st.rerun()
        
        # Video selection
        selected_video_path = display_video_selection()
        
        # Current video info
        display_current_video_info()
        
        # Video preview
        display_video_preview()
        
        st.divider()
        
        # Chat interface
        st.subheader("💬 Chat with Video")
        
        # Display conversation history
        with st.container():
            display_conversation_history()
        
        # Chat input
        user_message = chat_input()
        
        # Process user message
        if user_message:
            with st.spinner("Processing your message..."):
                success = process_user_message(user_message)
                if success:
                    st.rerun()
    
    with col2:
        # Sidebar
        display_sidebar()
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style='text-align: center; color: #666; font-size: 0.9em;'>
        <p>Video RAG Agent - Powered by LangGraph, Streamlit, and Anthropic Claude</p>
        <p>Upload a video and start chatting to explore its content!</p>
    </div>
    """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()
