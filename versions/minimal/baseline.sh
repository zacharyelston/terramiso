#!/bin/bash
# Baseline Test Runner
# Runs the baseline test suite and displays formatted results

set -e

echo "🚀 Terramiso Baseline Test Suite"
echo ""

# Run the local baseline test
docker compose run --rm tofu-aicl python3 versions/minimal/run_baseline.py

# Run the RAG baseline test
docker compose run --rm tofu-aicl python3 versions/minimal/run_rag_baseline.py

echo ""
echo "✅ Full baseline suite complete!"
