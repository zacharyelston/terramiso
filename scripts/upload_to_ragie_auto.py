#!/usr/bin/env python3
"""
Auto-upload terramiso documentation to Ragie (non-interactive)
"""

import os
import sys
import glob
import requests
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("RAGIE_API_KEY")
BASE_URL = "https://api.ragie.ai"
REPO_ROOT = Path(__file__).parent.parent

if not API_KEY:
    print("Error: RAGIE_API_KEY not found in environment")
    sys.exit(1)

# Define partition configurations
PARTITIONS = {
    "terramiso-design": {
        "description": "Design documents, architecture, and planning",
        "paths": [
            "docs/**/*.md",
            "outline/**/*.md",
            "ARCHITECTURAL_DECISION.md",
            "MIGRATION_PLAN.md",
            "PROTOCOL_ALIGNMENT_ANALYSIS.md",
            "REPOSITORY_SCOPE.md",
        ],
        "exclude": [
            "versions/**",
            "ragie_docs/**",
            "results/**",
            "RAGIE_RAG_SETUP.md",  # Don't upload the RAG setup doc itself
        ]
    },
    "terramiso-minimal": {
        "description": "Minimal AICL implementation",
        "paths": [
            "versions/minimal/**/*.py",
            "versions/minimal/**/*.md",
            "versions/minimal/**/*.aicl",
        ],
        "exclude": [
            "**/__pycache__/**",
            "**/*.pyc",
        ]
    },
}

def should_exclude(file_path, exclude_patterns):
    """Check if file should be excluded"""
    file_str = str(file_path)
    for pattern in exclude_patterns:
        if Path(file_path).match(pattern):
            return True
    return False

def collect_files(partition_config):
    """Collect files for a partition"""
    files = set()
    
    for pattern in partition_config["paths"]:
        search_path = REPO_ROOT / pattern
        matches = glob.glob(str(search_path), recursive=True)
        
        for match in matches:
            match_path = Path(match)
            if match_path.is_file():
                if not should_exclude(match_path, partition_config["exclude"]):
                    files.add(match_path)
    
    return sorted(files)

def upload_file(file_path, partition):
    """Upload a single file to Ragie"""
    try:
        rel_path = file_path.relative_to(REPO_ROOT)
        
        with open(file_path, 'rb') as f:
            files = {'file': f}
            data = {
                'mode': 'fast',
                'partition': partition,
                'name': file_path.name
            }
            
            # Add metadata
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
        else:
            return False, f"Status {response.status_code}"
    except Exception as e:
        return False, str(e)[:50]

def main():
    partition_name = sys.argv[1] if len(sys.argv) > 1 else None
    
    if partition_name and partition_name not in PARTITIONS:
        print(f"Error: Unknown partition '{partition_name}'")
        print(f"Available: {', '.join(PARTITIONS.keys())}")
        sys.exit(1)
    
    selected = [partition_name] if partition_name else PARTITIONS.keys()
    
    print("Terramiso RAG Auto-Upload")
    print("=" * 60)
    
    for partition_name in selected:
        config = PARTITIONS[partition_name]
        
        print(f"\nPartition: {partition_name}")
        print(f"Description: {config['description']}")
        
        files = collect_files(config)
        print(f"Files to upload: {len(files)}")
        
        if not files:
            print("No files found, skipping")
            continue
        
        success_count = 0
        fail_count = 0
        
        for i, file_path in enumerate(files, 1):
            rel_path = file_path.relative_to(REPO_ROOT)
            print(f"[{i}/{len(files)}] {rel_path}...", end=" ", flush=True)
            
            success, result = upload_file(file_path, partition_name)
            
            if success:
                success_count += 1
                print(f"✓")
            else:
                fail_count += 1
                print(f"✗ {result}")
        
        print(f"\nResult: {success_count} uploaded, {fail_count} failed")
    
    print("\n" + "=" * 60)
    print("Upload complete!")

if __name__ == "__main__":
    main()
