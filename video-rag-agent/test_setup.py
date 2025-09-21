#!/usr/bin/env python3
"""Test script to verify the Video RAG Agent setup."""

import sys
import os
from pathlib import Path

# Add src to path
src_dir = Path(__file__).parent / "src"
sys.path.insert(0, str(src_dir))

def test_imports():
    """Test that all modules can be imported."""
    try:
        from video_rag_agent.config import get_settings
        from video_rag_agent.models.conversation import Message, MessageRole, MessageType
        from video_rag_agent.agents.video_rag_agent import VideoRAGAgent
        from video_rag_agent.workflows.video_rag_workflow import VideoRAGWorkflow
        from video_rag_agent.utils.mcp_client import MCPClient
        print("✅ All imports successful")
        return True
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False

def test_config():
    """Test configuration loading."""
    try:
        from video_rag_agent.config import get_settings
        settings = get_settings()
        print(f"✅ Configuration loaded: {settings.ANTHROPIC_API_KEY[:10]}..." if settings.ANTHROPIC_API_KEY else "⚠️  No API key found")
        return True
    except Exception as e:
        print(f"❌ Configuration error: {e}")
        return False

def test_models():
    """Test data models."""
    try:
        from video_rag_agent.models.conversation import Message, MessageRole, MessageType
        from datetime import datetime
        
        message = Message(
            id="test_1",
            role=MessageRole.USER,
            content="Test message",
            message_type=MessageType.TEXT,
            timestamp=datetime.now()
        )
        print(f"✅ Model test successful: {message.role.value}")
        return True
    except Exception as e:
        print(f"❌ Model error: {e}")
        return False

def main():
    """Run all tests."""
    print("🧪 Testing Video RAG Agent setup...")
    print("=" * 50)
    
    tests = [
        ("Import Test", test_imports),
        ("Configuration Test", test_config),
        ("Model Test", test_models),
    ]
    
    results = []
    for test_name, test_func in tests:
        print(f"\n🔍 Running {test_name}...")
        result = test_func()
        results.append(result)
    
    print("\n" + "=" * 50)
    print("📊 Test Results:")
    
    passed = sum(results)
    total = len(results)
    
    for i, (test_name, _) in enumerate(tests):
        status = "✅ PASS" if results[i] else "❌ FAIL"
        print(f"  {test_name}: {status}")
    
    print(f"\n🎯 Overall: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! Setup is ready.")
        return 0
    else:
        print("⚠️  Some tests failed. Please check the errors above.")
        return 1

if __name__ == "__main__":
    sys.exit(main())
