#!/bin/bash
# Baseline Test Runner with Formatted Output

echo "╔════════════════════════════════════════════════════════════════════╗"
echo "║           TERRAMISO BASELINE TEST SUITE                            ║"
echo "╚════════════════════════════════════════════════════════════════════╝"
echo ""
echo "📅 Test Run: $(date '+%Y-%m-%d %H:%M:%S')"
echo ""
echo "🔬 Running baseline tests..."
echo ""

# Run the test and capture output
OUTPUT=$(docker compose run --rm tofu-aicl python3 run.py experiments/baseline_test.aicl 2>&1)

# Parse results
DOCS_PASS=$(echo "$OUTPUT" | grep -c "test_docs.*created successfully" || echo "0")
CODE_PASS=$(echo "$OUTPUT" | grep -c "test_code.*created successfully" || echo "0")
CHUNKS_PASS=$(echo "$OUTPUT" | grep -c "test_chunks.*created successfully" || echo "0")
LLM_PASS=$(echo "$OUTPUT" | grep -c "test_llm.*created successfully" || echo "0")

# Calculate totals
TOTAL_TESTS=4
PASSED=$((DOCS_PASS + CODE_PASS + CHUNKS_PASS + LLM_PASS))
FAILED=$((TOTAL_TESTS - PASSED))
HEALTH=$((PASSED * 100 / TOTAL_TESTS))

# Display matrix
echo "┌────────────────────────────────────────────────────────────────────┐"
echo "│ PROVIDER        │ TEST                      │ STATUS   │ CATEGORY  │"
echo "├────────────────────────────────────────────────────────────────────┤"

# Test 1: File Loader - Docs
if [ "$DOCS_PASS" = "1" ]; then
    echo "│ file_loader     │ Load markdown docs        │ ✅ PASS  │ File I/O  │"
else
    echo "│ file_loader     │ Load markdown docs        │ ❌ FAIL  │ File I/O  │"
fi

# Test 2: File Loader - Code
if [ "$CODE_PASS" = "1" ]; then
    echo "│ file_loader     │ Load Python code          │ ✅ PASS  │ File I/O  │"
else
    echo "│ file_loader     │ Load Python code          │ ❌ FAIL  │ File I/O  │"
fi

# Test 3: Text Splitter
if [ "$CHUNKS_PASS" = "1" ]; then
    echo "│ text_splitter   │ Chunk text                │ ✅ PASS  │ Text Proc │"
else
    echo "│ text_splitter   │ Chunk text                │ ❌ FAIL  │ Text Proc │"
fi

# Test 4: Naga LLM
if [ "$LLM_PASS" = "1" ]; then
    echo "│ naga            │ LLM completion            │ ✅ PASS  │ AI/LLM    │"
else
    echo "│ naga            │ LLM completion            │ ❌ FAIL  │ AI/LLM    │"
fi

echo "└────────────────────────────────────────────────────────────────────┘"
echo ""

# Summary
echo "╔════════════════════════════════════════════════════════════════════╗"
echo "║                            SUMMARY                                 ║"
echo "╚════════════════════════════════════════════════════════════════════╝"
echo ""
echo "  Total Tests:        $TOTAL_TESTS"
echo "  Passed:             $PASSED ✅"
echo "  Failed:             $FAILED"
echo "  Health:             $HEALTH%"
echo ""

# Provider summary
FILE_LOADER_TESTS=$((DOCS_PASS + CODE_PASS))
if [ "$FILE_LOADER_TESTS" = "2" ]; then
    echo "  ✅ file_loader       2/2 tests passed"
else
    echo "  ⚠️  file_loader       $FILE_LOADER_TESTS/2 tests passed"
fi

if [ "$CHUNKS_PASS" = "1" ]; then
    echo "  ✅ text_splitter     1/1 tests passed"
else
    echo "  ⚠️  text_splitter     0/1 tests passed"
fi

if [ "$LLM_PASS" = "1" ]; then
    echo "  ✅ naga              1/1 tests passed"
else
    echo "  ⚠️  naga              0/1 tests passed"
fi

echo ""

# Overall status
if [ "$PASSED" = "$TOTAL_TESTS" ]; then
    echo "  🎉 ══════════════════════════════════════════════════════════════"
    echo "     ALL SYSTEMS OPERATIONAL - Ready for production!"
    echo "  ════════════════════════════════════════════════════════════════"
elif [ "$PASSED" -gt "0" ]; then
    echo "  ⚠️  ══════════════════════════════════════════════════════════════"
    echo "     PARTIAL FUNCTIONALITY - Some providers need attention"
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
    echo "   ✅ All providers validated - system is healthy"
    echo "   ✅ Safe to run production experiments"
    echo "   ✅ All core functionality is operational"
else
    echo "   ⚠️  Review failed tests above"
    echo "   ⚠️  Check provider configurations"
    echo "   ⚠️  Verify API keys in .env file"
fi

echo ""
echo "══════════════════════════════════════════════════════════════════════"

# Exit with appropriate code
if [ "$PASSED" = "$TOTAL_TESTS" ]; then
    exit 0
else
    exit 1
fi
