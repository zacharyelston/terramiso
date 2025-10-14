# Naga API LLM Comparison Test - Status

## Created Test File

**File**: `experiments/llm-comparison-naga.aicl`

This test compares 3 LLMs using Naga API as the host:
1. Claude 3.5 Sonnet (flagship)
2. Claude 3 Haiku (fast/cheap)
3. GPT-4o-mini (OpenAI efficient)

With Claude 3.5 Sonnet as the judge.

## Current Issue

The test fails with:
```
ERROR: The 'anthropic/claude-3.5-sonnet' model was not found.
Make sure you are using the correct endpoint and model name.
```

## Root Cause

The Naga API at `https://api.naga.ac/v1` doesn't recognize the model names we're using.

## What We Know

1. ✅ `NAGA_API_KEY` is set in `.env`
2. ✅ Naga provider is connecting to `https://api.naga.ac/v1/chat/completions`
3. ❌ Model names like `anthropic/claude-3.5-sonnet` are not recognized

## Solution Needed

You need to find out what model names Naga API actually supports. Try one of these:

### Option 1: Check Naga Documentation
Visit Naga's documentation or dashboard to see available models.

### Option 2: Contact Naga Support
Ask them: "What are the correct model identifiers for your `/v1/chat/completions` endpoint?"

### Option 3: Test Different Model Name Formats

The Naga API might use different formats:
- `claude-3-5-sonnet` (without provider prefix)
- `claude-3.5-sonnet` (with dots)
- `claude-sonnet-3.5` (different order)
- Or completely custom names like `naga-claude-sonnet`

## Quick Test Script

Create a test to try different model names:

```bash
# Test with curl
curl -X POST https://api.naga.ac/v1/chat/completions \
  -H "Authorization: Bearer $NAGA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "claude-3-5-sonnet",
    "messages": [{"role": "user", "content": "Hello"}],
    "max_tokens": 10
  }'
```

Try these model names:
- `claude-3-5-sonnet`
- `claude-3.5-sonnet`
- `gpt-4o-mini`
- `gpt-4o`

## Alternative: Use OpenRouter Instead

If Naga doesn't support the models you need, you can:

1. Get an OpenRouter API key from https://openrouter.ai
2. Update `.env`:
   ```bash
   NAGA_API_KEY=sk-or-your-openrouter-key
   ```
3. Update `providers/naga/server.py` line 17:
   ```python
   self.base_url = "https://openrouter.ai/api/v1"
   ```

OpenRouter supports these models:
- `anthropic/claude-3.5-sonnet`
- `anthropic/claude-3-haiku`
- `openai/gpt-4o`
- `openai/gpt-4o-mini`
- `google/gemini-pro-1.5`

## Files Created

1. `experiments/llm-comparison-naga.aicl` - Main test (ready to run once model names are fixed)
2. `experiments/llm-comparison-test.aicl` - Multi-provider version (needs fixing)
3. `experiments/llm-comparison-gpt-judge.aicl` - GPT-only version (needs fixing)
4. `experiments/LLM_COMPARISON_README.md` - General documentation
5. `experiments/NAGA_TEST_STATUS.md` - This file

## Next Steps

1. **Find correct Naga model names** - Check docs or contact support
2. **Update the test file** - Replace model names with correct ones
3. **Run the test**:
   ```bash
   ./docker-run.sh test experiments/llm-comparison-naga.aicl
   ```
4. **Analyze results** - Judge will provide detailed comparison

## Expected Output (Once Working)

The judge will evaluate each LLM on:
- **Accuracy** (1-10): Cites actual code correctly?
- **Completeness** (1-10): Covers all steps?
- **Standards Compliance** (1-10): Follows architecture?
- **Priority Adherence** (1-10): Respects weighting?
- **Clarity** (1-10): Easy to follow?
- **Code Examples** (1-10): Concrete vs theoretical?

**Total**: XX/60 for each LLM

Plus:
- Winner declaration
- Detailed comparison
- Production recommendations
- Cost/value analysis
- Insights about LLM behavior with weighted context
