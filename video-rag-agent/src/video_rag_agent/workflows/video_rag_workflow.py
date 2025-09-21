"""Simple Video RAG workflow with proper MCP client."""

import os
from datetime import datetime
from typing import Dict, Any, Optional, List
from loguru import logger
from langchain_anthropic import ChatAnthropic
from langgraph.graph import StateGraph, END
from langgraph.graph.message import add_messages
from langchain_core.messages import HumanMessage, AIMessage

from ..models.conversation import Conversation, Message, MessageRole, MessageType, AgentState
from ..utils.mcp_client import MCPClient
from ..config import get_settings

settings = get_settings()


class VideoRAGWorkflow:
    """Simple workflow for Video RAG operations."""
    
    def __init__(self, mcp_client: MCPClient, anthropic_api_key: str):
        self.mcp_client = mcp_client
        self.llm = ChatAnthropic(
            model="claude-3-5-sonnet-20241022",
            temperature=0,
            anthropic_api_key=anthropic_api_key
        )
        self.workflow = self._build_workflow()
    
    def _build_workflow(self):
        """Build the LangGraph workflow."""
        workflow = StateGraph(AgentState)
        
        # Add nodes
        workflow.add_node("analyze_input", self._analyze_input)
        workflow.add_node("process_video", self._process_video)
        workflow.add_node("ask_question", self._ask_question)
        workflow.add_node("search_video", self._search_video)
        workflow.add_node("generate_response", self._generate_response)
        workflow.add_node("handle_error", self._handle_error)
        
        # Set entry point
        workflow.set_entry_point("analyze_input")
        
        # Add conditional edges
        workflow.add_conditional_edges(
            "analyze_input",
            self._route_input,
            {
                "process_video": "process_video",
                "ask_question": "ask_question", 
                "search_video": "search_video",
                "general_chat": "generate_response",
                "error": "handle_error"
            }
        )
        
        # Add edges
        workflow.add_edge("process_video", "generate_response")
        workflow.add_edge("ask_question", "generate_response")
        workflow.add_edge("search_video", "generate_response")
        workflow.add_edge("handle_error", "generate_response")
        
        return workflow.compile()
    
    def _analyze_input(self, state: AgentState):
        """Analyze user input to determine the appropriate action."""
        # Get the user message from the last message in conversation
        user_message = ""
        if state.conversation and state.conversation.messages:
            last_message = state.conversation.messages[-1]
            if last_message.role == MessageRole.USER:
                user_message = last_message.content
        
        logger.info(f"🔍 Analyzing user message: '{user_message}'")
        user_message_lower = user_message.lower()
        
        # Check for video processing keywords
        if any(keyword in user_message_lower for keyword in ["process", "upload", "ingest", "add video"]):
            logger.info("📹 Routing to process_video")
            return {"last_action": "process_video"}
        
        # Check for question keywords - more comprehensive
        elif any(keyword in user_message_lower for keyword in [
            "where", "what", "talks", "discuss", "tell me about", "explain", 
            "describe", "analyze", "summarize", "content", "happening", "about"
        ]):
            logger.info("❓ Routing to ask_question")
            return {"last_action": "ask_question"}
        
        # Check for video clip search keywords - more comprehensive
        elif any(keyword in user_message_lower for keyword in [
            "show me", "find clip", "get clip", "extract video", "show the video", 
            "play video", "display video", "video clip", "clip from", "seconds", 
            "minute", "time", "from", "to", "between", "duration"
        ]):
            logger.info("🎬 Routing to search_video")
            return {"last_action": "search_video"}
        
        # Default to general chat
        else:
            logger.info("💬 Routing to general_chat")
            return {"last_action": "general_chat"}
    
    def _process_video(self, state: AgentState):
        """Process a video file."""
        video_path = state.current_video_path
        if not video_path:
            logger.error("❌ No video path provided for processing.")
            return {"error_count": state.error_count + 1}
        
        try:
            logger.info(f"🔄 Processing video: {video_path}")
            success = self.mcp_client.process_video(video_path)
            if success:
                logger.info("✅ Video processed successfully")
                return {"error_count": 0}
            else:
                logger.error("❌ Video processing failed")
                return {"error_count": state.error_count + 1}
        except Exception as e:
            logger.error(f"❌ Error processing video: {e}")
            return {"error_count": state.error_count + 1}
    
    def _ask_question(self, state: AgentState):
        """Ask a question about the video."""
        video_path = state.current_video_path
        if not video_path or not os.path.exists(video_path):
            logger.warning(f"⚠️ Video file not found for asking question: {video_path}")
            return {"error_count": state.error_count + 1}
        
        try:
            # Get the user message from the last message
            user_message = ""
            if state.conversation and state.conversation.messages:
                last_message = state.conversation.messages[-1]
                if last_message.role == MessageRole.USER:
                    user_message = last_message.content
            
            logger.info(f"❓ Asking question: {user_message}")
            answer = self.mcp_client.ask_question_about_video(video_path, user_message)
            if answer:
                logger.info("✅ Question answered successfully")
                return {"error_count": 0}
            else:
                logger.warning("⚠️ No answer found for question")
                return {"error_count": state.error_count + 1}
        except Exception as e:
            logger.error(f"❌ Error asking question about video: {e}")
            return {"error_count": state.error_count + 1}
    
    def _search_video(self, state: AgentState):
        """Search for video clips based on user query."""
        video_path = state.current_video_path
        if not video_path or not os.path.exists(video_path):
            logger.warning(f"⚠️ Video file not found for video search: {video_path}")
            return {"error_count": state.error_count + 1}
        
        try:
            # Get the user message from the last message
            user_message = ""
            if state.conversation and state.conversation.messages:
                last_message = state.conversation.messages[-1]
                if last_message.role == MessageRole.USER:
                    user_message = last_message.content
            
            logger.info(f"🎬 Searching for video clip: {user_message}")
            clip_path = self.mcp_client.get_video_clip_from_query(video_path, user_message)
            if clip_path:
                logger.info(f"✅ Video clip found: {clip_path}")
                return {"error_count": 0, "video_clip_path": clip_path}
            else:
                logger.warning("⚠️ No video clip found")
                return {"error_count": state.error_count + 1}
        except Exception as e:
            logger.error(f"❌ Error searching for video clip: {e}")
            return {"error_count": state.error_count + 1}
    
    def _generate_response(self, state: AgentState):
        """Generate a response using the LLM."""
        try:
            # Determine what action was taken
            action = state.last_action
            
            # Get the user message from the last message
            user_message = ""
            if state.conversation and state.conversation.messages:
                last_message = state.conversation.messages[-1]
                if last_message.role == MessageRole.USER:
                    user_message = last_message.content
            
            logger.info(f"�� Generating response for action: {action}")
            
            if action == "process_video":
                if state.error_count == 0:
                    response = f"✅ Video '{os.path.basename(state.current_video_path)}' processed successfully and is ready for questions!"
                else:
                    response = f"❌ Failed to process video: {os.path.basename(state.current_video_path)}"
            
            elif action == "ask_question":
                if state.error_count == 0:
                    try:
                        answer = self.mcp_client.ask_question_about_video(state.current_video_path, user_message)
                        response = answer or "I couldn't find a specific answer to your question in the video. Can you rephrase or ask something else?"
                    except Exception as e:
                        response = f"An error occurred while trying to answer your question: {e}"
                else:
                    response = "I couldn't find a specific answer to your question in the video. Can you rephrase or ask something else?"
            
            elif action == "search_video":
                if state.error_count == 0:
                    # Check if we have a video clip path
                    if hasattr(state, 'video_clip_path') and state.video_clip_path:
                        if os.path.exists(state.video_clip_path):
                            response = f"�� Found a relevant video clip for your query: '{user_message}'. The video is displayed below."
                        else:
                            response = f"I found a reference to a video clip for '{user_message}', but the file is not accessible. Here's the full video instead."
                            # Use the original video as fallback
                            state.video_clip_path = state.current_video_path
                    else:
                        response = f"I couldn't find a specific video clip for '{user_message}'. The video search system is currently experiencing technical difficulties. Here's the full video instead."
                        # Use the original video as fallback
                        state.video_clip_path = state.current_video_path
                else:
                    response = f"I couldn't find a specific video clip for '{user_message}'. The video search system is currently experiencing technical difficulties. Here's the full video instead."
                    # Use the original video as fallback
                    state.video_clip_path = state.current_video_path
            
            else:  # general_chat
                # Generate a general response
                messages = [HumanMessage(content=user_message)]
                response = self.llm.invoke(messages)
                response = response.content
            
            return {"error_count": 0, "response": response}
            
        except Exception as e:
            logger.error(f"❌ Error in generate_response: {e}")
            return {"error_count": state.error_count + 1, "response": f"An error occurred: {e}"}
    
    def _handle_error(self, state: AgentState):
        """Handle errors in the workflow."""
        return {"error_count": state.error_count + 1, "response": "An error occurred while processing your request. Please try again."}
    
    def _route_input(self, state: AgentState):
        """Route input to the appropriate node."""
        return state.last_action or "general_chat"
    
    def process_message(self, state: AgentState) -> AgentState:
        """Process a user message through the workflow."""
        try:
            # Run the workflow
            result_dict = self.workflow.invoke(state)
            
            # Convert dict result back to AgentState if needed
            if isinstance(result_dict, dict):
                logger.warning("LangGraph returned dict, converting to AgentState")
                # Create a new AgentState with the updated fields
                new_state = state.copy()
                for key, value in result_dict.items():
                    if hasattr(new_state, key):
                        setattr(new_state, key, value)
                return new_state
            
            return result_dict
            
        except Exception as e:
            logger.error(f"❌ Error during workflow execution: {e}")
            # Return a new state with error information
            error_state = state.copy()
            error_state.error_count = state.error_count + 1
            error_state.response = f"An unexpected error occurred during processing: {e}"
            return error_state
