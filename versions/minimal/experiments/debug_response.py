#!/usr/bin/env python3
"""Debug why responses aren't accessible"""

from aicl.core.engine import AICLEngine
import json

print("="*60)
print("DEBUGGING TERRAMISO RESPONSE ACCESS")
print("="*60)

# Run a simple test
engine = AICLEngine(config_path='experiments/test_correct_path.aicl')
engine.run()

print("\n1. Checking state manager...")
if engine.state_manager.current_state:
    print(f"   ✅ State exists with {len(engine.state_manager.current_state.resources)} resources")
    
    # Find the naga_completion resource
    for res_id, res_state in engine.state_manager.current_state.resources.items():
        if 'naga_completion' in res_id and 'test' in res_id:
            print(f"\n2. Found resource: {res_id}")
            print(f"   Type: {res_state.type}")
            print(f"   Status: {res_state.status}")
            print(f"\n3. Attributes:")
            for key, val in res_state.attributes.items():
                val_str = str(val)[:100] if len(str(val)) > 100 else str(val)
                print(f"      {key}: {val_str}")
            
            # Check if 'response' is in attributes
            if 'response' in res_state.attributes:
                print(f"\n   ✅ 'response' attribute EXISTS!")
                print(f"   Value: {res_state.attributes['response']}")
            else:
                print(f"\n   ❌ 'response' attribute NOT FOUND")
                print(f"   Available attributes: {list(res_state.attributes.keys())}")
            
            break
else:
    print("   ❌ No state found")

print("\n4. Checking evaluator context...")
from aicl.evaluator import HCLEvaluator
evaluator = HCLEvaluator(engine.state_manager, engine.parsed_config)
context = evaluator.build_context()

print(f"   Context keys: {list(context.keys())}")
if 'resource' in context:
    print(f"   Resource types: {list(context['resource'].keys())}")
    if 'naga_completion' in context['resource']:
        print(f"   Naga resources: {list(context['resource']['naga_completion'].keys())}")
        if 'test' in context['resource']['naga_completion']:
            test_res = context['resource']['naga_completion']['test']
            print(f"\n5. Resource structure:")
            print(f"   Keys: {list(test_res.keys())}")
            if 'attributes' in test_res:
                print(f"   Attribute keys: {list(test_res['attributes'].keys())}")
                if 'response' in test_res['attributes']:
                    print(f"\n   ✅ Response found in context!")
                    print(f"   Value: {test_res['attributes']['response']}")
                else:
                    print(f"\n   ❌ Response NOT in attributes")

print("\n6. Testing expression evaluation...")
test_expr = "resource.naga_completion.test.attributes.response"
result = evaluator.resolve_value(f"${{{test_expr}}}", context)
print(f"   Expression: {test_expr}")
print(f"   Result: {result}")

print("\n" + "="*60)
