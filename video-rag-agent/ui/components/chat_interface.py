"""Chat interface components for the Video RAG Agent."""

import streamlit as st
import os
from typing import Optional, List
from video_rag_agent.models.conversation import Message, MessageRole, MessageType
from ui.utils.session_state import get_conversation_history


def display_message(message: Message):
    """Display a single message in the chat interface."""
    with st.container():
        if message.role == MessageRole.USER:
            st.markdown(f"**You:** {message.content}")
        else:
            st.markdown(f"**Assistant:** {message.content}")
            
            # Display video clip if present and file exists
            if message.message_type == MessageType.VIDEO_CLIP and message.video_clip_path:
                if os.path.exists(message.video_clip_path):
                    st.video(message.video_clip_path)
                    st.success(f"🎬 Video displayed: {os.path.basename(message.video_clip_path)}")
                else:
                    st.warning(f"Video clip not found: {message.video_clip_path}")
            
            # Display image if present and file exists
            if message.message_type == MessageType.IMAGE and message.image_path:
                if os.path.exists(message.image_path):
                    st.image(message.image_path)
                else:
                    st.warning(f"Image not found: {message.image_path}")
            
            # Display timestamp
            if message.timestamp:
                st.caption(f"📅 {message.timestamp}")


def display_conversation_history():
    """Display the conversation history."""
    messages = get_conversation_history()
    
    for message in messages:
        display_message(message)


def chat_input() -> Optional[str]:
    """Get user input from the chat interface."""
    return st.chat_input("Ask me anything about your video...")


def display_typing_indicator():
    """Display a typing indicator while the agent is processing."""
    with st.spinner("🤔 Thinking..."):
        st.empty()


def display_error_message(error: str):
    """Display an error message to the user."""
    st.error(f"❌ {error}")
