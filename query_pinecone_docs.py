#!/usr/bin/env python3
"""
Query Ragie documentation stored in Pinecone
"""

import os
import requests
from dotenv import load_dotenv
import sys

load_dotenv()


def generate_embedding(text):
    """Generate embedding using OpenAI"""
    response = requests.post(
        "https://api.openai.com/v1/embeddings",
        headers={
            "Authorization": f"Bearer {os.getenv('OPENAI_API_KEY')}",
            "Content-Type": "application/json"
        },
        json={
            "input": text,
            "model": "text-embedding-3-small"
        },
        timeout=30
    )
    
    if response.status_code == 200:
        return response.json()['data'][0]['embedding']
    else:
        print(f"❌ Embedding failed: {response.status_code}")
        return None


def query_pinecone(question, top_k=5, filter_type=None):
    """Query Pinecone for relevant documentation"""
    
    # Generate embedding
    print(f"🔍 Searching for: {question}")
    embedding = generate_embedding(question)
    
    if not embedding:
        return []
    
    # Build query
    query_data = {
        "vector": embedding,
        "topK": top_k,
        "includeMetadata": True
    }
    
    # Add filter if specified
    if filter_type:
        query_data["filter"] = {"type": {"$eq": filter_type}}
    
    # Query Pinecone
    index_host = os.getenv('PINECONE_INDEX_HOST')
    if not index_host:
        print("❌ PINECONE_INDEX_HOST not set in .env")
        return []
    
    response = requests.post(
        f"{index_host}/query",
        headers={
            "Api-Key": os.getenv('PINECONE_API_KEY'),
            "Content-Type": "application/json"
        },
        json=query_data,
        timeout=30
    )
    
    if response.status_code == 200:
        return response.json().get('matches', [])
    else:
        print(f"❌ Query failed: {response.status_code} - {response.text}")
        return []


def display_results(matches):
    """Display query results in a nice format"""
    if not matches:
        print("\n⚠️  No results found")
        return
    
    print(f"\n{'='*80}")
    print(f"Found {len(matches)} relevant results")
    print(f"{'='*80}\n")
    
    for i, match in enumerate(matches, 1):
        metadata = match.get('metadata', {})
        score = match.get('score', 0)
        
        print(f"[{i}] {metadata.get('title', 'Untitled')}")
        print(f"    Score: {score:.4f} | Type: {metadata.get('type', 'unknown')}")
        
        if metadata.get('method') and metadata.get('path'):
            print(f"    Endpoint: {metadata['method']} {metadata['path']}")
        
        if metadata.get('summary'):
            print(f"    Summary: {metadata['summary']}")
        
        # Show content preview
        content = metadata.get('content', '')
        if content:
            preview = content[:200].replace('\n', ' ')
            print(f"    Preview: {preview}...")
        
        print()


def interactive_mode():
    """Interactive query mode"""
    print("="*80)
    print("Ragie Documentation Query (Pinecone)")
    print("="*80)
    print("\nCommands:")
    print("  - Type your question to search")
    print("  - 'endpoints' - Show only API endpoints")
    print("  - 'docs' - Show only documentation pages")
    print("  - 'quit' or 'exit' - Exit")
    print("="*80)
    
    while True:
        try:
            question = input("\n❓ Question: ").strip()
            
            if not question:
                continue
            
            if question.lower() in ['quit', 'exit', 'q']:
                print("\n👋 Goodbye!")
                break
            
            # Handle special commands
            filter_type = None
            if question.lower() == 'endpoints':
                question = "API endpoints"
                filter_type = "endpoint"
            elif question.lower() == 'docs':
                question = "documentation"
                filter_type = "documentation"
            
            # Query and display
            matches = query_pinecone(question, top_k=5, filter_type=filter_type)
            display_results(matches)
            
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!")
            break
        except Exception as e:
            print(f"\n❌ Error: {e}")


def main():
    import argparse
    
    parser = argparse.ArgumentParser(description="Query Ragie docs in Pinecone")
    parser.add_argument('question', nargs='*', help='Question to ask')
    parser.add_argument('--top-k', type=int, default=5, help='Number of results')
    parser.add_argument('--type', choices=['endpoint', 'documentation', 'overview'],
                        help='Filter by document type')
    parser.add_argument('--interactive', '-i', action='store_true',
                        help='Interactive mode')
    
    args = parser.parse_args()
    
    # Check environment
    if not os.getenv('PINECONE_API_KEY'):
        print("❌ PINECONE_API_KEY not set in .env")
        return
    
    if not os.getenv('OPENAI_API_KEY'):
        print("❌ OPENAI_API_KEY not set in .env")
        return
    
    if not os.getenv('PINECONE_INDEX_HOST'):
        print("❌ PINECONE_INDEX_HOST not set in .env")
        print("   Format: https://your-index.svc.region.pinecone.io")
        return
    
    # Interactive or single query
    if args.interactive or not args.question:
        interactive_mode()
    else:
        question = ' '.join(args.question)
        matches = query_pinecone(question, top_k=args.top_k, filter_type=args.type)
        display_results(matches)


if __name__ == "__main__":
    main()
