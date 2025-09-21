#!/usr/bin/env python3
"""Basic usage example for Video RAG Agent."""

import asyncio
import sys
from pathlib import Path

# Add src to path
src_dir = Path(__file__).parent.parent / "src"
sys.path.insert(0, str(src_dir))

from video_rag_agent.agents.video_rag_agent import VideoRAGAgent


async def main():
    """Basic usage example."""
    print("🎬 Video RAG Agent - Basic Usage Example")
    print("=" * 50)
    
    # Initialize agent
    print("🚀 Initializing agent...")
    agent = VideoRAGAgent()
    await agent.initialize()
    print("✅ Agent initialized")
    
    # Example video path (replace with your video)
    video_path = "path/to/your/video.mp4"
    
    # Check if video exists
    if not Path(video_path).exists():
        print(f"⚠️  Video not found: {video_path}")
        print("Please update the video_path variable with a valid video file.")
        return
    
    # Process video
    print(f"📹 Processing video: {video_path}")
    success = await agent.upload_video(video_path)
    
    if success:
        print("✅ Video processed successfully")
        
        # Ask questions about the video
        questions = [
            "What happens in this video?",
            "Find the part where someone is walking",
            "What is the main topic of this video?"
        ]
        
        for question in questions:
            print(f"\n❓ Question: {question}")
            responses = await agent.process_user_message(question, video_path)
            
            for response in responses:
                print(f"🤖 Answer: {response.content}")
                if response.video_clip_path:
                    print(f"🎬 Video clip: {response.video_clip_path}")
    else:
        print("❌ Failed to process video")


if __name__ == "__main__":
    asyncio.run(main())
