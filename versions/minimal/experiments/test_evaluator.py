#!/usr/bin/env python3
import sys
sys.path.insert(0, '/app/src')
sys.path.insert(0, '/app')

from aicl.core.engine import AICLEngine
from aicl.evaluator import HCLEvaluator

engine = AICLEngine(config_path='experiments/test_response_output.aicl')
engine.run()

evaluator = HCLEvaluator(engine.state_manager, engine.parsed_config)
context = evaluator.build_context()

print("\n" + "="*60)
print("Testing different paths to access response")
print("="*60 + "\n")

paths = [
    'resource.naga_completion.hello.response',
    'resource.naga_completion.hello.attributes.response',
]

for path in paths:
    expr = "${" + path + "}"
    result = evaluator.resolve_value(expr, context)
    print(f"{path}")
    print(f"  Result: {result}\n")
