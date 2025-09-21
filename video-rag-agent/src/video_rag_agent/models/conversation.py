"""Conversation data models."""

from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field
from datetime import datetime
from enum import Enum


class MessageRole(str, Enum):
    """Message roles in conversation."""
    USER = "user"
    ASSISTANT = "assistant"
    SYSTEM = "system"


class MessageType(str, Enum):
    """Types of messages."""
    TEXT = "text"
    VIDEO_CLIP = "video_clip"
    IMAGE = "image"
    ERROR = "error"


class Message(BaseModel):
    """A single message in the conversation."""
    id: str = Field(..., description="Unique message ID")
    role: MessageRole = Field(..., description="Role of the message sender")
    content: str = Field(..., description="Text content of the message")
    message_type: MessageType = Field(default=MessageType.TEXT, description="Type of message")
    timestamp: datetime = Field(default_factory=datetime.now, description="Message timestamp")
    metadata: Dict[str, Any] = Field(default_factory=dict, description="Additional message metadata")
    
    # For video clips
    video_clip_path: Optional[str] = Field(None, description="Path to video clip if applicable")
    video_start_time: Optional[float] = Field(None, description="Start time of video clip")
    video_end_time: Optional[float] = Field(None, description="End time of video clip")
    
    # For images
    image_path: Optional[str] = Field(None, description="Path to image if applicable")


class Conversation(BaseModel):
    """A conversation session."""
    id: str = Field(..., description="Unique conversation ID")
    title: str = Field(..., description="Conversation title")
    video_path: Optional[str] = Field(None, description="Path to the video being discussed")
    messages: List[Message] = Field(default_factory=list, description="List of messages")
    created_at: datetime = Field(default_factory=datetime.now, description="Creation timestamp")
    updated_at: datetime = Field(default_factory=datetime.now, description="Last update timestamp")
    
    def add_message(self, message: Message) -> None:
        """Add a message to the conversation."""
        self.messages.append(message)
        self.updated_at = datetime.now()
    
    def get_messages_by_role(self, role: MessageRole) -> List[Message]:
        """Get messages by role."""
        return [msg for msg in self.messages if msg.role == role]


class AgentState(BaseModel):
    """State of the agent during conversation."""
    conversation: Conversation = Field(..., description="Current conversation")
    current_video_path: Optional[str] = Field(None, description="Currently active video")
    available_videos: List[str] = Field(default_factory=list, description="List of available videos")
    system_prompts: Dict[str, str] = Field(default_factory=dict, description="System prompts from Opik")
    error_count: int = Field(default=0, description="Number of consecutive errors")
    last_action: Optional[str] = Field(None, description="Last action performed by agent")
    
    # Additional fields for workflow
    response: Optional[str] = Field(None, description="Generated response")
    video_clip_path: Optional[str] = Field(None, description="Path to found video clip")
    image_path: Optional[str] = Field(None, description="Path to found image")
    
    def reset_error_count(self) -> None:
        """Reset the error count."""
        self.error_count = 0
    
    def increment_error_count(self) -> None:
        """Increment the error count."""
        self.error_count += 1
