# Video RAG Agent Setup Guide

## Quick Start

### 1. Prerequisites

- Python 3.12+
- Anthropic API key
- MCP server running (from video-mcp)

### 2. Installation

```bash
# Install dependencies
pip install -e .

# Or install from requirements.txt
pip install -r requirements.txt
```

### 3. Configuration

```bash
# Copy environment template
cp .env.example .env

# Edit .env with your API keys
nano .env
```

Required environment variables:
```env
ANTHROPIC_API_KEY=your_anthropic_api_key_here
MCP_SERVER_URL=http://localhost:9090
```

### 4. Start MCP Server

From the video-mcp directory:
```bash
cd ../video-mcp
python -m video_mcp.server --port 9090
```

### 5. Run the Application

```bash
# Option 1: Use the startup script
./start_app.sh

# Option 2: Run directly
streamlit run ui/app.py

# Option 3: Use CLI
video-rag-agent run-ui
```

## Testing the Setup

```bash
# Run the test script
python test_setup.py

# Run basic usage example
python examples/basic_usage.py
```

## Troubleshooting

### Common Issues

1. **Import Errors**: Make sure you're in the correct directory and have installed dependencies
2. **MCP Server Connection**: Ensure the MCP server is running on port 9090
3. **API Key Issues**: Check that your Anthropic API key is correctly set in .env
4. **Video Processing**: Make sure you have sufficient disk space for video processing

### Logs

Check the console output for detailed error messages. The application uses loguru for logging.

## Development

### Project Structure

```
video-rag-agent/
├── src/video_rag_agent/     # Core agent code
├── ui/                      # Streamlit interface
├── examples/                # Usage examples
├── shared_media/            # Video storage
└── tests/                   # Test files
```

### Adding Features

1. **New Tools**: Add to `src/video_rag_agent/utils/mcp_client.py`
2. **UI Components**: Add to `ui/components/`
3. **Workflow Changes**: Modify `src/video_rag_agent/workflows/`

## Support

For issues:
1. Check the logs
2. Verify configuration
3. Test with the provided examples
4. Create an issue on GitHub
