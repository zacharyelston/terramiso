#!/usr/bin/env python3
"""
Upload curated OpenTofu files to understand provider architecture
Focus: How to extend OpenTofu with LLM/AI providers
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
OPENTOFU_ROOT = Path("/Users/zacelston/code/opentofu")

# Curated files for understanding provider architecture
CURATED_FILES = [
    # Core architecture and overview
    "README.md",
    "docs/README.md",
    "docs/architecture.md",
    "docs/provider-references.md",
    
    # Plugin protocol (gRPC interface) - KEY FOR TERRAMISO
    "docs/plugin-protocol/README.md",
    "docs/plugin-protocol/tfplugin6.9.proto",  # Latest protocol
    
    # Provider core interface
    "internal/providers/provider.go",  # Main provider interface
    "internal/addrs/provider.go",  # Provider addressing
    
    # gRPC wrapper for providers
    "internal/grpcwrap/provider.go",
    "internal/grpcwrap/provider6.go",
    
    # Configuration and HCL parsing
    "internal/configs/provider.go",
    "internal/configs/provider_requirements.go",
    
    # Simple provider examples
    "internal/provider-simple/provider.go",
    "internal/provider-simple-v6/provider.go",
]

def upload_file(file_path, partition="terramiso-opentofu"):
    """Upload a single file with rate limiting"""
    try:
        rel_path = file_path.relative_to(OPENTOFU_ROOT)
        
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
                "type": file_path.suffix[1:] if file_path.suffix else "unknown",
                "source": "opentofu"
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
    print("OpenTofu Provider Architecture Upload")
    print("=" * 60)
    print("Rate limit: 30 requests/minute")
    print("Strategy: 3 second delay between uploads")
    print("=" * 60)
    
    print(f"\nFiles to upload: {len(CURATED_FILES)}")
    print("\nFocus: Provider architecture for LLM/AI extension")
    
    success_count = 0
    fail_count = 0
    not_found = []
    rate_limited = False
    
    for i, rel_path_str in enumerate(CURATED_FILES, 1):
        file_path = OPENTOFU_ROOT / rel_path_str
        
        if not file_path.exists():
            print(f"[{i}/{len(CURATED_FILES)}] {rel_path_str}... ✗ NOT FOUND")
            not_found.append(rel_path_str)
            fail_count += 1
            continue
        
        print(f"[{i}/{len(CURATED_FILES)}] {rel_path_str}...", end=" ", flush=True)
        
        success, result = upload_file(file_path)
        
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
        if i < len(CURATED_FILES):
            time.sleep(3)
    
    print(f"\n{'='*60}")
    print(f"Result: {success_count} uploaded, {fail_count} failed")
    
    if not_found:
        print(f"\nFiles not found ({len(not_found)}):")
        for f in not_found:
            print(f"  - {f}")
    
    if rate_limited:
        print("\n⚠️  Rate limit hit. Wait a few minutes before retrying.")
    
    print(f"{'='*60}")
    print("\nPartition: terramiso-opentofu")
    print("Purpose: Understanding OpenTofu provider architecture")
    print("Use case: Extending with LLM/AI providers like terramiso")

if __name__ == "__main__":
    main()
