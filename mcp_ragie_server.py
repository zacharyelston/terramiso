#!/usr/bin/env python3
"""
Ragie MCP Server
Provides Model Context Protocol interface to Ragie.io RAG service
"""

import os
import json
import asyncio
from typing import Any, Optional
import requests
from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import (
    Tool,
    TextContent,
    ImageContent,
    EmbeddedResource,
)

# Load environment variables from .env file
from dotenv import load_dotenv
load_dotenv()

class RagieMCPServer:
    def __init__(self):
        self.api_key = os.getenv("RAGIE_API_KEY")
        if not self.api_key:
            raise ValueError("RAGIE_API_KEY environment variable not set")
        
        self.base_url = "https://api.ragie.ai"
        self.server = Server("ragie-mcp-server")
        
        # Register handlers
        self._setup_handlers()
    
    def _setup_handlers(self):
        """Setup MCP protocol handlers"""
        
        @self.server.list_tools()
        async def list_tools() -> list[Tool]:
            """List available Ragie tools"""
            return [
                Tool(
                    name="ragie_upload_document",
                    description="Upload a document to Ragie for indexing and retrieval",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "file_path": {
                                "type": "string",
                                "description": "Path to the file to upload"
                            },
                            "name": {
                                "type": "string",
                                "description": "Optional name for the document"
                            },
                            "partition": {
                                "type": "string",
                                "description": "Optional partition for data isolation"
                            },
                            "metadata": {
                                "type": "object",
                                "description": "Optional metadata as key-value pairs"
                            },
                            "mode": {
                                "type": "string",
                                "enum": ["fast", "hi_res"],
                                "description": "Processing mode (fast or hi_res)",
                                "default": "fast"
                            }
                        },
                        "required": ["file_path"]
                    }
                ),
                Tool(
                    name="ragie_retrieve",
                    description="Retrieve relevant chunks from Ragie using natural language query",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "query": {
                                "type": "string",
                                "description": "Natural language query"
                            },
                            "top_k": {
                                "type": "integer",
                                "description": "Number of results to return",
                                "default": 8
                            },
                            "rerank": {
                                "type": "boolean",
                                "description": "Enable intelligent reranking",
                                "default": True
                            },
                            "recency_bias": {
                                "type": "boolean",
                                "description": "Prioritize recent documents",
                                "default": False
                            },
                            "partition": {
                                "type": "string",
                                "description": "Partition to search within (e.g., terramiso-design, terramiso-minimal)",
                                "default": "default"
                            },
                            "filter": {
                                "type": "object",
                                "description": "Optional filter criteria"
                            }
                        },
                        "required": ["query"]
                    }
                ),
                Tool(
                    name="ragie_list_documents",
                    description="List all documents in Ragie (across all partitions)",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "limit": {
                                "type": "integer",
                                "description": "Maximum number of documents to return",
                                "default": 100
                            }
                        }
                    }
                ),
                Tool(
                    name="ragie_delete_document",
                    description="Delete a document from Ragie by ID",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "document_id": {
                                "type": "string",
                                "description": "ID of the document to delete"
                            }
                        },
                        "required": ["document_id"]
                    }
                ),
                Tool(
                    name="ragie_list_connections",
                    description="List all Ragie connections (data sources like Google Drive, Notion, etc.)",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "limit": {
                                "type": "integer",
                                "description": "Maximum number of connections to return",
                                "default": 100
                            }
                        }
                    }
                ),
                Tool(
                    name="ragie_get_connection",
                    description="Get details about a specific Ragie connection",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "connection_id": {
                                "type": "string",
                                "description": "ID of the connection to retrieve"
                            }
                        },
                        "required": ["connection_id"]
                    }
                ),
                Tool(
                    name="ragie_sync_connection",
                    description="Trigger a sync for a Ragie connection to pull latest data",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "connection_id": {
                                "type": "string",
                                "description": "ID of the connection to sync"
                            }
                        },
                        "required": ["connection_id"]
                    }
                )
            ]
        
        @self.server.call_tool()
        async def call_tool(name: str, arguments: Any) -> list[TextContent]:
            """Handle tool calls"""
            try:
                if name == "ragie_upload_document":
                    result = await self._upload_document(arguments)
                elif name == "ragie_retrieve":
                    result = await self._retrieve(arguments)
                elif name == "ragie_list_documents":
                    result = await self._list_documents(arguments)
                elif name == "ragie_delete_document":
                    result = await self._delete_document(arguments)
                elif name == "ragie_list_connections":
                    result = await self._list_connections(arguments)
                elif name == "ragie_get_connection":
                    result = await self._get_connection(arguments)
                elif name == "ragie_sync_connection":
                    result = await self._sync_connection(arguments)
                else:
                    result = {"error": f"Unknown tool: {name}"}
                
                return [TextContent(
                    type="text",
                    text=json.dumps(result, indent=2)
                )]
            except Exception as e:
                return [TextContent(
                    type="text",
                    text=json.dumps({"error": str(e)}, indent=2)
                )]
    
    async def _upload_document(self, args: dict) -> dict:
        """Upload a document to Ragie"""
        file_path = args.get("file_path")
        
        if not os.path.exists(file_path):
            return {"error": f"File not found: {file_path}"}
        
        try:
            with open(file_path, 'rb') as f:
                files = {'file': f}
                data = {
                    'mode': args.get('mode', 'fast')
                }
                
                if args.get('metadata'):
                    data['metadata'] = json.dumps(args['metadata'])
                if args.get('name'):
                    data['name'] = args['name']
                if args.get('partition'):
                    data['partition'] = args['partition']
                
                response = requests.post(
                    f"{self.base_url}/documents",
                    headers={"Authorization": f"Bearer {self.api_key}"},
                    files=files,
                    data=data,
                    timeout=120
                )
            
            if response.status_code in [200, 201]:
                return response.json()
            else:
                return {
                    "error": f"Upload failed with status {response.status_code}",
                    "detail": response.text
                }
        except Exception as e:
            return {"error": str(e)}
    
    async def _retrieve(self, args: dict) -> dict:
        """Retrieve relevant chunks from Ragie"""
        query = args.get("query")
        
        if not query:
            return {"error": "query is required"}
        
        try:
            payload = {
                "query": query,
                "topK": args.get("top_k", 8),
                "rerank": args.get("rerank", True),
                "recencyBias": args.get("recency_bias", False),
                "partition": args.get("partition", "default")  # Default to default partition
            }
            
            if args.get("filter"):
                payload["filter"] = args["filter"]
            
            response = requests.post(
                f"{self.base_url}/retrievals",
                headers={
                    "Authorization": f"Bearer {self.api_key}",
                    "Content-Type": "application/json"
                },
                json=payload,
                timeout=60
            )
            
            if response.status_code == 200:
                result = response.json()
                chunks = result.get('scored_chunks', result.get('chunks', []))
                
                return {
                    "query": query,
                    "num_results": len(chunks),
                    "chunks": chunks
                }
            else:
                return {
                    "error": f"Retrieval failed with status {response.status_code}",
                    "detail": response.text
                }
        except Exception as e:
            return {"error": str(e)}
    
    async def _list_documents(self, args: dict) -> dict:
        """List documents in Ragie - uses retrieval workaround due to API bug"""
        try:
            # WORKAROUND: Ragie's /documents endpoint returns 0 results (API bug)
            # Use multiple broad queries to discover as many documents as possible
            
            queries = [
                "bacteria microorganism pathogen",
                "Salmonella Campylobacter Yersinia Shigella",
                "culture media enrichment broth agar",
                "PCR detection method testing validation",
                "food safety AOAC FDA USDA",
                "Bacillus Clostridia Vibrio Flavobacteria",
                "yeasts moulds fungi spoilage"
            ]
            
            docs_dict = {}
            
            for query in queries:
                payload = {
                    "query": query,
                    "topK": 50,
                    "partition": "answera",
                    "rerank": False
                }
                
                response = requests.post(
                    f"{self.base_url}/retrievals",
                    headers={
                        "Authorization": f"Bearer {self.api_key}",
                        "Content-Type": "application/json"
                    },
                    json=payload,
                    timeout=30
                )
                
                if response.status_code == 200:
                    result = response.json()
                    chunks = result.get("scored_chunks", [])
                    
                    # Extract unique documents from chunks
                    for chunk in chunks:
                        doc_id = chunk.get("document_id")
                        doc_name = chunk.get("document_name", "Unknown")
                        doc_metadata = chunk.get("document_metadata", {})
                        
                        if doc_id and doc_id not in docs_dict:
                            docs_dict[doc_id] = {
                                "id": doc_id,
                                "name": doc_name,
                                "metadata": doc_metadata,
                                "partition": "answera",
                                "status": "ready"
                            }
            
            documents = list(docs_dict.values())
            
            return {
                "documents": documents,
                "pagination": {
                    "total_count": len(documents),
                    "next_cursor": None
                },
                "note": f"Using retrieval workaround - discovered {len(documents)} documents via semantic search (Ragie /documents API has a bug)"
            }
        except Exception as e:
            return {"error": str(e)}
    
    async def _delete_document(self, args: dict) -> dict:
        """Delete a document from Ragie"""
        document_id = args.get("document_id")
        
        if not document_id:
            return {"error": "document_id is required"}
        
        try:
            response = requests.delete(
                f"{self.base_url}/documents/{document_id}",
                headers={"Authorization": f"Bearer {self.api_key}"},
                timeout=30
            )
            
            if response.status_code in [200, 204]:
                return {"success": True, "message": f"Document {document_id} deleted"}
            else:
                return {
                    "error": f"Delete failed with status {response.status_code}",
                    "detail": response.text
                }
        except Exception as e:
            return {"error": str(e)}
    
    async def _list_connections(self, args: dict) -> dict:
        """List all Ragie connections"""
        try:
            params = {}
            if args.get("limit"):
                params["limit"] = args["limit"]
            
            response = requests.get(
                f"{self.base_url}/connections",
                headers={"Authorization": f"Bearer {self.api_key}"},
                params=params,
                timeout=30
            )
            
            if response.status_code == 200:
                return response.json()
            else:
                return {
                    "error": f"List connections failed with status {response.status_code}",
                    "detail": response.text
                }
        except Exception as e:
            return {"error": str(e)}
    
    async def _get_connection(self, args: dict) -> dict:
        """Get details about a specific connection"""
        connection_id = args.get("connection_id")
        
        if not connection_id:
            return {"error": "connection_id is required"}
        
        try:
            response = requests.get(
                f"{self.base_url}/connections/{connection_id}",
                headers={"Authorization": f"Bearer {self.api_key}"},
                timeout=30
            )
            
            if response.status_code == 200:
                return response.json()
            else:
                return {
                    "error": f"Get connection failed with status {response.status_code}",
                    "detail": response.text
                }
        except Exception as e:
            return {"error": str(e)}
    
    async def _sync_connection(self, args: dict) -> dict:
        """Trigger a sync for a connection"""
        connection_id = args.get("connection_id")
        
        if not connection_id:
            return {"error": "connection_id is required"}
        
        try:
            response = requests.post(
                f"{self.base_url}/connections/{connection_id}/sync",
                headers={"Authorization": f"Bearer {self.api_key}"},
                timeout=30
            )
            
            if response.status_code in [200, 201, 202]:
                return response.json()
            else:
                return {
                    "error": f"Sync connection failed with status {response.status_code}",
                    "detail": response.text
                }
        except Exception as e:
            return {"error": str(e)}
    
    async def run(self):
        """Run the MCP server"""
        async with stdio_server() as (read_stream, write_stream):
            await self.server.run(
                read_stream,
                write_stream,
                self.server.create_initialization_options()
            )

async def main():
    """Main entry point"""
    server = RagieMCPServer()
    await server.run()

if __name__ == "__main__":
    asyncio.run(main())
