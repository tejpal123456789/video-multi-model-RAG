"""Command line interface for Video RAG Agent."""

import click
import asyncio
from pathlib import Path

from .agents.video_rag_agent import VideoRAGAgent
from .config import get_settings

settings = get_settings()


@click.group()
def main():
    """Video RAG Agent CLI."""
    pass


@main.command()
@click.option("--video-path", "-v", required=True, help="Path to the video file")
@click.option("--query", "-q", required=True, help="Query about the video")
async def ask_question(video_path: str, query: str):
    """Ask a question about a video."""
    agent = VideoRAGAgent()
    await agent.initialize()
    
    # Process video if needed
    await agent.upload_video(video_path)
    
    # Ask question
    responses = await agent.process_user_message(query, video_path)
    
    for response in responses:
        click.echo(f"Assistant: {response.content}")
        if response.video_clip_path:
            click.echo(f"Video clip: {response.video_clip_path}")


@main.command()
@click.option("--video-path", "-v", required=True, help="Path to the video file")
@click.option("--query", "-q", required=True, help="Search query for video clip")
async def search_clip(video_path: str, query: str):
    """Search for a video clip based on query."""
    agent = VideoRAGAgent()
    await agent.initialize()
    
    # Process video if needed
    await agent.upload_video(video_path)
    
    # Search for clip
    responses = await agent.process_user_message(f"Find video clip: {query}", video_path)
    
    for response in responses:
        click.echo(f"Assistant: {response.content}")
        if response.video_clip_path:
            click.echo(f"Video clip: {response.video_clip_path}")


@main.command()
@click.option("--video-path", "-v", required=True, help="Path to the video file")
async def process_video(video_path: str):
    """Process a video file for searching."""
    agent = VideoRAGAgent()
    await agent.initialize()
    
    success = await agent.upload_video(video_path)
    
    if success:
        click.echo(f"✅ Successfully processed video: {video_path}")
    else:
        click.echo(f"❌ Failed to process video: {video_path}")


@main.command()
async def list_videos():
    """List available videos."""
    agent = VideoRAGAgent()
    await agent.initialize()
    
    videos = agent.get_available_videos()
    
    if videos:
        click.echo("Available videos:")
        for video in videos:
            click.echo(f"  • {video}")
    else:
        click.echo("No videos available.")


@main.command()
@click.option("--port", "-p", default=8501, help="Port for Streamlit app")
@click.option("--host", "-h", default="0.0.0.0", help="Host for Streamlit app")
def run_ui(port: int, host: str):
    """Run the Streamlit UI."""
    import subprocess
    import sys
    
    ui_path = Path(__file__).parent.parent.parent / "ui" / "app.py"
    
    cmd = [
        sys.executable, "-m", "streamlit", "run",
        str(ui_path),
        "--server.port", str(port),
        "--server.address", host
    ]
    
    subprocess.run(cmd)


# Wrapper functions for async commands
def run_async_command(coro):
    """Run an async command."""
    asyncio.run(coro)


# Update command decorators to handle async
for command in [ask_question, search_clip, process_video, list_videos]:
    if asyncio.iscoroutinefunction(command.callback):
        original_callback = command.callback
        command.callback = lambda *args, **kwargs: run_async_command(original_callback(*args, **kwargs))


if __name__ == "__main__":
    main()
