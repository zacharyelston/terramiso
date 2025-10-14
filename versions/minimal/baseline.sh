#!/bin/bash
# Baseline Test Runner
# Runs the baseline test suite and displays formatted results

set -e

echo "🚀 Terramiso Baseline Test Suite"
echo ""

# Run the baseline test
docker compose run --rm tofu-aicl python3 run_baseline.py

echo ""
echo "✅ Baseline test complete!"
