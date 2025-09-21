"""MCP client using direct function imports like the reference code."""

import os
import sys
from pathlib import Path
from typing import Dict, Any, Optional, List
from loguru import logger
from ..config import get_settings

settings = get_settings()

# Add the video-mcp src directory to path
video_mcp_path = Path(__file__).parent.parent.parent.parent.parent / "video-mcp" / "src"
if video_mcp_path.exists():
    sys.path.insert(0, str(video_mcp_path))

try:
    from video_mcp.tools import (
        process_video,
        get_video_clip_from_user_query,
        get_video_clip_from_image,
        ask_question_about_video
    )
    from video_mcp.resources import list_tables
    from video_mcp.prompts import (
        general_system_prompt,
        routing_system_prompt,
        tool_use_system_prompt
    )
    MCP_FUNCTIONS_AVAILABLE = True
    logger.info("Successfully imported MCP functions directly")
except ImportError as e:
    logger.warning(f"Could not import video_mcp functions directly: {e}. MCP client will operate in mock mode.")
    MCP_FUNCTIONS_AVAILABLE = False


class MCPClient:
    """MCP client that directly calls MCP functions like the reference code."""
    
    def __init__(self, base_url: str = None):
        self.base_url = base_url or "http://localhost:9090"
        self.initialized = True  # Direct function calls don't need initialization
        logger.info(f"Initialized MCP client with direct function calls")
    
    def initialize(self) -> bool:
        """Initialize the MCP client (always succeeds for direct calls)."""
        self.initialized = True
        logger.info("MCP client initialized successfully (direct function calls)")
        return True
    
    def _ensure_initialized(self) -> bool:
        """Ensure the client is properly initialized."""
        return self.initialized
    
    def list_tools(self) -> List[Dict[str, Any]]:
        """List available tools."""
        if MCP_FUNCTIONS_AVAILABLE:
            return [
                {"name": "process_video", "description": "Process a video file and prepare it for searching."},
                {"name": "get_video_clip_from_user_query", "description": "Get a video clip based on user query."},
                {"name": "get_video_clip_from_image", "description": "Get a video clip based on image similarity."},
                {"name": "ask_question_about_video", "description": "Ask a question about the video content."}
            ]
        return []
    
    def call_tool(self, tool_name: str, arguments: Dict[str, Any]) -> Dict[str, Any]:
        """Call a tool directly."""
        if not MCP_FUNCTIONS_AVAILABLE:
            return {"error": "MCP functions not available"}
        
        try:
            if tool_name == "process_video":
                result = process_video(arguments["video_path"])
                return {"result": result}
            elif tool_name == "get_video_clip_from_user_query":
                result = get_video_clip_from_user_query(arguments["video_path"], arguments["user_query"])
                return {"result": result}
            elif tool_name == "get_video_clip_from_image":
                result = get_video_clip_from_image(arguments["video_path"], arguments["user_image"])
                return {"result": result}
            elif tool_name == "ask_question_about_video":
                result = ask_question_about_video(arguments["video_path"], arguments["user_query"])
                return {"result": result}
            else:
                return {"error": f"Unknown tool: {tool_name}"}
        except Exception as e:
            logger.error(f"Error calling tool {tool_name}: {e}")
            return {"error": str(e)}
    
    def list_resources(self) -> List[Dict[str, Any]]:
        """List available resources."""
        if MCP_FUNCTIONS_AVAILABLE:
            try:
                tables = list_tables()
                return [{"name": "list_tables", "uri": "file:///app/.records/records.json", "tables": tables}]
            except Exception as e:
                logger.error(f"Error listing resources: {e}")
                return []
        return []
    
    def get_prompt(self, prompt_name: str, arguments: Dict[str, Any] = None) -> str:
        """Get a prompt directly."""
        if not MCP_FUNCTIONS_AVAILABLE:
            return f"Default prompt for {prompt_name}"
        
        try:
            if prompt_name == "general_system_prompt":
                return general_system_prompt()
            elif prompt_name == "routing_system_prompt":
                return routing_system_prompt()
            elif prompt_name == "tool_use_system_prompt":
                return tool_use_system_prompt()
            else:
                return f"Default prompt for {prompt_name}"
        except Exception as e:
            logger.error(f"Error getting prompt {prompt_name}: {e}")
            return f"Default prompt for {prompt_name}"
    
    def process_video(self, video_path: str) -> bool:
        """Process a video file using direct function call."""
        try:
            logger.info(f"Calling MCP function 'process_video' with video_path: {video_path}")
            
            if not MCP_FUNCTIONS_AVAILABLE:
                logger.warning("MCP functions not available, using mock response")
                return True
            
            result = process_video(video_path)
            logger.info(f"MCP function result: {result}")
            
            # Handle the case where process_video returns False for existing videos
            if result is False:
                logger.info("Video already exists and is ready for use")
                return True
            elif result is True:
                logger.info("Video processed successfully")
                return True
            else:
                logger.error(f"Video processing failed: {result}")
                return False
                
        except Exception as e:
            logger.error(f"Error processing video: {e}")
            return False
    
    def get_video_clip_from_query(self, video_path: str, user_query: str) -> Optional[str]:
        """Get a video clip based on user query using direct function call."""
        try:
            logger.info(f"Calling MCP function 'get_video_clip_from_user_query' with video_path: {video_path}, user_query: {user_query}")
            
            if not MCP_FUNCTIONS_AVAILABLE:
                logger.warning("MCP functions not available, using full video as fallback")
                return video_path
            
            result = get_video_clip_from_user_query(video_path, user_query)
            logger.info(f"MCP function result: {result}")
            
            if result and isinstance(result, dict) and "clip_path" in result:
                return result["clip_path"]
            else:
                logger.info("Video clip search failed, using full video as fallback")
                return video_path
                
        except Exception as e:
            logger.error(f"Error getting video clip: {e}")
            return video_path
    
    def ask_question_about_video(self, video_path: str, user_query: str) -> Optional[str]:
        """Ask a question about the video using direct function call."""
        try:
            logger.info(f"Calling MCP function 'ask_question_about_video' with video_path: {video_path}, user_query: {user_query}")
            
            if not MCP_FUNCTIONS_AVAILABLE:
                logger.warning("MCP functions not available, using mock response")
                return f"Mock answer for: {user_query}"
            
            result = ask_question_about_video(video_path, user_query)
            logger.info(f"MCP function result: {result}")
            
            if result and isinstance(result, dict) and "answer" in result:
                return result["answer"]
            else:
                logger.warning("Question answering failed")
                return None
                
        except Exception as e:
            logger.error(f"Error asking question: {e}")
            return None
    
    def list_available_videos(self) -> List[str]:
        """List available videos using direct function call."""
        try:
            if not MCP_FUNCTIONS_AVAILABLE:
                logger.warning("MCP functions not available, returning empty list")
                return []
            
            result = list_tables()
            logger.info(f"Available videos: {result}")
            return result if isinstance(result, list) else []
            
        except Exception as e:
            logger.error(f"Error listing available videos: {e}")
            return []
    
    def get_system_prompts(self) -> Dict[str, str]:
        """Get system prompts using direct function calls."""
        try:
            prompts = {}
            
            if MCP_FUNCTIONS_AVAILABLE:
                try:
                    prompts["general_system_prompt"] = general_system_prompt()
                except Exception as e:
                    logger.warning(f"Failed to get general_system_prompt: {e}")
                    prompts["general_system_prompt"] = "You are a helpful assistant for video content."
                
                try:
                    prompts["routing_system_prompt"] = routing_system_prompt()
                except Exception as e:
                    logger.warning(f"Failed to get routing_system_prompt: {e}")
                    prompts["routing_system_prompt"] = "You are a helpful video assistant."
                
                try:
                    prompts["tool_use_system_prompt"] = tool_use_system_prompt()
                except Exception as e:
                    logger.warning(f"Failed to get tool_use_system_prompt: {e}")
                    prompts["tool_use_system_prompt"] = "Use the available tools to help the user."
            else:
                prompts = {
                    "general_system_prompt": "You are a helpful assistant for video content.",
                    "routing_system_prompt": "You are a helpful video assistant.",
                    "tool_use_system_prompt": "Use the available tools to help the user."
                }
            
            return prompts
            
        except Exception as e:
            logger.error(f"Error getting system prompts: {e}")
            return {
                "general_system_prompt": "You are a helpful assistant for video content.",
                "routing_system_prompt": "You are a helpful video assistant.",
                "tool_use_system_prompt": "Use the available tools to help the user."
            }


# Global MCP client instance
mcp_client = MCPClient()
