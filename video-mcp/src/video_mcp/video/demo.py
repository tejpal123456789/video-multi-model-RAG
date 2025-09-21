
#!/usr/bin/env python3
"""
Simple script to run the video processor directly with a local video file.
This script allows you to test the video processing pipeline end-to-end.
"""

import os
import sys
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()
      # Import after adding to path
from video_mcp.video.ingestion.video_processor import VideoProcessor
from video_mcp.config import get_settings
# # Add the video-mcp src directory to Python path
# video_mcp_src = Path(__file__).parent / "video-mcp" / "src"
# sys.path.insert(0, str(video_mcp_src))

def run_video_processor(video_path: str):
    """
    Run the video processor with a local video file.
    
    Args:
        video_path (str): Path to your local video file
    """

  
    
    # Check if video file exists
    if not os.path.exists(video_path):
        print(f"Error: Video file '{video_path}' not found!")
        return False
        
    print(f"Processing video: {video_path}")
    print("=" * 50)
    
    # Initialize the video processor
    processor = VideoProcessor()
    
    # Setup the table (this creates the database structure)
    print("Setting up video table...")
    processor.setup_table(video_name=video_path)
    
    # Add the video to the table (this processes the video)
    print("Adding video to table and processing...")
    result = processor.add_video(video_path=video_path)

    from video_mcp.video.video_search_engine import VideoSearchEngine
    output = VideoSearchEngine().search("What is the main topic of the video?")
    print(output)
    
    if result:
        print("=" * 50)
        print("✅ Video processing completed successfully!")
        print(f"Video has been processed and indexed: {video_path}")
        return True
    else:
        print("❌ Video processing failed!")
        return False
            
    
     
    

def main():

    video_path = "/Users/tejpalkumawat/Documents/common_repo_genai/logs/Multi_Model_RAG__Chat_with_video__/data/test.mp4"
    
    try: 
        success = run_video_processor(video_path)
    except Exception as e:
        print(f"Error processing video: {e}")
    
   

if __name__ == "__main__":
    main()
