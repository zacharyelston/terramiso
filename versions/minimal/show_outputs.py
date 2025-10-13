#!/usr/bin/env python3
"""Show experiment outputs after running."""

import sys
from pathlib import Path
from aicl.core.engine import AICLEngine

if len(sys.argv) < 2:
    print("Usage: python3 show_outputs.py <experiment.aicl>")
    sys.exit(1)

experiment_path = sys.argv[1]

print(f"\n{'='*60}")
print(f"Running: {experiment_path}")
print(f"{'='*60}\n")

# Run the experiment
engine = AICLEngine(config_path=experiment_path)
engine.run()

# Get outputs from parsed config
outputs = engine.parsed_config.get('output', [])

if not outputs:
    print("No outputs defined in experiment.")
    sys.exit(0)

print(f"\n{'='*60}")
print("EXPERIMENT OUTPUTS")
print(f"{'='*60}\n")

# Evaluate and print each output
from aicl.evaluator import HCLEvaluator
evaluator = HCLEvaluator(engine.state_manager, engine.parsed_config)
context = evaluator.build_context()

for output_block in outputs:
    for name, config in output_block.items():
        value_expr = config.get('value', '')
        try:
            resolved_value = evaluator.resolve_value(value_expr, context)
            print(f"📊 {name}:")
            print(f"{resolved_value}")
            print()
        except Exception as e:
            print(f"❌ {name}: Error - {e}")
            print()

print(f"{'='*60}\n")
