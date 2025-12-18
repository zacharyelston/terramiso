#!/usr/bin/env python3
"""
Upload scraped Ragie documentation to Ragie partition
Rate-limit aware: 30 requests/minute with 3 second delays
"""

import os
import sys
import time
import requests
from pathlib import Path
from dotenv import load_dotenv
import json

load_dotenv()

API_KEY = os.getenv("RAGIE_API_KEY")
BASE_URL = "https://api.ragie.ai"
DOCS_DIR = Path(__file__).parent.parent / "ragie_docs"

def upload_file(file_path, partition="ragie-docs"):
    """Upload a single file with rate limiting"""
    try:
        with open(file_path, 'rb') as f:
            files = {'file': (file_path.name, f, 'text/markdown')}
            data = {
                'mode': 'fast',
                'partition': partition,
                'name': file_path.name,
                'metadata': json.dumps({
                    'source': 'docs.ragie.ai',
                    'type': 'documentation',
                    'filename': file_path.name
                })
            }
            
            response = requests.post(
                f"{BASE_URL}/documents",
                headers={"Authorization": f"Bearer {API_KEY}"},
                files=files,
                data=data,
                timeout=120
            )
        
        if response.status_code in [200, 201]:
            doc_id = response.json().get('id', 'unknown')
            return True, doc_id
        elif response.status_code == 429:
            return False, "RATE_LIMIT"
        else:
            return False, f"Status {response.status_code}"
    except Exception as e:
        return False, str(e)[:50]

def main():
    if not API_KEY:
        print("Error: RAGIE_API_KEY not set in environment")
        sys.exit(1)
    
    if not DOCS_DIR.exists():
        print(f"Error: Documentation directory not found: {DOCS_DIR}")
        print("\nRun scraper first:")
        print("  python3 scrape_ragie_docs.py")
        sys.exit(1)
    
    # Get all markdown files
    md_files = sorted(DOCS_DIR.glob("*.md"))
    
    if not md_files:
        print(f"Error: No markdown files found in {DOCS_DIR}")
        sys.exit(1)
    
    print("Ragie Documentation Upload")
    print("=" * 60)
    print(f"Source: {DOCS_DIR}")
    print(f"Files: {len(md_files)}")
    print(f"Partition: ragie-docs")
    print("Rate limit: 30 requests/minute")
    print("Strategy: 3 second delay between uploads")
    print("=" * 60)
    
    success_count = 0
    fail_count = 0
    rate_limited = False
    
    for i, md_file in enumerate(md_files, 1):
        print(f"[{i}/{len(md_files)}] {md_file.name}...", end=" ", flush=True)
        
        success, result = upload_file(md_file)
        
        if success:
            success_count += 1
            print(f"✓")
        elif result == "RATE_LIMIT":
            fail_count += 1
            rate_limited = True
            print(f"✗ RATE LIMITED - stopping")
            break
        else:
            fail_count += 1
            print(f"✗ {result}")
        
        # Rate limiting: 3 seconds between uploads
        if i < len(md_files):
            time.sleep(3)
    
    print(f"\n{'='*60}")
    print(f"Result: {success_count} uploaded, {fail_count} failed")
    
    if rate_limited:
        print("\n⚠️  Rate limit hit. Wait a few minutes before retrying.")
    
    if success_count > 0:
        print(f"\n🎉 Success! Ragie docs are now in Ragie!")
        print(f"\nTry querying:")
        print(f'  python3 scripts/query_rag.py ragie-docs "How do I use the Ragie API?"')
        print(f'  python3 scripts/query_rag.py ragie-docs "What are retrieval parameters?"')
        print(f'  python3 scripts/query_rag.py ragie-docs "How do I upload documents?"')
    
    print(f"{'='*60}")

if __name__ == "__main__":
    main()
