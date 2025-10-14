# Experiment Results

**Experiment:** llm-comparison-naga.aicl
**Timestamp:** 2025-10-14 17:12:05
**Status:** ✅ Complete

---

## test_status

### step_1_load_data

✅ Loaded standards, code, and design docs

### step_2_claude_sonnet

✅ Claude 3.5 Sonnet analysis complete

### step_3_claude_haiku

✅ Claude 3 Haiku analysis complete

### step_4_gpt4o_mini

✅ GPT-4o-mini analysis complete

### step_5_judge

✅ Claude 3.5 Sonnet judge evaluation complete

---

## claude_sonnet_response

**Description:** Claude 3.5 Sonnet's analysis (flagship model)

### model

claude-3-5-sonnet

### response

${resource.naga_completion.claude_sonnet_analysis.response}

### usage

${resource.naga_completion.claude_sonnet_analysis.usage}

---

## claude_haiku_response

**Description:** Claude 3 Haiku's analysis (fast & cheap)

### model

claude-3-haiku

### response

${resource.naga_completion.claude_haiku_analysis.response}

### usage

${resource.naga_completion.claude_haiku_analysis.usage}

---

## gpt4o_mini_response

**Description:** GPT-4o-mini's analysis (OpenAI's efficient model)

### model

gpt-4o-mini

### response

${resource.naga_completion.gpt4o_mini_analysis.response}

### usage

${resource.naga_completion.gpt4o_mini_analysis.usage}

---

## judge_evaluation

**Description:** Comprehensive comparison of all three LLMs

### judge

Claude 3.5 Sonnet

### evaluation

${resource.naga_completion.claude_judge.response}

### usage

${resource.naga_completion.claude_judge.usage}

---

## test_summary

```
🔬 LLM Comparison Test Complete (via Naga API)

This test compared three LLMs on the same weighted RAG task:

**Models Tested:**
1. Claude 3.5 Sonnet (Anthropic flagship)
2. Claude 3 Haiku (Anthropic fast/cheap)
3. GPT-4o-mini (OpenAI efficient)

**Task:**
Analyze how to add a new provider to Terramiso using priority-weighted context:
- CRITICAL: Architecture Standards (weight: 2.0)
- HIGH: Code Implementation (weight: 1.5)
- MEDIUM: Design Docs (weight: 1.0)

**Judge:**
Claude 3.5 Sonnet evaluated all responses on:
- Accuracy
- Completeness
- Standards Compliance
- Priority Adherence
- Clarity
- Code Examples

**Key Questions Answered:**
1. Which LLM best follows priority weighting?
2. Which LLM provides most accurate implementation details?
3. Which LLM gives best code examples?
4. Which LLM offers best value (quality/cost)?
5. Which LLM is best for production RAG with weighted context?

See judge_evaluation output for detailed comparison and winner.
```

---

## cost_comparison

**Description:** Estimated costs for this comparison

### note

Actual costs available in usage metrics above

### claude_sonnet

~$0.003/1K input, $0.015/1K output

### claude_haiku

~$0.00025/1K input, $0.00125/1K output (5-10x cheaper)

### gpt4o_mini

~$0.00015/1K input, $0.0006/1K output (cheapest)

---

