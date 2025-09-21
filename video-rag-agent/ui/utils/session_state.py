"""Session state management for Streamlit."""

import streamlit as st
from typing import Optional, List, Dict, Any
from datetime import datetime

from video_rag_agent.agents.video_rag_agent import VideoRAGAgent
from video_rag_agent.models.conversation import Message, Conversation


def initialize_session_state():
    """Initialize session state variables."""
    if "agent" not in st.session_state:
        st.session_state.agent = VideoRAGAgent()
    
    if "conversation_history" not in st.session_state:
        st.session_state.conversation_history = []
    
    if "current_video" not in st.session_state:
        st.session_state.current_video = None
    
    if "available_videos" not in st.session_state:
        st.session_state.available_videos = []
    
    if "agent_initialized" not in st.session_state:
        st.session_state.agent_initialized = False
    
    if "uploaded_files" not in st.session_state:
        st.session_state.uploaded_files = {}


def get_agent() -> VideoRAGAgent:
    """Get the current agent instance."""
    return st.session_state.agent


def get_conversation_history() -> List[Message]:
    """Get the current conversation history."""
    return st.session_state.conversation_history


def add_message_to_history(message: Message):
    """Add a message to the conversation history."""
    st.session_state.conversation_history.append(message)


def clear_conversation_history():
    """Clear the conversation history."""
    st.session_state.conversation_history = []


def set_current_video(video_path: str):
    """Set the current video."""
    st.session_state.current_video = video_path


def get_current_video() -> Optional[str]:
    """Get the current video path."""
    return st.session_state.current_video


def set_available_videos(videos: List[str]):
    """Set the list of available videos."""
    st.session_state.available_videos = videos


def get_available_videos() -> List[str]:
    """Get the list of available videos."""
    return st.session_state.available_videos


def set_agent_initialized(initialized: bool):
    """Set the agent initialization status."""
    st.session_state.agent_initialized = initialized


def is_agent_initialized() -> bool:
    """Check if the agent is initialized."""
    return st.session_state.agent_initialized


def add_uploaded_file(filename: str, file_path: str):
    """Add an uploaded file to the session state."""
    st.session_state.uploaded_files[filename] = file_path


def get_uploaded_files() -> Dict[str, str]:
    """Get the uploaded files."""
    return st.session_state.uploaded_files


def clear_uploaded_files():
    """Clear the uploaded files."""
    st.session_state.uploaded_files = {}
