#!/usr/bin/env python3
"""
Upload terramiso documentation to Ragie with organized partitions

Partitions:
- terramiso-design: Design docs, architecture, planning
- terramiso-minimal: versions/minimal implementation
- terramiso-opentofu: OpenTofu reference code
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
            "*.md",  # Root level docs
            "ARCHITECTURAL_DECISION.md",
            "MIGRATION_PLAN.md",
            "PROTOCOL_ALIGNMENT_ANALYSIS.md",
            "REPOSITORY_SCOPE.md",
            "SESSION_SUMMARY.md",
        ],
        "exclude": [
            "versions/**",
            "ragie_docs/**",
            "results/**",
        ]
    },
    "terramiso-minimal": {
        "description": "Minimal AICL implementation in versions/minimal",
        "paths": [
            "versions/minimal/**/*.py",
            "versions/minimal/**/*.md",
            "versions/minimal/**/*.aicl",
            "versions/minimal/**/*.yml",
            "versions/minimal/**/*.yaml",
            "versions/minimal/**/*.toml",
        ],
        "exclude": [
            "**/__pycache__/**",
            "**/*.pyc",
            "**/.pytest_cache/**",
        ]
    },
    "terramiso-opentofu": {
        "description": "OpenTofu reference implementation",
        "paths": [
            "../../opentofu/**/*.go",
            "../../opentofu/**/*.md",
            "../../opentofu/docs/**/*",
            "../../opentofu/rfc/**/*.md",
        ],
        "exclude": [
            "**/.git/**",
            "**/vendor/**",
            "**/.terraform/**",
            "**/node_modules/**",
        ]
    }
}

def should_exclude(file_path, exclude_patterns):
    """Check if file should be excluded based on patterns"""
    file_str = str(file_path)
    for pattern in exclude_patterns:
        if Path(file_path).match(pattern):
            return True
    return False

def collect_files(partition_config):
    """Collect files for a partition based on path patterns"""
    files = set()
    
    for pattern in partition_config["paths"]:
        # Handle absolute paths for opentofu
        if pattern.startswith("../../"):
            search_path = REPO_ROOT / pattern
        else:
            search_path = REPO_ROOT / pattern
        
        matches = glob.glob(str(search_path), recursive=True)
        for match in matches:
            match_path = Path(match)
            if match_path.is_file():
                if not should_exclude(match_path, partition_config["exclude"]):
                    files.add(match_path)
    
    return sorted(files)

def upload_file(file_path, partition, metadata=None):
    """Upload a single file to Ragie"""
    try:
        with open(file_path, 'rb') as f:
            files = {'file': f}
            data = {
                'mode': 'fast',
                'partition': partition,
                'name': file_path.name
            }
            
            if metadata:
                import json
                data['metadata'] = json.dumps(metadata)
            
            response = requests.post(
                f"{BASE_URL}/documents",
                headers={"Authorization": f"Bearer {API_KEY}"},
                files=files,
                data=data,
                timeout=120
            )
        
        if response.status_code in [200, 201]:
            return True, response.json().get('id', 'unknown')
        else:
            return False, f"Status {response.status_code}: {response.text[:100]}"
    except Exception as e:
        return False, str(e)

def main():
    # Allow selecting specific partition
    selected_partitions = PARTITIONS.keys()
    if len(sys.argv) > 1:
        partition_name = sys.argv[1]
        if partition_name not in PARTITIONS:
            print(f"Error: Unknown partition '{partition_name}'")
            print(f"Available partitions: {', '.join(PARTITIONS.keys())}")
            sys.exit(1)
        selected_partitions = [partition_name]
    
    print("Terramiso RAG Upload")
    print("=" * 60)
    
    total_uploaded = 0
    total_failed = 0
    
    for partition_name in selected_partitions:
        config = PARTITIONS[partition_name]
        
        print(f"\n{'='*60}")
        print(f"Partition: {partition_name}")
        print(f"Description: {config['description']}")
        print(f"{'='*60}")
        
        # Collect files
        print("\nCollecting files...")
        files = collect_files(config)
        
        if not files:
            print(f"No files found for partition '{partition_name}'")
            continue
        
        print(f"Found {len(files)} files")
        
        # Show sample files
        print("\nSample files:")
        for f in list(files)[:5]:
            rel_path = f.relative_to(REPO_ROOT) if f.is_relative_to(REPO_ROOT) else f
            print(f"  - {rel_path}")
        if len(files) > 5:
            print(f"  ... and {len(files) - 5} more")
        
        # Confirm upload
        response = input(f"\nUpload {len(files)} files to '{partition_name}'? (yes/no): ")
        if response.lower() != 'yes':
            print("Skipped")
            continue
        
        # Upload files
        print("\nUploading...")
        success_count = 0
        fail_count = 0
        
        for i, file_path in enumerate(files, 1):
            rel_path = file_path.relative_to(REPO_ROOT) if file_path.is_relative_to(REPO_ROOT) else file_path
            print(f"[{i}/{len(files)}] {rel_path.name}...", end=" ")
            
            metadata = {
                "path": str(rel_path),
                "partition": partition_name,
                "type": file_path.suffix[1:] if file_path.suffix else "unknown"
            }
            
            success, result = upload_file(file_path, partition_name, metadata)
            
            if success:
                success_count += 1
                print(f"✓ (ID: {result[:8]}...)")
            else:
                fail_count += 1
                print(f"✗ {result}")
        
        total_uploaded += success_count
        total_failed += fail_count
        
        print(f"\nPartition '{partition_name}': {success_count} uploaded, {fail_count} failed")
    
    print(f"\n{'='*60}")
    print(f"TOTAL: {total_uploaded} uploaded, {total_failed} failed")
    print(f"{'='*60}")
    
    # Summary
    print("\nRAG Partitions Created:")
    for partition_name, config in PARTITIONS.items():
        if partition_name in selected_partitions:
            print(f"  ✓ {partition_name}: {config['description']}")

if __name__ == "__main__":
    main()
