#!/bin/bash
# Extract essential parts of tofu-aicl to create minimal version

set -e

SOURCE="/Users/zacelston/code/tofu-aicl"
TARGET="/Users/zacelston/code/tofu-aicl-core"

echo "=================================="
echo "Extracting tofu-aicl Essentials"
echo "=================================="
echo

cd "$TARGET"

# Core engine
echo "✓ Copying core engine..."
mkdir -p src/aicl/core
cp -r "$SOURCE/src/aicl/core/"*.py src/aicl/core/
cp "$SOURCE/src/aicl/__init__.py" src/aicl/
cp "$SOURCE/src/aicl/parser.py" src/aicl/
cp "$SOURCE/src/aicl/evaluator.py" src/aicl/
cp "$SOURCE/src/aicl/planner.py" src/aicl/
cp "$SOURCE/src/aicl/executor.py" src/aicl/

# State management
echo "✓ Copying state management..."
mkdir -p src/aicl/state
cp "$SOURCE/src/aicl/state/"*.py src/aicl/state/

# CLI
echo "✓ Copying CLI..."
mkdir -p cli/commands cli/runners cli/utils
cp -r "$SOURCE/cli/"*.py cli/
cp -r "$SOURCE/cli/commands/"*.py cli/commands/
cp -r "$SOURCE/cli/runners/"*.py cli/runners/
cp -r "$SOURCE/cli/utils/"*.py cli/utils/ 2>/dev/null || true

# Tests
echo "✓ Copying tests..."
mkdir -p tests/unit tests/integration
cp "$SOURCE/tests/conftest.py" tests/
cp "$SOURCE/tests/README.md" tests/
cp -r "$SOURCE/tests/unit/"*.py tests/unit/
cp -r "$SOURCE/tests/integration/"*.py tests/integration/

# Docs (new external codebase docs)
echo "✓ Copying documentation..."
mkdir -p docs
cp "$SOURCE/docs/EXPERIMENT_BUILDER_GUIDE.md" docs/
cp "$SOURCE/docs/QUICK_START_EXTERNAL.md" docs/
cp "$SOURCE/docs/EXPERIMENT_STATUS.md" docs/
cp "$SOURCE/docs/EXTERNAL_CODEBASE_INDEX.md" docs/
cp "$SOURCE/README.md" docs/ORIGINAL_README.md

# Examples
echo "✓ Copying examples..."
mkdir -p experiments/examples experiments/self-review
cp "$SOURCE/experiments/examples/"*.aicl experiments/examples/ 2>/dev/null || true
cp "$SOURCE/experiments/examples/README.md" experiments/examples/
cp "$SOURCE/experiments/self-review/SIMPLE_TEST.md" experiments/self-review/ 2>/dev/null || true

# Config files
echo "✓ Copying configuration..."
cp "$SOURCE/pyproject.toml" .
cp "$SOURCE/.env.template" .
cp "$SOURCE/.gitignore" .
cp "$SOURCE/.dockerignore" .

# Docker
echo "✓ Copying Docker setup..."
cp "$SOURCE/Dockerfile" .
cp "$SOURCE/docker-compose.yml" .

# Simple runner
echo "✓ Copying runner..."
cp "$SOURCE/run.py" .

# Test file
echo "✓ Copying test file..."
cp "$SOURCE/test_simple.aicl" .

echo
echo "=================================="
echo "✅ Extraction Complete!"
echo "=================================="
echo
echo "Essential components:"
echo "  - Core engine (src/aicl/core/)"
echo "  - State management (src/aicl/state/)"
echo "  - CLI (cli/)"
echo "  - Tests (tests/)"
echo "  - Docs (docs/)"
echo "  - Docker setup"
echo "  - Examples"
echo
echo "Size comparison:"
du -sh "$SOURCE" "$TARGET" || true
echo
echo "Next: Test the extraction"
echo "  cd $TARGET"
echo "  ./TEST_EXTRACTION.sh"
