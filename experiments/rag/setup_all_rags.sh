#!/bin/bash
# Setup all RAG systems for TofuMiso development

set -e

echo "========================================="
echo "TofuMiso RAG Setup"
echo "========================================="
echo ""

# Check if we're in the right directory
if [ ! -f "MIGRATION_PLAN.md" ]; then
    echo "Error: Must run from terramiso root directory"
    exit 1
fi

# Step 1: Create Pinecone index (if needed)
echo "Step 1: Creating Pinecone index..."
echo "Note: Run this manually if index doesn't exist:"
echo "  pinecone create-index tofumiso-source --dimension 1536 --metric cosine"
echo ""

# Step 2: Load Terramiso source
echo "Step 2: Loading Terramiso source code..."
docker compose run --rm tofu-aicl python3 run.py experiments/rag/setup_terramiso_source.aicl
echo "✅ Terramiso source loaded"
echo ""

# Step 3: Load OpenTofu source
echo "Step 3: Loading OpenTofu source code..."
docker compose run --rm tofu-aicl python3 run.py experiments/rag/setup_opentofu_source.aicl
echo "✅ OpenTofu source loaded"
echo ""

echo "========================================="
echo "RAG Setup Complete!"
echo "========================================="
echo ""
echo "Test with:"
echo "  docker compose run --rm tofu-aicl python3 run.py experiments/rag/query_for_outline.aicl \\"
echo "    -var='question=How should I implement ApplyResourceChange?' \\"
echo "    -var='outline_section=06-api-specifications'"
echo ""
