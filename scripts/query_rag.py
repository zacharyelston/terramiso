#!/usr/bin/env python3
"""
Query Ragie RAG partitions
Usage: python3 query_rag.py <partition> <query>
"""

import os
import sys
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("RAGIE_API_KEY")
BASE_URL = "https://api.ragie.ai"

def query_partition(partition, query, top_k=5, rerank=True):
    """Query a specific partition"""
    payload = {
        "query": query,
        "topK": top_k,
        "partition": partition,
        "rerank": rerank
    }
    
    try:
        response = requests.post(
            f"{BASE_URL}/retrievals",
            headers={
                "Authorization": f"Bearer {API_KEY}",
                "Content-Type": "application/json"
            },
            json=payload,
            timeout=30
        )
        
        if response.status_code == 200:
            result = response.json()
            chunks = result.get("scored_chunks", [])
            
            print(f"\n{'='*60}")
            print(f"Partition: {partition}")
            print(f"Query: {query}")
            print(f"Results: {len(chunks)} chunks")
            print(f"{'='*60}\n")
            
            for i, chunk in enumerate(chunks, 1):
                doc_name = chunk.get("document_name", "Unknown")
                score = chunk.get("score", 0)
                text = chunk.get("text", "")[:200]
                
                print(f"{i}. {doc_name} (score: {score:.3f})")
                print(f"   {text}...\n")
            
            return chunks
        else:
            print(f"Error: {response.status_code}")
            print(response.text)
            return []
            
    except Exception as e:
        print(f"Error: {e}")
        return []

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python3 query_rag.py <partition> <query>")
        print("\nAvailable partitions:")
        print("  - terramiso-design")
        print("  - terramiso-minimal")
        print("\nExample:")
        print("  python3 query_rag.py terramiso-design 'AICL architecture'")
        sys.exit(1)
    
    partition = sys.argv[1]
    query = " ".join(sys.argv[2:])
    
    query_partition(partition, query)
