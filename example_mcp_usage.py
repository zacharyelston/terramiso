#!/usr/bin/env python3
"""
Example usage of Ragie MCP Server
Demonstrates how to interact with the MCP server programmatically
"""

import json
import subprocess
import sys

def send_mcp_request(method, params):
    """Send a request to the MCP server"""
    request = {
        "jsonrpc": "2.0",
        "method": method,
        "params": params,
        "id": 1
    }
    
    try:
        result = subprocess.run(
            ["python3", "mcp_ragie_server.py"],
            input=json.dumps(request),
            capture_output=True,
            text=True,
            timeout=60
        )
        
        if result.returncode == 0:
            return json.loads(result.stdout)
        else:
            print(f"Error: {result.stderr}", file=sys.stderr)
            return None
    except Exception as e:
        print(f"Exception: {e}", file=sys.stderr)
        return None

def example_list_tools():
    """Example: List available tools"""
    print("Example 1: List Available Tools")
    print("-" * 50)
    
    response = send_mcp_request("tools/list", {})
    if response:
        print(json.dumps(response, indent=2))
    print()

def example_upload_document():
    """Example: Upload a document"""
    print("Example 2: Upload Document")
    print("-" * 50)
    
    # Upload the README file
    response = send_mcp_request("tools/call", {
        "name": "ragie_upload_document",
        "arguments": {
            "file_path": "./README.md",
            "name": "Terramiso README",
            "partition": "examples",
            "metadata": {
                "type": "documentation",
                "project": "terramiso"
            },
            "mode": "fast"
        }
    })
    
    if response:
        print("Upload successful!")
        print(json.dumps(response, indent=2))
    print()

def example_retrieve():
    """Example: Retrieve relevant chunks"""
    print("Example 3: Retrieve Relevant Information")
    print("-" * 50)
    
    response = send_mcp_request("tools/call", {
        "name": "ragie_retrieve",
        "arguments": {
            "query": "What is this project about?",
            "top_k": 5,
            "rerank": True,
            "partition": "examples"
        }
    })
    
    if response:
        print("Retrieval results:")
        print(json.dumps(response, indent=2))
    print()

def example_list_documents():
    """Example: List documents"""
    print("Example 4: List Documents")
    print("-" * 50)
    
    response = send_mcp_request("tools/call", {
        "name": "ragie_list_documents",
        "arguments": {
            "partition": "examples",
            "limit": 10
        }
    })
    
    if response:
        print("Documents:")
        print(json.dumps(response, indent=2))
    print()

def example_delete_document(document_id):
    """Example: Delete a document"""
    print("Example 5: Delete Document")
    print("-" * 50)
    
    response = send_mcp_request("tools/call", {
        "name": "ragie_delete_document",
        "arguments": {
            "document_id": document_id
        }
    })
    
    if response:
        print("Delete result:")
        print(json.dumps(response, indent=2))
    print()

def main():
    """Run all examples"""
    print("=" * 50)
    print("Ragie MCP Server - Usage Examples")
    print("=" * 50)
    print()
    
    # Example 1: List tools
    example_list_tools()
    
    # Example 2: Upload document (uncomment to test)
    # example_upload_document()
    
    # Example 3: Retrieve information (uncomment to test)
    # example_retrieve()
    
    # Example 4: List documents (uncomment to test)
    # example_list_documents()
    
    # Example 5: Delete document (uncomment and provide ID to test)
    # example_delete_document("your-document-id-here")
    
    print("=" * 50)
    print("Examples complete!")
    print()
    print("To run the other examples:")
    print("1. Uncomment the example functions in main()")
    print("2. Make sure you have documents uploaded for retrieval")
    print("3. Use actual document IDs for deletion")
    print()
    print("For interactive use, configure your MCP client")
    print("See MCP_RAGIE_SETUP.md for details")

if __name__ == "__main__":
    main()
