#!/bin/bash

# Video RAG Agent Startup Script

echo "🎬 Starting Video RAG Agent..."

# Check if .env file exists
if [ ! -f .env ]; then
    echo "⚠️  .env file not found. Creating from template..."
    cp .env.example .env
    echo "📝 Please edit .env file with your API keys before running again."
    exit 1
fi

# Create shared media directory
mkdir -p shared_media

# Check if MCP server is running
echo "🔍 Checking MCP server status..."
if ! curl -s http://localhost:9090/mcp > /dev/null 2>&1; then
    echo "⚠️  MCP server not running. Please start it first:"
    echo "   cd ../video-mcp"
    echo "   python -m video_mcp.server --port 9090"
    echo ""
    echo "🚀 Starting Streamlit app anyway..."
else
    echo "✅ MCP server is running"
fi

# Start Streamlit app
echo "🚀 Starting Streamlit app..."
streamlit run ui/app.py --server.port 8501 --server.address 0.0.0.0
