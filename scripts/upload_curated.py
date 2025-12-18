#!/usr/bin/env python3
"""
Upload curated essential files to Ragie (rate-limit friendly)
"""

import os
import sys
import time
import requests
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("RAGIE_API_KEY")
BASE_URL = "https://api.ragie.ai"
REPO_ROOT = Path(__file__).parent.parent

# Curated essential files for each partition
CURATED_FILES = {
    "terramiso-design": [
        "ARCHITECTURAL_DECISION.md",
        "REPOSITORY_SCOPE.md",
        "outline/00-TOFUMISO-OVERVIEW.md",
        "outline/02-architecture-overview.md",
        "outline/03-core-components.md",
        "outline/04-provider-system.md",
        "outline/05-configuration-format.md",
        "docs/EXPERIMENT_BUILDER_GUIDE.md",
    ],
    "terramiso-minimal": [
        "versions/minimal/README.md",
        "versions/minimal/src/aicl/core/engine.py",
        "versions/minimal/src/aicl/parser.py",
        "versions/minimal/src/aicl/executor.py",
        "versions/minimal/src/aicl/planner.py",
        "versions/minimal/src/aicl/state/manager.py",
        "versions/minimal/cli/main.py",
        "versions/minimal/experiments/rag/query_for_outline.aicl",
    ],
    "terramiso-opentofu": [
        # We'll skip OpenTofu for now due to size
    ]
}

def upload_file(file_path, partition):
    """Upload a single file with rate limiting"""
    try:
        rel_path = file_path.relative_to(REPO_ROOT)
        
        with open(file_path, 'rb') as f:
            files = {'file': f}
            data = {
                'mode': 'fast',
                'partition': partition,
                'name': file_path.name
            }
            
            import json
            metadata = {
                "path": str(rel_path),
                "partition": partition,
                "type": file_path.suffix[1:] if file_path.suffix else "unknown"
            }
            data['metadata'] = json.dumps(metadata)
            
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
    partition_name = sys.argv[1] if len(sys.argv) > 1 else None
    
    if partition_name and partition_name not in CURATED_FILES:
        print(f"Error: Unknown partition '{partition_name}'")
        print(f"Available: {', '.join(CURATED_FILES.keys())}")
        sys.exit(1)
    
    selected = [partition_name] if partition_name else CURATED_FILES.keys()
    
    print("Terramiso Curated RAG Upload")
    print("=" * 60)
    print("Rate limit: 30 requests/minute (Developer plan)")
    print("Strategy: 3 second delay between uploads")
    print("=" * 60)
    
    for partition_name in selected:
        files = CURATED_FILES[partition_name]
        
        if not files:
            print(f"\nSkipping {partition_name} (no files curated)")
            continue
        
        print(f"\nPartition: {partition_name}")
        print(f"Files to upload: {len(files)}")
        
        success_count = 0
        fail_count = 0
        rate_limited = False
        
        for i, rel_path_str in enumerate(files, 1):
            file_path = REPO_ROOT / rel_path_str
            
            if not file_path.exists():
                print(f"[{i}/{len(files)}] {rel_path_str}... ✗ NOT FOUND")
                fail_count += 1
                continue
            
            print(f"[{i}/{len(files)}] {rel_path_str}...", end=" ", flush=True)
            
            success, result = upload_file(file_path, partition_name)
            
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
            
            # Rate limiting: 30 req/min = sleep 3 seconds between requests
            if i < len(files):
                time.sleep(3)
        
        print(f"\nResult: {success_count} uploaded, {fail_count} failed")
        
        if rate_limited:
            print("\n⚠️  Rate limit hit. Wait a few minutes before retrying.")
            break
    
    print("\n" + "=" * 60)
    print("Upload complete!")

if __name__ == "__main__":
    main()
