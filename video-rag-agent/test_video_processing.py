#!/usr/bin/env python3
"""Test script to directly test video processing."""

import sys
import os
from pathlib import Path

# Add video-mcp to path
video_mcp_path = Path(__file__).parent.parent / "video-mcp" / "src"
sys.path.insert(0, str(video_mcp_path))

def test_video_processing():
    """Test video processing directly."""
    print("🧪 Testing video processing directly...")
    
    try:
        from video_mcp.tools import process_video
        
        # Test with a video file
        video_path = "/Users/tejpalkumawat/Documents/common_repo_genai/logs/Multi_Model_RAG__Chat_with_video__/data/test4.mp4"
        
        if not os.path.exists(video_path):
            print(f"❌ Video file not found: {video_path}")
            return False
        
        print(f"�� Processing video: {video_path}")
        result = process_video(video_path)
        print(f"✅ Video processing result: {result}")
        
        # Check if .records directory has content
        records_dir = Path("../video-mcp/.records")
        if records_dir.exists():
            files = list(records_dir.glob("*"))
            print(f"📁 Records directory contents: {files}")
        else:
            print("❌ Records directory not found")
        
        return True
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = test_video_processing()
    sys.exit(0 if success else 1)
