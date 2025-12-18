#!/usr/bin/env python3
"""
Test script for Ragie MCP Server
"""

import json
import subprocess
import sys

def test_mcp_server():
    """Test the Ragie MCP server"""
    
    print("Testing Ragie MCP Server...")
    print("-" * 50)
    
    # Test 1: List tools
    print("\n1. Testing list_tools...")
    request = {
        "jsonrpc": "2.0",
        "method": "tools/list",
        "params": {},
        "id": 1
    }
    
    try:
        result = subprocess.run(
            ["python3", "mcp_ragie_server.py"],
            input=json.dumps(request),
            capture_output=True,
            text=True,
            timeout=10
        )
        
        if result.returncode == 0:
            print("✓ Server started successfully")
            print(f"Response: {result.stdout[:200]}...")
        else:
            print(f"✗ Server failed: {result.stderr}")
            return False
    except subprocess.TimeoutExpired:
        print("✗ Server timeout")
        return False
    except Exception as e:
        print(f"✗ Error: {e}")
        return False
    
    # Test 2: Test retrieval (if you have documents)
    print("\n2. Testing ragie_retrieve...")
    request = {
        "jsonrpc": "2.0",
        "method": "tools/call",
        "params": {
            "name": "ragie_retrieve",
            "arguments": {
                "query": "test query",
                "top_k": 3
            }
        },
        "id": 2
    }
    
    try:
        result = subprocess.run(
            ["python3", "mcp_ragie_server.py"],
            input=json.dumps(request),
            capture_output=True,
            text=True,
            timeout=30
        )
        
        if result.returncode == 0:
            print("✓ Retrieval test completed")
            response = json.loads(result.stdout)
            print(f"Response: {json.dumps(response, indent=2)[:300]}...")
        else:
            print(f"✗ Retrieval failed: {result.stderr}")
    except Exception as e:
        print(f"⚠ Retrieval test error (may be expected if no documents): {e}")
    
    print("\n" + "-" * 50)
    print("Testing complete!")
    print("\nTo use the MCP server:")
    print("1. Install dependencies: pip install mcp>=0.9.0")
    print("2. Configure your MCP client with mcp_ragie_config.json")
    print("3. Start using Ragie tools through your AI assistant")
    
    return True

if __name__ == "__main__":
    success = test_mcp_server()
    sys.exit(0 if success else 1)
