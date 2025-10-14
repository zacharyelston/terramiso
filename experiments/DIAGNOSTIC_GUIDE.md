# Diagnostic Guide: Finding Correct Model Names

## The Problem

Your tests are failing with:
```
ERROR: The 'claude-3-5-sonnet' model was not found
```

This means the Naga API doesn't recognize these model names.

## Quick Diagnostic Test

Run this command to test your API directly:

```bash
# Test 1: Try to list available models
curl https://api.naga.ac/v1/models \
  -H "Authorization: Bearer $NAGA_API_KEY"

# Test 2: Try a simple completion with different model names
curl -X POST https://api.naga.ac/v1/chat/completions \
  -H "Authorization: Bearer $NAGA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "claude-3-5-sonnet",
    "messages": [{"role": "user", "content": "Say hello"}],
    "max_tokens": 10
  }'
```

## Try These Model Name Formats

Test each of these to see which works:

### Format 1: Simple names
- `claude-3-5-sonnet`
- `claude-3-haiku`
- `gpt-4o-mini`
- `gpt-4o`

### Format 2: With provider prefix
- `anthropic/claude-3-5-sonnet`
- `anthropic/claude-3-haiku`
- `openai/gpt-4o-mini`
- `openai/gpt-4o`

### Format 3: With version dates
- `anthropic/claude-3-5-sonnet-20241022`
- `openai/gpt-4o-2024-08-06`

### Format 4: Naga-specific names
- `naga-claude-sonnet`
- `naga-gpt4o`

## Check Your API Key Source

**Important Question**: Where did you get your `NAGA_API_KEY`?

### If from Naga.ai:
- Check their dashboard for available models
- Look for documentation on model names
- Contact their support

### If from OpenRouter:
- Your key should start with `sk-or-`
- You need to update the provider to use OpenRouter's endpoint
- Edit `providers/naga/server.py` line 17:
  ```python
  self.base_url = "https://openrouter.ai/api/v1"
  ```

### If from OpenAI directly:
- Your key should start with `sk-proj-` or `sk-`
- You should use the OpenAI provider instead
- Models: `gpt-4o`, `gpt-4o-mini`, `gpt-4-turbo`

## Solution Path 1: Use OpenRouter

If you want to test multiple models easily:

1. **Get OpenRouter API key**: https://openrouter.ai/keys
2. **Update `.env`**:
   ```bash
   NAGA_API_KEY=sk-or-v1-your-key-here
   ```
3. **Update provider endpoint** in `providers/naga/server.py`:
   ```python
   self.base_url = "https://openrouter.ai/api/v1"
   ```
4. **Use these model names**:
   - `anthropic/claude-3.5-sonnet`
   - `anthropic/claude-3-haiku`
   - `openai/gpt-4o-mini`
   - `openai/gpt-4o`
   - `google/gemini-pro-1.5`

## Solution Path 2: Use Direct Provider APIs

Create separate provider instances:

### For OpenAI models:
```bash
# In .env
OPENAI_API_KEY=sk-proj-your-key
```

### For Anthropic models:
```bash
# In .env
ANTHROPIC_API_KEY=sk-ant-your-key
```

Then create provider-specific test files.

## Quick Fix: Test with OpenRouter

The fastest way to get your test working:

```bash
# 1. Get OpenRouter key
# Visit: https://openrouter.ai/keys

# 2. Update .env
echo "NAGA_API_KEY=sk-or-v1-your-openrouter-key" >> .env

# 3. Update the provider endpoint
sed -i '' 's|https://api.naga.ac/v1|https://openrouter.ai/api/v1|' providers/naga/server.py

# 4. Update model names in the test
# (Already done - use anthropic/ and openai/ prefixes)

# 5. Run the test
./docker-run.sh test experiments/llm-comparison-naga.aicl
```

## What to Do Right Now

1. **Check your API key source**: Where did you get `NAGA_API_KEY`?
2. **Test the endpoint**: Run the curl commands above
3. **Choose a solution**: 
   - Use OpenRouter (easiest for multi-model testing)
   - Use direct provider APIs (more control)
   - Contact Naga support (if you have a real Naga account)

## Once You Know the Correct Model Names

Update them in:
- `experiments/llm-comparison-naga.aicl`

And run:
```bash
./docker-run.sh test experiments/llm-comparison-naga.aicl
```

The test structure is ready - we just need the right model identifiers!
