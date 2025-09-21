"""Main Video RAG Agent class."""

import uuid
from typing import Optional, List, Dict, Any
from datetime import datetime
from loguru import logger
import os
import time

from ..models.conversation import Conversation, Message, MessageRole, MessageType, AgentState
from ..workflows.video_rag_workflow import VideoRAGWorkflow
from ..utils.mcp_client import MCPClient
from ..config import get_settings

settings = get_settings()


class VideoRAGAgent:
    """Main agent for handling video RAG conversations."""
    
    def __init__(self):
        self.mcp_client = MCPClient()
        self.workflow = VideoRAGWorkflow(
            mcp_client=self.mcp_client,
            anthropic_api_key=os.getenv("ANTHROPIC_API_KEY")
        )
        self.current_state: Optional[AgentState] = None
        logger.info("🤖 Initialized Video RAG Agent")
    
    def initialize(self) -> None:
        """Initialize the agent and load system prompts."""
        try:
            logger.info("🔄 Initializing agent...")
            
            # Initialize MCP client first and wait for completion
            logger.info("🔄 Initializing MCP client...")
            if not self.mcp_client.initialize():
                logger.warning("⚠️ MCP client initialization failed, continuing with limited functionality")
                # Create state with empty prompts if MCP server is not available
                self.current_state = AgentState(
                    conversation=Conversation(
                        id=str(uuid.uuid4()),
                        title="New Conversation",
                        video_path=None
                    ),
                    available_videos=[],
                    system_prompts={},
                    response="MCP server not available. Please check if the server is running.",
                    current_video_path=None,
                    video_clip_path=None,
                    image_path=None
                )
                return
            
            # Wait a moment for the server to be fully ready
            time.sleep(1)
            
            # Get system prompts and available videos
            logger.info("🔄 Getting system prompts...")
            system_prompts = self.mcp_client.get_system_prompts()
            
            logger.info("🔄 Getting available videos...")
            available_videos = self.mcp_client.list_available_videos()
            
            # Create initial state
            self.current_state = AgentState(
                conversation=Conversation(
                    id=str(uuid.uuid4()),
                    title="New Conversation",
                    video_path=None
                ),
                available_videos=available_videos,
                system_prompts=system_prompts,
                current_video_path=None,
                response=None,
                video_clip_path=None,
                image_path=None
            )
            
            logger.info(f"✅ Agent initialized with {len(available_videos)} available videos")
            
        except Exception as e:
            logger.error(f"❌ Error initializing agent: {e}")
            # Create state with empty prompts if MCP server is not available
            self.current_state = AgentState(
                conversation=Conversation(
                    id=str(uuid.uuid4()),
                    title="New Conversation",
                    video_path=None
                ),
                available_videos=[],
                system_prompts={},
                response=f"Error initializing agent: {e}",
                current_video_path=None,
                video_clip_path=None,
                image_path=None
            )

    def get_conversation_info(self) -> Optional[Dict[str, Any]]:
        """Get current conversation information."""
        if not self.current_state or not self.current_state.conversation:
            return None
        return {
            "conversation_id": self.current_state.conversation.id,
            "title": self.current_state.conversation.title,
            "video_path": self.current_state.conversation.video_path,
            "message_count": len(self.current_state.conversation.messages),
        }

    def get_conversation_history(self) -> List[Message]:
        """Get the full conversation history."""
        return self.current_state.conversation.messages if self.current_state else []

    def get_current_video_path(self) -> Optional[str]:
        """Get the path of the currently active video."""
        return self.current_state.current_video_path if self.current_state else None

    def set_current_video_path(self, video_path: str) -> None:
        """Set the path of the currently active video."""
        if self.current_state:
            self.current_state.current_video_path = video_path
            self.current_state.conversation.video_path = video_path
            logger.info(f"�� Current video set to: {video_path}")

    def get_available_videos(self) -> List[str]:
        """Get a list of available videos."""
        return self.current_state.available_videos if self.current_state else []

    def upload_video(self, video_path: str) -> bool:
        """Upload and process a video."""
        if self.current_state:
            self.current_state.current_video_path = video_path
            self.current_state.conversation.video_path = video_path
            # Create a dummy user message to trigger the workflow for processing
            dummy_message = Message(
                id=str(uuid.uuid4()),
                role=MessageRole.USER,
                content=f"Process video: {video_path}",
                timestamp=datetime.now(),
                message_type=MessageType.TEXT
            )
            self.current_state.conversation.add_message(dummy_message)
            
            # Run the workflow to process the video
            new_state = self.workflow.process_message(self.current_state, f"Process video: {video_path}")
            self.current_state = new_state
            
            if self.current_state.error_count == 0:
                logger.info(f"✅ Video {video_path} processed successfully via agent workflow.")
                return True
            else:
                logger.error(f"❌ Video {video_path} failed to process via agent workflow. Error: {self.current_state.response}")
                return False
        return False

    def process_user_message(self, user_message: str) -> List[Message]:
        """Process a user message and return agent's responses."""
        if not self.current_state:
            logger.error("❌ Agent not initialized.")
            return [Message(
                id=str(uuid.uuid4()), 
                role=MessageRole.ASSISTANT, 
                content="Agent not initialized. Please refresh the page.", 
                message_type=MessageType.ERROR
            )]

        # Add user message to conversation history
        user_message_obj = Message(
            id=str(uuid.uuid4()),
            role=MessageRole.USER,
            content=user_message,
            timestamp=datetime.now(),
            message_type=MessageType.TEXT
        )
        self.current_state.conversation.add_message(user_message_obj)

        # Process message through workflow
        new_state = self.workflow.process_message(self.current_state, user_message)
        self.current_state = new_state

        responses: List[Message] = []

        # Add agent's response
        if self.current_state.response:
            response_message = Message(
                id=str(uuid.uuid4()),
                role=MessageRole.ASSISTANT,
                content=self.current_state.response,
                timestamp=datetime.now(),
                message_type=MessageType.TEXT
            )
            self.current_state.conversation.add_message(response_message)
            responses.append(response_message)

        # Add video clip if available
        if self.current_state.video_clip_path:
            video_clip_message = Message(
                id=str(uuid.uuid4()),
                role=MessageRole.ASSISTANT,
                content=f"Here is the video clip from {os.path.basename(self.current_state.video_clip_path)}.",
                timestamp=datetime.now(),
                message_type=MessageType.VIDEO_CLIP,
                video_clip_path=self.current_state.video_clip_path
            )
            self.current_state.conversation.add_message(video_clip_message)
            responses.append(video_clip_message)
            self.current_state.video_clip_path = None  # Reset after sending

        # Add image if available
        if self.current_state.image_path:
            image_message = Message(
                id=str(uuid.uuid4()),
                role=MessageRole.ASSISTANT,
                content=f"Here is the image from {os.path.basename(self.current_state.image_path)}.",
                timestamp=datetime.now(),
                message_type=MessageType.IMAGE,
                image_path=self.current_state.image_path
            )
            self.current_state.conversation.add_message(image_message)
            responses.append(image_message)
            self.current_state.image_path = None  # Reset after sending

        return responses
