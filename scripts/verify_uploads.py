#!/usr/bin/env python3
"""
Verify uploaded documents exist in Ragie
"""

import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("RAGIE_API_KEY")
BASE_URL = "https://api.ragie.ai"

# Test retrieval on each partition
partitions = ["terramiso-design", "terramiso-minimal", "default"]

for partition in partitions:
    print(f"\n{'='*60}")
    print(f"Testing partition: {partition}")
    print(f"{'='*60}")
    
    payload = {
        "query": "architecture system design",
        "topK": 5,
        "partition": partition,
        "rerank": False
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
        
        print(f"Status: {response.status_code}")
        
        if response.status_code == 200:
            result = response.json()
            chunks = result.get("scored_chunks", [])
            print(f"Chunks found: {len(chunks)}")
            
            if chunks:
                print("\nSample results:")
                for i, chunk in enumerate(chunks[:3], 1):
                    doc_name = chunk.get("document_name", "Unknown")
                    score = chunk.get("score", 0)
                    print(f"  {i}. {doc_name} (score: {score:.3f})")
            else:
                print("No documents found in this partition")
        else:
            print(f"Error: {response.text[:200]}")
            
    except Exception as e:
        print(f"Error: {e}")

print(f"\n{'='*60}")
print("Verification complete")
print(f"{'='*60}")
