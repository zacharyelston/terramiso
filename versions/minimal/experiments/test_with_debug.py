#!/usr/bin/env python3
"""Test with debug output to see what's actually in the response"""

import sys
import os

# Set up paths
sys.path.insert(0, '/app/src')
sys.path.insert(0, '/app')
os.chdir('/app')

# Patch the executor to print what it receives
from aicl import executor as executor_module
original_execute = executor_module.Executor.execute_node

def debug_execute(self, node_id, resource_map):
    print(f"\n{'='*60}")
    print(f"DEBUG: Executing node: {node_id}")
    print(f"{'='*60}")
    
    # Call original
    result = original_execute(self, node_id, resource_map)
    
    # Check what's in state now
    if self.state_manager.current_state:
        for res_id, res_state in self.state_manager.current_state.resources.items():
            if node_id.split('.')[-1] in res_id:
                print(f"\n📦 Resource stored in state: {res_id}")
                print(f"   Attributes keys: {list(res_state.attributes.keys())}")
                if 'response' in res_state.attributes:
                    print(f"   ✅ RESPONSE FOUND: {res_state.attributes['response'][:100]}")
                else:
                    print(f"   ❌ NO RESPONSE in attributes")
                    print(f"   Full attributes: {res_state.attributes}")
    
    return result

executor_module.Executor.execute_node = debug_execute

# Now run the test
from aicl.core.engine import AICLEngine

engine = AICLEngine(config_path='experiments/ultra_simple.aicl')
engine.run()

print(f"\n{'='*60}")
print("Test complete")
print(f"{'='*60}\n")
