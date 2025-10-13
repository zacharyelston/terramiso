# Self-Healing RAG Experiments

Using tofu-aicl-core to test and heal itself using RAG + LLM judging.

---

## Experiments

### self-healing-rag.aicl

**Purpose:** Test AICL's ability to analyze and heal itself using RAG

**What it does:**
1. **Loads codebase** (RAG knowledge base)
2. **Loads docs** (RAG context)
3. **Loads tests** (RAG patterns)
4. **Runs tests** (pytest)
5. **Analyzes results** (LLM with RAG context)
6. **Judges quality** (scoring 0-100)

**Providers used:**
- `file_loader` - Load code/docs/tests
- `command` - Run pytest
- `naga` - LLM analysis & judging

---

## Quick Test

### Run in Docker

```bash
cd /Users/zacelston/code/tofu-aicl-core

# Run self-healing test
docker-compose run --rm tofu-aicl-test \
  python3 run.py experiments/self-healing-rag.aicl
```

### With Specific Test

```bash
docker-compose run --rm tofu-aicl-test \
  python3 run.py experiments/self-healing-rag.aicl \
  -var="target_test=tests/unit/test_evaluator.py"
```

---

## Expected Flow

### If Tests Pass ✅

```
1. Load RAG context (code + docs + tests)
2. Run tests → All pass
3. Analyze → "Tests working, here's coverage"
4. Judge → Score 90+ (good analysis)
5. Output → Summary of working tests
```

### If Tests Fail ❌

```
1. Load RAG context (code + docs + tests)
2. Run tests → Some fail
3. Analyze → "Found issue, here's fix based on RAG patterns"
4. Judge → Score fix quality (0-100)
5. Output → Fix proposal if score >= 80
```

---

## Output Example

```json
{
  "test_status": "Exit code: 0",
  "analysis": "All 19 tests passed. Coverage includes parser, evaluator, planner, and state manager...",
  "quality_score": {
    "total_score": 92,
    "breakdown": {
      "correctness": 38,
      "rag_utilization": 28,
      "code_quality": 18,
      "completeness": 8
    },
    "decision": "ACCEPT",
    "reasoning": "Excellent analysis using RAG context..."
  },
  "recommendation": "Review analysis above..."
}
```

---

## RAG Components

### Knowledge Base (Codebase)
```
src/aicl/
├── core/engine.py
├── parser.py
├── evaluator.py
├── planner.py
├── executor.py
├── observability.py
└── state/manager.py
```

### Context (Documentation)
```
docs/
├── EXPERIMENT_BUILDER_GUIDE.md
├── QUICK_START_EXTERNAL.md
├── EXPERIMENT_STATUS.md
└── EXTERNAL_CODEBASE_INDEX.md
```

### Patterns (Tests)
```
tests/
├── unit/test_parser.py
├── unit/test_evaluator.py
├── unit/test_planner.py
└── unit/test_state_manager.py
```

---

## How RAG is Used

### 1. Pattern Matching
LLM searches codebase for similar patterns:
```
"Find test patterns like the failing one"
→ Discovers similar working tests
→ Identifies differences
```

### 2. Documentation Reference
LLM queries docs for best practices:
```
"How should tests be structured?"
→ Finds guidelines in EXPERIMENT_BUILDER_GUIDE.md
→ Applies documented patterns
```

### 3. Code Context
LLM understands codebase structure:
```
"What modules exist?"
→ Sees parser, evaluator, planner
→ Understands dependencies
```

---

## Judging Criteria

### Correctness (40 pts)
- Identifies issue correctly?
- Fix addresses root cause?
- Will solution work?

### RAG Utilization (30 pts)
- Uses patterns from existing code?
- Follows documentation guidelines?

### Code Quality (20 pts)
- Clean and readable?
- Matches existing style?

### Completeness (10 pts)
- Actionable fix provided?
- Clear reasoning?

---

## Quality Gates

- **Score < 60**: Reject, needs major revision
- **Score 60-79**: Review carefully, may need tweaks
- **Score >= 80**: Accept, likely good fix
- **Score >= 90**: Excellent, high confidence

---

## Customization

### Test Different Files

```bash
# Test specific file
docker-compose run --rm tofu-aicl-test \
  python3 run.py experiments/self-healing-rag.aicl \
  -var="target_test=tests/unit/test_planner.py"
```

### Use Different Model

Edit `self-healing-rag.aicl`:
```hcl
resource "naga_completion" "analyze_tests" {
  model = "gpt-4"  # Instead of claude-3-5-sonnet
  ...
}
```

### Adjust Scoring

Edit judge prompt to change criteria weights.

---

## Troubleshooting

### Providers not found

```bash
# Check provider setup
docker-compose run --rm tofu-aicl-test \
  ls -la providers/
```

### Tests won't run

```bash
# Verify pytest works
docker-compose run --rm tofu-aicl-test \
  pytest tests/unit/ -v
```

### API keys missing

```bash
# Check .env file
cat .env | grep API_KEY
```

---

## Meta-Learning

This experiment demonstrates:
- ✅ AICL testing itself
- ✅ RAG for code understanding
- ✅ LLM-based analysis
- ✅ Quality judging (0-100)
- ✅ Self-healing capability

**The tool analyzes and fixes itself!** 🔄

---

## Next Steps

1. Run the experiment
2. Review judge scores
3. Apply fixes if score >= 80
4. Iterate and improve

See parent README.md for more context.
