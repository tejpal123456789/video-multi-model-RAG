# 🎬 Video RAG System - Multi-Model Retrieval Augmented Generation

A comprehensive Video Retrieval Augmented Generation (RAG) system that enables AI-powered conversations with video content. This project combines **PixelTable** for video processing, **FastMCP** for microservice communication, **LangGraph** for agentic workflows, and **Streamlit** for user interaction.

## 📋 Table of Contents

- [🏗️ Architecture Overview](#️-architecture-overview)
- [🔧 Technology Stack](#-technology-stack)
- [📁 Project Structure](#-project-structure)
- [🚀 Quick Start](#-quick-start)
- [📖 Detailed Components](#-detailed-components)
- [🔄 Workflow](#-workflow)
- [⚙️ Configuration](#️-configuration)
- [🎯 Usage Examples](#-usage-examples)
- [🛠️ Development](#️-development)
- [📚 API Reference](#-api-reference)
- [🐛 Troubleshooting](#-troubleshooting)

## 🏗️ Architecture Overview

```mermaid
graph TB
    subgraph "User Interface"
        UI[Streamlit Web App]
    end
    
    subgraph "Agent Layer"
        AGENT[Video RAG Agent]
        WORKFLOW[LangGraph Workflow]
        LLM[Claude 3.5 Sonnet]
    end
    
    subgraph "MCP Communication"
        MCP_CLIENT[MCP Client]
        MCP_SERVER[FastMCP Server]
    end
    
    subgraph "Video Processing"
        PIXELTABLE[PixelTable]
        VIDEO_PROC[Video Processor]
        SEARCH_ENGINE[Video Search Engine]
    end
    
    subgraph "External Services"
        OPIK[Opik - Prompt Management]
        ANTHROPIC[Anthropic API]
    end
    
    UI --> AGENT
    AGENT --> WORKFLOW
    WORKFLOW --> LLM
    AGENT --> MCP_CLIENT
    MCP_CLIENT --> MCP_SERVER
    MCP_SERVER --> VIDEO_PROC
    VIDEO_PROC --> PIXELTABLE
    VIDEO_PROC --> SEARCH_ENGINE
    MCP_SERVER --> OPIK
    LLM --> ANTHROPIC
```

## 🔧 Technology Stack

### Core Technologies
- **Python 3.12+** - Main programming language
- **PixelTable 0.4.1** - Video data ingestion and vector search
- **FastMCP 2.5.2** - Model Context Protocol implementation
- **LangGraph 0.2.0** - Agentic workflow orchestration
- **Streamlit 1.39.0** - Web user interface

### AI/ML Models
- **Claude 3.5 Sonnet** - Primary LLM for conversation and reasoning
- **Sentence Transformers** - Text embeddings for semantic search
- **OpenAI API** - Embedding generation (via PixelTable)
- **MoviePy** - Video processing and manipulation

### Infrastructure
- **Opik 1.7.36** - Prompt version management
- **Anthropic API** - LLM inference
- **Pydantic** - Data validation and settings
- **Loguru** - Structured logging

## 📁 Project Structure

```
Multi_Model_RAG__Chat_with_video__/
├── video-mcp/                          # MCP Server (Video Processing)
│   ├── src/video_mcp/
│   │   ├── server.py                   # FastMCP server setup
│   │   ├── tools.py                    # MCP tools (process_video, search, etc.)
│   │   ├── resources.py                # MCP resources (list_tables)
│   │   ├── prompts.py                  # System prompts from Opik
│   │   ├── config.py                   # Configuration management
│   │   └── video/                      # Video processing modules
│   │       ├── ingestion/              # Video ingestion pipeline
│   │       └── video_search_engine.py  # Semantic search engine
│   ├── pyproject.toml                  # MCP server dependencies
│   └── .records/                       # PixelTable data storage
│
├── video-rag-agent/                    # Agentic Workflow System
│   ├── src/video_rag_agent/
│   │   ├── agents/                     # Agent implementations
│   │   │   └── video_rag_agent.py      # Main Video RAG Agent
│   │   ├── workflows/                  # LangGraph workflows
│   │   │   └── video_rag_workflow.py   # Video RAG workflow
│   │   ├── models/                     # Data models
│   │   │   └── conversation.py         # Conversation and state models
│   │   ├── utils/                      # Utility functions
│   │   │   └── mcp_client.py           # MCP client implementation
│   │   └── config.py                   # Agent configuration
│   ├── ui/                             # Streamlit user interface
│   │   ├── app.py                      # Main Streamlit app
│   │   ├── components/                 # UI components
│   │   └── utils/                      # UI utilities
│   ├── pyproject.toml                  # Agent dependencies
│   ├── start_app.sh                    # Application launcher
│   └── shared_media/                   # Shared video files
│
└── data/                               # Shared data directory
```

## 🚀 Quick Start

### Prerequisites
- Python 3.12+
- Anthropic API key
- OpenAI API key (for embeddings)

### 1. Clone and Setup

```bash
# Clone the repository
git clone <your-repo-url>
cd Multi_Model_RAG__Chat_with_video__

# Setup MCP Server
cd video-mcp
python -m venv venv_video_mcp
source venv_video_mcp/bin/activate  # On Windows: venv_video_mcp\Scripts\activate
pip install -e .

# Setup Agent System
cd ../video-rag-agent
python -m venv venv_agent
source venv_agent/bin/activate  # On Windows: venv_agent\Scripts\activate
pip install -e .
```

### 2. Environment Configuration

Create `.env` files in both directories:

**video-mcp/.env:**
```env
ANTHROPIC_API_KEY=your_anthropic_api_key_here
OPENAI_API_KEY=your_openai_api_key_here
OPIK_API_KEY=your_opik_api_key_here
```

**video-rag-agent/.env:**
```env
ANTHROPIC_API_KEY=your_anthropic_api_key_here
MCP_SERVER_URL=http://localhost:9090
```

### 3. Start the System

```bash
# Terminal 1: Start MCP Server
cd video-mcp
source venv_video_mcp/bin/activate
python -m video_mcp.server --port 9090

# Terminal 2: Start Agent System
cd video-rag-agent
source venv_agent/bin/activate
./start_app.sh
```

### 4. Access the Application

Open your browser and navigate to `http://localhost:8501` to access the Streamlit interface.

## 📖 Detailed Components

### 1. MCP Server (video-mcp)

The MCP server provides video processing capabilities through the Model Context Protocol.

#### Key Tools:
- **`process_video`** - Ingests and indexes video files using PixelTable
- **`get_video_clip_from_user_query`** - Extracts relevant video clips based on text queries
- **`get_video_clip_from_image`** - Finds video clips similar to provided images
- **`ask_question_about_video`** - Answers questions about video content

#### Key Resources:
- **`list_tables`** - Lists all available video indexes

#### Key Prompts:
- **`general_system_prompt`** - General conversation prompt
- **`routing_system_prompt`** - Tool routing logic
- **`tool_use_system_prompt`** - Tool usage instructions

### 2. Video RAG Agent (video-rag-agent)

The agent system orchestrates the entire workflow using LangGraph.

#### Components:

**VideoRAGAgent:**
- Manages conversation state
- Coordinates between UI and workflow
- Handles video uploads and processing

**VideoRAGWorkflow:**
- LangGraph-based workflow engine
- Routes user intents to appropriate tools
- Manages conversation flow

**MCPClient:**
- Communicates with the MCP server
- Handles direct function calls to video processing tools
- Manages session state

### 3. User Interface (Streamlit)

Modern web interface for interacting with the Video RAG system.

#### Features:
- Video upload and processing
- Real-time conversation with video content
- Video clip display and playback
- Conversation history management
- System status monitoring

## 🔄 Workflow

### 1. Video Processing Workflow

```mermaid
sequenceDiagram
    participant U as User
    participant UI as Streamlit UI
    participant A as Video RAG Agent
    participant W as LangGraph Workflow
    participant M as MCP Client
    participant S as MCP Server
    participant P as PixelTable

    U->>UI: Upload Video
    UI->>A: Process Video Request
    A->>W: Route to process_video
    W->>M: Call process_video tool
    M->>S: Execute process_video
    S->>P: Ingest and index video
    P-->>S: Indexing complete
    S-->>M: Processing result
    M-->>W: Success response
    W-->>A: Video ready
    A-->>UI: Processing complete
    UI-->>U: Video ready for questions
```

### 2. Question Answering Workflow

```mermaid
sequenceDiagram
    participant U as User
    participant UI as Streamlit UI
    participant A as Video RAG Agent
    participant W as LangGraph Workflow
    participant M as MCP Client
    participant S as MCP Server
    participant P as PixelTable
    participant L as Claude LLM

    U->>UI: Ask question about video
    UI->>A: Process question
    A->>W: Route to ask_question
    W->>M: Call ask_question_about_video
    M->>S: Execute question tool
    S->>P: Search video content
    P-->>S: Relevant segments
    S->>L: Generate answer
    L-->>S: Answer text
    S-->>M: Answer result
    M-->>W: Response
    W-->>A: Answer ready
    A-->>UI: Display answer
    UI-->>U: Show response
```

### 3. Video Clip Search Workflow

```mermaid
sequenceDiagram
    participant U as User
    participant UI as Streamlit UI
    participant A as Video RAG Agent
    participant W as LangGraph Workflow
    participant M as MCP Client
    participant S as MCP Server
    participant P as PixelTable

    U->>UI: Request video clip
    UI->>A: Search for clip
    A->>W: Route to search_video
    W->>M: Call get_video_clip_from_user_query
    M->>S: Execute clip search
    S->>P: Semantic search
    P-->>S: Matching segments
    S->>S: Extract video clip
    S-->>M: Clip path
    M-->>W: Clip result
    W-->>A: Video clip ready
    A-->>UI: Display video clip
    UI-->>U: Play clip
```

## ⚙️ Configuration

### Environment Variables

#### MCP Server Configuration
```env
# API Keys
ANTHROPIC_API_KEY=your_anthropic_api_key
OPENAI_API_KEY=your_openai_api_key
OPIK_API_KEY=your_opik_api_key

# PixelTable Configuration
PIXELTABLE_TIMEOUT=300
OPENAI_API_TIMEOUT=300

# Video Processing
VIDEO_CLIP_SPEECH_SEARCH_TOP_K=5
VIDEO_CLIP_CAPTION_SEARCH_TOP_K=5
```

#### Agent Configuration
```env
# API Keys
ANTHROPIC_API_KEY=your_anthropic_api_key

# MCP Server
MCP_SERVER_URL=http://localhost:9090

# Application
STREAMLIT_PORT=8501
```

### Model Configuration

#### LLM Models
- **Claude 3.5 Sonnet (20241022)** - Primary conversation model
- **GPT-4** - Alternative LLM (configurable)
- **Embedding Models** - OpenAI text-embedding-3-large

#### Video Processing Models
- **Sentence Transformers** - Text similarity search
- **Whisper** - Speech-to-text transcription
- **CLIP** - Image-video similarity

## 🎯 Usage Examples

### 1. Basic Video Processing

```python
# Upload and process a video
from video_rag_agent.agents.video_rag_agent import VideoRAGAgent

agent = VideoRAGAgent()
agent.initialize()

# Upload video
success = agent.upload_video("path/to/your/video.mp4")
if success:
    print("Video processed successfully!")
```

### 2. Ask Questions About Video

```python
# Ask questions about the video content
responses = agent.process_user_message("What is the main topic discussed in this video?")
for response in responses:
    print(f"Assistant: {response.content}")
```

### 3. Extract Video Clips

```python
# Search for specific video segments
responses = agent.process_user_message("Show me the part where they discuss machine learning")
for response in responses:
    if response.message_type == MessageType.VIDEO_CLIP:
        print(f"Video clip: {response.video_clip_path}")
```

### 4. Direct MCP Tool Usage

```python
# Use MCP tools directly
from video_rag_agent.utils.mcp_client import mcp_client

# Process video
success = mcp_client.process_video("video.mp4")

# Ask question
answer = mcp_client.ask_question_about_video("video.mp4", "What is this about?")

# Get video clip
clip_path = mcp_client.get_video_clip_from_query("video.mp4", "machine learning")
```

## 🛠️ Development

### Running in Development Mode

```bash
# MCP Server (with debug logging)
cd video-mcp
source venv_video_mcp/bin/activate
python -m video_mcp.server --port 9090 --log-level DEBUG

# Agent System (with hot reload)
cd video-rag-agent
source venv_agent/bin/activate
streamlit run ui/app.py --server.port 8501 --server.runOnSave true
```

### Testing

```bash
# Test MCP Server
cd video-mcp
python -m pytest tests/

# Test Agent System
cd video-rag-agent
python -m pytest tests/

# Integration test
python test_video_processing.py
```

### Code Quality

```bash
# Format code
ruff format .

# Lint code
ruff check .

# Type checking
mypy src/
```

## 📚 API Reference

### MCP Tools

#### `process_video(video_path: str) -> bool`
Processes a video file and creates searchable indexes.

**Parameters:**
- `video_path` (str): Path to the video file

**Returns:**
- `bool`: True if successful, False otherwise

#### `ask_question_about_video(video_path: str, user_query: str) -> str`
Answers questions about video content.

**Parameters:**
- `video_path` (str): Path to the video file
- `user_query` (str): Question about the video

**Returns:**
- `str`: Answer to the question

#### `get_video_clip_from_user_query(video_path: str, user_query: str) -> str`
Extracts video clips based on text queries.

**Parameters:**
- `video_path` (str): Path to the video file
- `user_query` (str): Description of desired clip

**Returns:**
- `str`: Path to extracted video clip

### Agent API

#### `VideoRAGAgent`
Main agent class for video RAG operations.

**Methods:**
- `initialize()` - Initialize the agent
- `upload_video(video_path: str)` - Process a video file
- `process_user_message(message: str)` - Process user input
- `get_conversation_history()` - Get chat history

## 🐛 Troubleshooting

### Common Issues

#### 1. MCP Server Connection Failed
```
Error: Client failed to connect: Session terminated
```
**Solution:** Ensure the MCP server is running on port 9090 and check firewall settings.

#### 2. Video Processing Timeout
```
Error: TimeoutError during video processing
```
**Solution:** Increase timeout values in environment variables:
```env
PIXELTABLE_TIMEOUT=600
OPENAI_API_TIMEOUT=600
```

#### 3. Import Errors
```
Error: No module named 'video_mcp'
```
**Solution:** Ensure both packages are installed in development mode:
```bash
pip install -e .
```

#### 4. API Key Issues
```
Error: Invalid API key
```
**Solution:** Verify API keys in `.env` files and ensure they have proper permissions.

### Debug Mode

Enable debug logging for detailed troubleshooting:

```bash
# MCP Server
export LOG_LEVEL=DEBUG
python -m video_mcp.server

# Agent System
export STREAMLIT_LOGGER_LEVEL=debug
streamlit run ui/app.py
```

### Performance Optimization

1. **Video Processing:**
   - Use smaller video files for testing
   - Enable GPU acceleration for embeddings
   - Increase batch sizes for processing

2. **Memory Management:**
   - Clear conversation history periodically
   - Use video compression for storage
   - Implement caching for frequent queries

3. **Network Optimization:**
   - Use local MCP server for development
   - Implement connection pooling
   - Enable request compression

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- **Anthropic** for Claude API
- **PixelTable** for video processing capabilities
- **FastMCP** for MCP protocol implementation
- **LangGraph** for agentic workflows
- **Streamlit** for the web interface

---

**Built with ❤️ for the AI community**
