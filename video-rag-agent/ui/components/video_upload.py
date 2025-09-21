"""Video upload and management components."""

import streamlit as st
import os
from typing import Optional, List
from pathlib import Path

from ui.utils.session_state import (
    get_current_video, 
    set_current_video, 
    get_available_videos,
    set_available_videos,
    add_uploaded_file,
    get_uploaded_files
)


def display_video_upload():
    """Display video upload interface."""
    st.subheader("📹 Video Upload")
    
    uploaded_file = st.file_uploader(
        "Choose a video file",
        type=['mp4', 'avi', 'mov', 'mkv', 'wmv', 'flv'],
        help="Upload a video file to start chatting about it"
    )
    
    if uploaded_file is not None:
        # Save uploaded file
        upload_dir = Path("shared_media")
        upload_dir.mkdir(exist_ok=True)
        
        file_path = upload_dir / uploaded_file.name
        
        with open(file_path, "wb") as f:
            f.write(uploaded_file.getbuffer())
        
        # Add to session state
        add_uploaded_file(uploaded_file.name, str(file_path))
        
        st.success(f"✅ Uploaded: {uploaded_file.name}")
        return str(file_path)
    
    return None


def display_video_selection():
    """Display video selection interface."""
    st.subheader("🎬 Select Video")
    
    available_videos = get_available_videos()
    uploaded_files = get_uploaded_files()
    
    if not available_videos and not uploaded_files:
        st.info("No videos available. Please upload a video first.")
        return None
    
    # Combine available videos and uploaded files
    all_videos = {}
    
    # Add available videos
    for video in available_videos:
        video_name = os.path.basename(video)
        all_videos[video_name] = video
    
    # Add uploaded files
    for filename, file_path in uploaded_files.items():
        all_videos[filename] = file_path
    
    if all_videos:
        selected_video_name = st.selectbox(
            "Choose a video:",
            options=list(all_videos.keys()),
            help="Select a video to chat about"
        )
        
        if selected_video_name:
            selected_video_path = all_videos[selected_video_name]
            set_current_video(selected_video_path)
            
            st.success(f"📹 Selected: {selected_video_name}")
            return selected_video_path
    
    return None


def display_current_video_info():
    """Display information about the current video."""
    current_video = get_current_video()
    
    if current_video:
        st.subheader("🎥 Current Video")
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.write(f"**File:** {os.path.basename(current_video)}")
            st.write(f"**Path:** {current_video}")
        
        with col2:
            if st.button("🔄 Change Video"):
                set_current_video(None)
                st.rerun()
    
    else:
        st.info("No video selected. Please upload or select a video.")


def display_video_preview():
    """Display a preview of the current video."""
    current_video = get_current_video()
    
    if current_video and os.path.exists(current_video):
        st.subheader("🎬 Video Preview")
        
        try:
            st.video(current_video)
        except Exception as e:
            st.error(f"Error displaying video: {e}")
    else:
        st.info("No video available for preview.")


def get_video_file_size(video_path: str) -> str:
    """Get human-readable file size."""
    try:
        size_bytes = os.path.getsize(video_path)
        
        if size_bytes < 1024:
            return f"{size_bytes} B"
        elif size_bytes < 1024 * 1024:
            return f"{size_bytes / 1024:.1f} KB"
        elif size_bytes < 1024 * 1024 * 1024:
            return f"{size_bytes / (1024 * 1024):.1f} MB"
        else:
            return f"{size_bytes / (1024 * 1024 * 1024):.1f} GB"
    except:
        return "Unknown"
