#!/usr/bin/env python3
"""
Clear all documents from Ragie partition
"""

import os
import sys
import requests
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

API_KEY = os.getenv("RAGIE_API_KEY")
BASE_URL = "https://api.ragie.ai"

if not API_KEY:
    print("Error: RAGIE_API_KEY not found in environment")
    sys.exit(1)

def list_documents_via_retrieval(partition="answera"):
    """List documents using retrieval workaround (Ragie /documents API has a bug)"""
    queries = [
        "architecture documentation code",
        "terraform infrastructure deployment",
        "python configuration settings",
        "docker container kubernetes",
        "API endpoints authentication",
        "database models migrations",
        "testing validation examples",
        "API reference guide tutorial"
    ]
    
    docs_dict = {}
    
    for query in queries:
        payload = {
            "query": query,
            "topK": 50,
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
            
            if response.status_code == 200:
                result = response.json()
                chunks = result.get("scored_chunks", [])
                
                for chunk in chunks:
                    doc_id = chunk.get("document_id")
                    doc_name = chunk.get("document_name", "Unknown")
                    
                    if doc_id and doc_id not in docs_dict:
                        docs_dict[doc_id] = {
                            "id": doc_id,
                            "name": doc_name
                        }
        except Exception as e:
            print(f"Warning: Query '{query}' failed: {e}")
    
    return list(docs_dict.values())

def delete_document(document_id):
    """Delete a document by ID"""
    try:
        response = requests.delete(
            f"{BASE_URL}/documents/{document_id}",
            headers={"Authorization": f"Bearer {API_KEY}"},
            timeout=30
        )
        
        if response.status_code in [200, 204]:
            return True
        else:
            print(f"  Failed: {response.status_code} - {response.text}")
            return False
    except Exception as e:
        print(f"  Error: {e}")
        return False

def main():
    partitions = [
        "answera", 
        "ragie-docs",
        "terramiso-design",
        "terramiso-minimal",
        "terramiso-opentofu"
    ]
    
    # Check which partition to clear
    if len(sys.argv) > 1:
        partition = sys.argv[1]
        if partition not in partitions:
            print(f"Error: Unknown partition '{partition}'")
            print(f"Available partitions: {', '.join(partitions)}")
            sys.exit(1)
        partitions = [partition]
    
    total_success = 0
    total_fail = 0
    
    for partition in partitions:
        print(f"\n{'='*60}")
        print(f"Processing partition: {partition}")
        print(f"{'='*60}")
        
        print(f"Fetching documents from Ragie '{partition}' partition...")
        documents = list_documents_via_retrieval(partition)
        
        if not documents:
            print(f"No documents found in '{partition}' partition")
            continue
        
        print(f"\nFound {len(documents)} documents:")
        for doc in documents:
            print(f"  - {doc['name']} (ID: {doc['id']})")
        
        # Confirm deletion
        print(f"\n⚠️  This will DELETE all {len(documents)} documents from the '{partition}' partition!")
        response = input("Are you sure? Type 'yes' to confirm: ")
        
        if response.lower() != 'yes':
            print("Skipped")
            continue
        
        print("\nDeleting documents...")
        success_count = 0
        fail_count = 0
        
        for doc in documents:
            print(f"Deleting: {doc['name']}")
            if delete_document(doc['id']):
                success_count += 1
                print("  ✓ Deleted")
            else:
                fail_count += 1
        
        total_success += success_count
        total_fail += fail_count
        
        print(f"\nPartition '{partition}': {success_count} deleted, {fail_count} failed")
    
    print(f"\n{'='*60}")
    print(f"TOTAL: {total_success} deleted, {total_fail} failed")
    print(f"{'='*60}")

if __name__ == "__main__":
    main()
