#!/usr/bin/env python3
"""Direct test - call Naga provider and print response"""

import sys
sys.path.insert(0, '/app/src')
sys.path.insert(0, '/app')

from aicl.core.engine import AICLEngine

print("\n" + "="*60)
print("DIRECT TEST - Capturing LLM Response")
print("="*60 + "\n")

# Run ultra simple test
engine = AICLEngine(config_path='experiments/ultra_simple.aicl')

# Hook into the engine to capture responses
original_apply = engine.executor.apply_resource_change

def capture_apply(resource_id, resource_config, prior_state):
    print(f"\n📝 Applying resource: {resource_id}")
    result = original_apply(resource_id, resource_config, prior_state)
    
    if result and hasattr(result, 'attributes'):
        print(f"✅ Resource applied successfully")
        print(f"Attributes returned: {list(result.attributes.keys()) if hasattr(result.attributes, 'keys') else 'N/A'}")
        
        # Try to access response
        if hasattr(result.attributes, 'get'):
            response = result.attributes.get('response')
            if response:
                print(f"\n🎉 RESPONSE FOUND:")
                print(f"{response}\n")
        
    return result

engine.executor.apply_resource_change = capture_apply

# Run the engine
engine.run()

print("\n" + "="*60 + "\n")
