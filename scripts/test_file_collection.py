#!/usr/bin/env python3
"""Test file collection for RAG upload"""

import glob
from pathlib import Path

REPO_ROOT = Path(__file__).parent.parent

# Test design docs pattern
patterns = [
    "docs/**/*.md",
    "outline/**/*.md",
    "*.md",
]

print(f"REPO_ROOT: {REPO_ROOT}")
print("\nTesting file collection:")

for pattern in patterns:
    search_path = REPO_ROOT / pattern
    print(f"\nPattern: {pattern}")
    print(f"Search path: {search_path}")
    
    matches = glob.glob(str(search_path), recursive=True)
    print(f"Found {len(matches)} matches")
    
    for match in matches[:3]:
        print(f"  - {Path(match).relative_to(REPO_ROOT)}")
    
    if len(matches) > 3:
        print(f"  ... and {len(matches) - 3} more")
