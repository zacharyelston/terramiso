# Ragie MCP Server Setup

This document explains how to use the Ragie MCP (Model Context Protocol) server for document upload and intelligent retrieval.

## Overview

The Ragie MCP server provides a standardized interface to Ragie.io's RAG-as-a-Service platform, allowing you to:
- Upload documents for indexing
- Retrieve relevant chunks using natural language queries
- List and manage documents
- Delete documents

## Prerequisites

1. **Ragie API Key**: Already configured in `.env` file
2. **Python Dependencies**: Install MCP SDK

```bash
pip install mcp>=0.9.0
# or
uv pip install mcp>=0.9.0
```

## Configuration

### Environment Variables

The server reads the `RAGIE_API_KEY` from your `.env` file automatically using python-dotenv.

Your current API key: `tnt_4kgAlyN24ho_7yLcoDoRV9je2d0WMwPYJUxhyghhu0NBCZZRBgvgYcV`

### MCP Configuration File

The `mcp_ragie_config.json` file contains the MCP server configuration:

```json
{
  "mcpServers": {
    "ragie": {
      "command": "python3",
      "args": [
        "/Users/zacelston/code/terramiso/mcp_ragie_server.py"
      ],
      "env": {
        "RAGIE_API_KEY": "tnt_4kgAlyN24ho_7yLcoDoRV9je2d0WMwPYJUxhyghhu0NBCZZRBgvgYcV"
      },
      "description": "Ragie.io RAG-as-a-Service MCP server"
    }
  }
}
```

## Running the Server

### Standalone Mode

```bash
python3 mcp_ragie_server.py
```

The server will start and listen for MCP protocol messages on stdin/stdout.

### Integration with MCP Clients

To use this server with an MCP-compatible client (like Claude Desktop or other AI assistants):

1. Add the configuration to your MCP client's config file
2. The client will automatically start the server when needed
3. You can then use the Ragie tools through the client

## Available Tools

### 1. ragie_upload_document

Upload a document to Ragie for indexing.

**Parameters:**
- `file_path` (required): Path to the file to upload
- `name` (optional): Name for the document
- `partition` (optional): Partition for data isolation
- `metadata` (optional): Key-value pairs for metadata
- `mode` (optional): Processing mode - "fast" or "hi_res" (default: "fast")

**Example:**
```json
{
  "file_path": "/path/to/document.pdf",
  "name": "My Document",
  "partition": "project-alpha",
  "metadata": {
    "author": "John Doe",
    "category": "technical"
  },
  "mode": "hi_res"
}
```

### 2. ragie_retrieve

Retrieve relevant chunks using natural language query.

**Parameters:**
- `query` (required): Natural language query
- `top_k` (optional): Number of results (default: 8)
- `rerank` (optional): Enable intelligent reranking (default: true)
- `recency_bias` (optional): Prioritize recent documents (default: false)
- `partition` (optional): Search within specific partition
- `filter` (optional): Filter criteria object

**Example:**
```json
{
  "query": "What are the deployment steps for Azure Container Apps?",
  "top_k": 10,
  "rerank": true,
  "recency_bias": true,
  "partition": "project-alpha"
}
```

### 3. ragie_list_documents

List all documents in Ragie.

**Parameters:**
- `partition` (optional): Filter by partition
- `limit` (optional): Maximum documents to return (default: 100)

**Example:**
```json
{
  "partition": "project-alpha",
  "limit": 50
}
```

### 4. ragie_delete_document

Delete a document by ID.

**Parameters:**
- `document_id` (required): ID of the document to delete

**Example:**
```json
{
  "document_id": "doc_abc123xyz"
}
```

## Testing the Server

You can test the server using the MCP inspector or by sending JSON-RPC messages directly.

### Test Upload

```bash
echo '{"jsonrpc":"2.0","method":"tools/call","params":{"name":"ragie_upload_document","arguments":{"file_path":"./README.md"}},"id":1}' | python3 mcp_ragie_server.py
```

### Test Retrieval

```bash
echo '{"jsonrpc":"2.0","method":"tools/call","params":{"name":"ragie_retrieve","arguments":{"query":"How do I set up the project?"}},"id":1}' | python3 mcp_ragie_server.py
```

## Architecture

The MCP server acts as a bridge between MCP clients and the Ragie API:

```
MCP Client (Claude, etc.)
    ↓
MCP Protocol (JSON-RPC over stdio)
    ↓
mcp_ragie_server.py
    ↓
Ragie REST API (https://api.ragie.ai)
```

## Features

- **Multimodal Support**: PDF, DOCX, images, and more
- **Automatic Chunking**: Intelligent document segmentation
- **Reranking**: Improved relevance scoring
- **Partitions**: Data isolation for multi-tenant scenarios
- **Metadata**: Rich document metadata support
- **Recency Bias**: Time-sensitive query support

## Troubleshooting

### API Key Issues

If you get authentication errors:
1. Check that `.env` file exists and contains `RAGIE_API_KEY`
2. Verify the API key is valid at https://ragie.ai
3. Ensure python-dotenv is installed

### Connection Issues

If the server can't connect to Ragie:
1. Check internet connectivity
2. Verify Ragie API is accessible: `curl https://api.ragie.ai`
3. Check for firewall/proxy issues

### File Upload Issues

If document upload fails:
1. Verify file exists and is readable
2. Check file format is supported
3. Ensure file size is within limits
4. Try "fast" mode instead of "hi_res" for large files

## Integration with Existing Ragie Provider

This MCP server complements the existing gRPC-based Ragie provider in `versions/minimal/providers/ragie/`. The key differences:

- **MCP Server**: Standard protocol for AI assistants, stdio-based
- **gRPC Provider**: Custom AICL provider, network-based

Both use the same Ragie API and can coexist in the project.

## Next Steps

1. Install dependencies: `pip install mcp>=0.9.0`
2. Test the server with a simple document upload
3. Integrate with your MCP client
4. Upload your codebase documentation for RAG queries
5. Use retrieval in your AI workflows

## Resources

- [Ragie API Documentation](https://docs.ragie.ai)
- [MCP Protocol Specification](https://modelcontextprotocol.io)
- [Ragie Dashboard](https://ragie.ai/dashboard)
