# LLM Comparison Test Suite

## Overview

This directory contains experiments to compare different LLMs on weighted RAG tasks using the Terramiso framework.

## Test Files Created

### 1. `llm-comparison-test.aicl`
**Purpose**: Compare 3 different LLM providers (GPT-4, Claude, Gemini) with Claude as judge

**Models**:
- GPT-4o (OpenAI)
- Claude 3.5 Sonnet (Anthropic)  
- Gemini 1.5 Pro (Google)

**Judge**: Claude 3.5 Sonnet

**Status**: ⚠️ Requires correct OpenRouter model names

### 2. `llm-comparison-gpt-judge.aicl`
**Purpose**: Compare 3 GPT models with GPT-4o as judge

**Models**:
- GPT-4o (Latest flagship)
- GPT-4o-mini (Cost-effective)
- GPT-4 Turbo (Previous generation)

**Judge**: GPT-4o

**Status**: ⚠️ Requires correct OpenRouter model names

## Current Issue: OpenRouter Model Names

The tests are failing because the OpenRouter API model names don't match what we're using. The error messages show:

```
ERROR: The 'openai/gpt-4o' model was not found
ERROR: The 'anthropic/claude-3.5-sonnet' model was not found
```

## Solution Required

You need to:

1. **Check OpenRouter's available models**: Visit https://openrouter.ai/models to see the exact model names

2. **Update the `.env` file** with your OpenRouter API key:
   ```bash
   NAGA_API_KEY=sk-or-your-actual-openrouter-key-here
   ```

3. **Update model names** in the test files to match OpenRouter's format. Common formats might be:
   - `openai/gpt-4o-2024-08-06`
   - `anthropic/claude-3.5-sonnet-20241022`
   - `google/gemini-pro-1.5`

## How to Run (Once Fixed)

```bash
# Run the multi-provider comparison
./docker-run.sh test experiments/llm-comparison-test.aicl

# Run the GPT-only comparison  
./docker-run.sh test experiments/llm-comparison-gpt-judge.aicl
```

## Test Structure

Each test follows this pattern:

1. **Load Context** - Loads code, standards, and design docs
2. **Execute LLMs** - Runs 3 different LLMs with the same weighted prompt
3. **Judge Evaluation** - Uses one LLM to evaluate all responses
4. **Output Results** - Generates detailed comparison report

## Evaluation Criteria

Each LLM is scored 1-10 on:

1. **Accuracy** - Cites actual implementation details correctly
2. **Completeness** - Covers all necessary steps
3. **Standards Compliance** - Follows architectural patterns
4. **Priority Adherence** - Respects priority weighting (standards > code > docs)
5. **Clarity** - Easy to follow and actionable
6. **Code Examples** - Provides concrete code vs just theory

**Total**: XX/60

## Expected Output

The judge will provide:

- Detailed scores for each LLM
- Key strengths and weaknesses
- Winner declaration
- Recommendations for production RAG use
- Insights about how different LLMs handle weighted context

## Alternative: Use Direct API Calls

If OpenRouter continues to have issues, you could modify the tests to:

1. Use the OpenAI provider directly (requires OPENAI_API_KEY)
2. Use the Anthropic provider directly (requires ANTHROPIC_API_KEY)
3. Create separate provider instances for each vendor

## Files in This Directory

- `simple-dual-rag.aicl` - Original dual RAG demonstration (working)
- `dual-rag-codebase-analysis.aicl` - Full Pinecone-based RAG test
- `llm-comparison-test.aicl` - Multi-provider comparison (needs fixing)
- `llm-comparison-gpt-judge.aicl` - GPT-only comparison (needs fixing)
- `experiment_results.md` - Latest test results
- `README_DUAL_RAG.md` - Dual RAG strategy documentation
- `LLM_COMPARISON_README.md` - This file

## Next Steps

1. Get valid OpenRouter API key
2. Check https://openrouter.ai/models for correct model names
3. Update model names in the test files
4. Run the comparison tests
5. Analyze the judge's evaluation to determine which LLM is best for weighted RAG tasks

## Questions the Tests Answer

1. **Which LLM best follows priority weighting?**
   - Does it respect standards > code > docs hierarchy?

2. **Which LLM provides most accurate implementation details?**
   - Does it cite actual code correctly?

3. **Which LLM gives best code examples?**
   - Concrete vs theoretical responses?

4. **Which LLM is best for production RAG?**
   - Balancing accuracy, cost, and speed?

5. **How do different LLMs handle weighted context?**
   - Behavioral insights for RAG system design?
