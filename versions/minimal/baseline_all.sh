#!/bin/bash
# Comprehensive Baseline Test Runner - All 9 Providers

echo "╔════════════════════════════════════════════════════════════════════╗"
echo "║     TERRAMISO COMPREHENSIVE BASELINE TEST - ALL PROVIDERS          ║"
echo "╚════════════════════════════════════════════════════════════════════╝"
echo ""
echo "📅 Test Run: $(date '+%Y-%m-%d %H:%M:%S')"
echo ""
echo "🔬 Testing all 9 providers..."
echo ""

# Run the comprehensive test and capture output
OUTPUT=$(docker compose run --rm tofu-aicl python3 run.py experiments/baseline_all_providers.aicl 2>&1)

# Parse results for each provider
DOCS_PASS=$(echo "$OUTPUT" | grep -c "test_docs.*created successfully" || echo "0")
CODE_PASS=$(echo "$OUTPUT" | grep -c "test_code.*created successfully" || echo "0")
CHUNKS_PASS=$(echo "$OUTPUT" | grep -c "test_chunks.*created successfully" || echo "0")
NAGA_PASS=$(echo "$OUTPUT" | grep -c "test_naga.*created successfully" || echo "0")
OPENROUTER_PASS=$(echo "$OUTPUT" | grep -c "test_openrouter.*created successfully" || echo "0")
OPENAI_PASS=$(echo "$OUTPUT" | grep -c "test_openai.*created successfully" || echo "0")
AZURE_PASS=$(echo "$OUTPUT" | grep -c "test_azure.*created successfully" || echo "0")
PINECONE_PASS=$(echo "$OUTPUT" | grep -c "test_pinecone.*created successfully" || echo "0")
RAGIE_PASS=$(echo "$OUTPUT" | grep -c "test_ragie.*created successfully" || echo "0")
COMMAND_PASS=$(echo "$OUTPUT" | grep -c "test_command.*created successfully" || echo "0")

# Calculate totals
TOTAL_TESTS=10
PASSED=0
[ "$DOCS_PASS" = "1" ] && PASSED=$((PASSED + 1))
[ "$CODE_PASS" = "1" ] && PASSED=$((PASSED + 1))
[ "$CHUNKS_PASS" = "1" ] && PASSED=$((PASSED + 1))
[ "$NAGA_PASS" = "1" ] && PASSED=$((PASSED + 1))
[ "$OPENROUTER_PASS" = "1" ] && PASSED=$((PASSED + 1))
[ "$OPENAI_PASS" = "1" ] && PASSED=$((PASSED + 1))
[ "$AZURE_PASS" = "1" ] && PASSED=$((PASSED + 1))
[ "$PINECONE_PASS" = "1" ] && PASSED=$((PASSED + 1))
[ "$RAGIE_PASS" = "1" ] && PASSED=$((PASSED + 1))
[ "$COMMAND_PASS" = "1" ] && PASSED=$((PASSED + 1))
FAILED=$((TOTAL_TESTS - PASSED))
HEALTH=$((PASSED * 100 / TOTAL_TESTS))

# Display comprehensive matrix
echo "┌────────────────────────────────────────────────────────────────────────────┐"
echo "│ CATEGORY        │ PROVIDER          │ TEST                │ STATUS       │"
echo "├────────────────────────────────────────────────────────────────────────────┤"

# File I/O
if [ "$DOCS_PASS" = "1" ]; then
    echo "│ File I/O        │ file_loader       │ Load markdown       │ ✅ PASS      │"
else
    echo "│ File I/O        │ file_loader       │ Load markdown       │ ❌ FAIL      │"
fi

if [ "$CODE_PASS" = "1" ]; then
    echo "│ File I/O        │ file_loader       │ Load Python code    │ ✅ PASS      │"
else
    echo "│ File I/O        │ file_loader       │ Load Python code    │ ❌ FAIL      │"
fi

# Text Processing
if [ "$CHUNKS_PASS" = "1" ]; then
    echo "│ Text Processing │ text_splitter     │ Chunk text          │ ✅ PASS      │"
else
    echo "│ Text Processing │ text_splitter     │ Chunk text          │ ❌ FAIL      │"
fi

# LLM Providers
if [ "$NAGA_PASS" = "1" ]; then
    echo "│ LLM             │ naga              │ Completion          │ ✅ PASS      │"
else
    echo "│ LLM             │ naga              │ Completion          │ ❌ FAIL      │"
fi

if [ "$OPENROUTER_PASS" = "1" ]; then
    echo "│ LLM             │ openrouter        │ Query               │ ✅ PASS      │"
else
    echo "│ LLM             │ openrouter        │ Query               │ ❌ FAIL      │"
fi

if [ "$OPENAI_PASS" = "1" ]; then
    echo "│ LLM             │ openai            │ Direct completion   │ ✅ PASS      │"
else
    echo "│ LLM             │ openai            │ Direct completion   │ ❌ FAIL      │"
fi

if [ "$AZURE_PASS" = "1" ]; then
    echo "│ LLM             │ azure_openai      │ Azure completion    │ ✅ PASS      │"
else
    echo "│ LLM             │ azure_openai      │ Azure completion    │ ❌ FAIL      │"
fi

# Vector DB
if [ "$PINECONE_PASS" = "1" ]; then
    echo "│ Vector DB       │ pinecone          │ Upsert vectors      │ ✅ PASS      │"
else
    echo "│ Vector DB       │ pinecone          │ Upsert vectors      │ ❌ FAIL      │"
