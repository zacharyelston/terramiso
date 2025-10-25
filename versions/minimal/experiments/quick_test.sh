#!/bin/bash
# Quick test - run experiment and show response

echo "Running experiment..."
python3 run.py experiments/test_response_output.aicl > /tmp/output.log 2>&1

echo ""
echo "=== Checking state file for response ==="
python3 << 'PYEOF'
import json

with open('terraform.tfstate.d/default-exp.tfstate') as f:
    state = json.load(f)

resources = state.get('resources', {})
naga_res = resources.get('naga_completion-hello', {})
attrs = naga_res.get('attributes', {})

if 'response' in attrs:
    print(f"✅ SUCCESS! Response found: {attrs['response']}")
else:
    print(f"❌ FAILED! No response in attributes")
    print(f"Available attributes: {list(attrs.keys())}")
PYEOF
