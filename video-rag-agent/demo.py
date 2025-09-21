#!/usr/bin/env python3
"""Demo script for Video RAG Agent."""

import asyncio
import sys
from pathlib import Path

# Add src to path
src_dir = Path(__file__).parent / "src"
sys.path.insert(0, str(src_dir))

from video_rag_agent.agents.video_rag_agent import VideoRAGAgent


async def demo_conversation():
    """Demo a conversation with the agent."""
    print("🎬 Video RAG Agent Demo")
    print("=" * 50)
    
    # Initialize agent
    print("🚀 Initializing agent...")
    agent = VideoRAGAgent()
    await agent.initialize()
    print("✅ Agent initialized")
    
    # Start new conversation
    conversation_id = await agent.start_new_conversation("Demo Conversation")
    print(f"💬 Started conversation: {conversation_id}")
    
    # Demo messages
    demo_messages = [
        "Hello! I'd like to chat about a video.",
        "Can you help me find a specific scene?",
        "What can you tell me about video content?"
    ]
    
    for message in demo_messages:
        print(f"\n👤 User: {message}")
        
        # Process message
        responses = await agent.process_user_message(message)
        
        for response in responses:
            print(f"🤖 Assistant: {response.content}")
            if response.video_clip_path:
                print(f"🎬 Video clip available: {response.video_clip_path}")
    
    # Show conversation info
    info = agent.get_conversation_info()
    print(f"\n�� Conversation Info:")
    print(f"  - ID: {info.get('conversation_id', 'N/A')}")
    print(f"  - Title: {info.get('title', 'N/A')}")
    print(f"  - Messages: {info.get('message_count', 0)}")
    print(f"  - Created: {info.get('created_at', 'N/A')}")


async def demo_video_processing():
    """Demo video processing capabilities."""
    print("\n🎥 Video Processing Demo")
    print("=" * 50)
    
    agent = VideoRAGAgent()
    await agent.initialize()
    
    # Example video path (replace with actual video)
    video_path = "path/to/your/video.mp4"
    
    if Path(video_path).exists():
        print(f"📹 Processing video: {video_path}")
        success = await agent.upload_video(video_path)
        
        if success:
            print("✅ Video processed successfully")
            
            # Ask about the video
            question = "What happens in this video?"
            print(f"\n❓ Question: {question}")
            
            responses = await agent.process_user_message(question, video_path)
            for response in responses:
                print(f"🤖 Answer: {response.content}")
        else:
            print("❌ Failed to process video")
    else:
        print(f"⚠️  Video not found: {video_path}")
        print("Please update the video_path variable with a valid video file.")


def main():
    """Run the demo."""
    try:
        # Run conversation demo
        asyncio.run(demo_conversation())
        
        # Run video processing demo
        asyncio.run(demo_video_processing())
        
        print("\n🎉 Demo completed successfully!")
        print("\nTo run the full application:")
        print("  streamlit run ui/app.py")
        
    except Exception as e:
        print(f"❌ Demo failed: {e}")
        print("\nTroubleshooting:")
        print("1. Make sure you have installed all dependencies")
        print("2. Check your .env file configuration")
        print("3. Ensure the MCP server is running")
        return 1
    
    return 0


if __name__ == "__main__":
    sys.exit(main())