fi

# RAG
if [ "$RAGIE_PASS" = "1" ]; then
    echo "│ RAG             │ ragie             │ Query               │ ✅ PASS      │"
else
    echo "│ RAG             │ ragie             │ Query               │ ❌ FAIL      │"
fi

# System
if [ "$COMMAND_PASS" = "1" ]; then
    echo "│ System          │ command_assertion │ Execute command     │ ✅ PASS      │"
else
    echo "│ System          │ command_assertion │ Execute command     │ ❌ FAIL      │"
fi

echo "└────────────────────────────────────────────────────────────────────────────┘"
echo ""

# Summary
echo "╔════════════════════════════════════════════════════════════════════╗"
echo "║                            SUMMARY                                 ║"
echo "╚════════════════════════════════════════════════════════════════════╝"
echo ""
echo "  Total Providers:    9"
echo "  Total Tests:        $TOTAL_TESTS"
echo "  Passed:             $PASSED ✅"
echo "  Failed:             $FAILED"
echo "  Health:             $HEALTH%"
echo ""

# Provider category summary
FILE_LOADER=$((DOCS_PASS + CODE_PASS))
echo "  Provider Status by Category:"
echo ""
if [ "$FILE_LOADER" = "2" ]; then
    echo "    ✅ File I/O:        file_loader (2/2 tests)"
else
    echo "    ⚠️  File I/O:        file_loader ($FILE_LOADER/2 tests)"
fi

if [ "$CHUNKS_PASS" = "1" ]; then
    echo "    ✅ Text Processing: text_splitter (1/1 tests)"
else
    echo "    ⚠️  Text Processing: text_splitter (0/1 tests)"
fi

LLM_TOTAL=$((NAGA_PASS + OPENROUTER_PASS + OPENAI_PASS + AZURE_PASS))
echo ""
echo "    LLM Providers (4 total):"
if [ "$NAGA_PASS" = "1" ]; then
    echo "      ✅ naga (1/1 tests)"
else
    echo "      ⚠️  naga (0/1 tests)"
fi

if [ "$OPENROUTER_PASS" = "1" ]; then
    echo "      ✅ openrouter (1/1 tests)"
else
    echo "      ⚠️  openrouter (0/1 tests)"
fi

if [ "$OPENAI_PASS" = "1" ]; then
    echo "      ✅ openai (1/1 tests)"
else
    echo "      ⚠️  openai (0/1 tests)"
fi

if [ "$AZURE_PASS" = "1" ]; then
    echo "      ✅ azure_openai (1/1 tests)"
else
    echo "      ⚠️  azure_openai (0/1 tests)"
fi

echo ""
if [ "$PINECONE_PASS" = "1" ]; then
    echo "    ✅ Vector DB:       pinecone (1/1 tests)"
else
    echo "    ⚠️  Vector DB:       pinecone (0/1 tests)"
fi

if [ "$RAGIE_PASS" = "1" ]; then
    echo "    ✅ RAG:             ragie (1/1 tests)"
else
    echo "    ⚠️  RAG:             ragie (0/1 tests)"
fi

if [ "$COMMAND_PASS" = "1" ]; then
    echo "    ✅ System:          command_assertion (1/1 tests)"
else
    echo "    ⚠️  System:          command_assertion (0/1 tests)"
fi

echo ""

# Overall status
if [ "$PASSED" = "$TOTAL_TESTS" ]; then
    echo "  🎉 ══════════════════════════════════════════════════════════════"
    echo "     ALL 9 PROVIDERS OPERATIONAL - Full system validated!"
    echo "  ════════════════════════════════════════════════════════════════"
elif [ "$PASSED" -gt "5" ]; then
    echo "  ⚠️  ══════════════════════════════════════════════════════════════"
    echo "     MOSTLY OPERATIONAL - Some providers need attention"
    echo "  ════════════════════════════════════════════════════════════════"
elif [ "$PASSED" -gt "0" ]; then
    echo "  ⚠️  ══════════════════════════════════════════════════════════════"
    echo "     PARTIAL FUNCTIONALITY - Multiple providers need attention"
    echo "  ════════════════════════════════════════════════════════════════"
else
    echo "  ❌ ══════════════════════════════════════════════════════════════"
    echo "     SYSTEM FAILURE - Please check configuration"
    echo "  ════════════════════════════════════════════════════════════════"
fi

echo ""

# Next steps
echo "📋 Next Steps:"
if [ "$PASSED" = "$TOTAL_TESTS" ]; then
    echo "   ✅ All 9 providers validated - full system health"
    echo "   ✅ Safe to run complex multi-provider experiments"
    echo "   ✅ All categories operational (File I/O, Text, LLM, Vector, RAG, System)"
else
    echo "   ⚠️  Review failed tests above"
    echo "   ⚠️  Check API keys in .env file:"
    echo "      - NAGA_API_KEY (for naga)"
    echo "      - OPENROUTER_API_KEY (for openrouter)"
    echo "      - OPENAI_API_KEY (for openai)"
    echo "      - AZURE_OPENAI_API_KEY (for azure_openai)"
    echo "      - PINECONE_API_KEY (for pinecone)"
    echo "      - RAGIE_API_KEY (for ragie)"
fi

echo ""
echo "══════════════════════════════════════════════════════════════════════"

# Exit with appropriate code
if [ "$PASSED" = "$TOTAL_TESTS" ]; then
    exit 0
else
    exit 1
fi
