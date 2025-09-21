"""Sidebar components."""

import streamlit as st
from typing import List

from ui.utils.session_state import (
    get_conversation_history,
    clear_conversation_history,
    get_agent,
    get_current_video,
    get_available_videos
)


def display_sidebar():
    """Display the main sidebar."""
    with st.sidebar:
        st.title("🎬 Video RAG Agent")
        
        # Display current video info
        current_video = get_current_video()
        if current_video:
            st.success(f"📹 Active: {current_video.split('/')[-1]}")
        else:
            st.warning("No video selected")
        
        st.divider()
        
        # Conversation controls
        st.subheader("💬 Conversation")
        
        # Clear conversation button
        if st.button("🗑️ Clear Chat", help="Clear the conversation history"):
            clear_conversation_history()
            st.rerun()
        
        # Display conversation stats
        history = get_conversation_history()
        st.metric("Messages", len(history))
        
        st.divider()
        
        # Available videos
        st.subheader("📁 Available Videos")
        available_videos = get_available_videos()
        
        if available_videos:
            for video in available_videos[:5]:  # Show first 5
                st.text(f"• {video.split('/')[-1]}")
            
            if len(available_videos) > 5:
                st.text(f"... and {len(available_videos) - 5} more")
        else:
            st.info("No videos available")
        
        st.divider()
        
        # Agent status
        st.subheader("🤖 Agent Status")
        agent = get_agent()
        
        if agent:
            try:
                st.success("✅ Agent Ready")
                
                # Display agent info safely
                info = agent.get_conversation_info()
                if info:
                    st.text(f"Conversation: {info.get('conversation_id', 'N/A')[:8]}...")
                    st.text(f"Messages: {info.get('message_count', 0)}")
                else:
                    st.text("Conversation: Initializing...")
                    st.text("Messages: 0")
            except Exception as e:
                st.warning("⚠️ Agent Status Unknown")
                st.text("Initializing...")
        else:
            st.error("❌ Agent Not Ready")
        
        st.divider()
        
        # Help section
        st.subheader("❓ Help")
        st.markdown("""
        **How to use:**
        1. Upload a video file
        2. Ask questions about the video
        3. Request specific video clips
        4. Get answers from video content
        
        **Example queries:**
        - "What happens in this video?"
        - "Show me the part where..."
        - "Find the scene with..."
        """)
        
        st.divider()
        
        # Footer
        st.markdown("""
        <div style='text-align: center; color: #666; font-size: 0.8em;'>
            Video RAG Agent v0.1.0<br>
            Powered by LangGraph & Streamlit
        </div>
        """, unsafe_allow_html=True)
