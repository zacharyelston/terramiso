#!/usr/bin/env python3
"""Show state after running experiment."""

import sys
import json
from aicl.core.engine import AICLEngine

if len(sys.argv) < 2:
    print("Usage: python3 show_state.py <experiment.aicl>")
    sys.exit(1)

experiment_path = sys.argv[1]

print(f"\nRunning: {experiment_path}\n")

# Run the experiment
engine = AICLEngine(config_path=experiment_path)
engine.run()

# Show state
print("\n" + "="*60)
print("STATE AFTER EXECUTION")
print("="*60 + "\n")

if not engine.state_manager.current_state:
    print("No state found.")
    sys.exit(0)

for resource_id, resource_state in engine.state_manager.current_state.resources.items():
    print(f"📦 {resource_id}")
    print(f"   Type: {resource_state.type}")
    print(f"   Status: {resource_state.status}")
    print(f"   Attributes:")
    for key, value in resource_state.attributes.items():
        # Truncate long values
        value_str = str(value)
        if len(value_str) > 200:
            value_str = value_str[:200] + "..."
        print(f"      {key}: {value_str}")
    print()

print("="*60 + "\n")
