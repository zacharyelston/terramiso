# Quick Commands Reference

## Verify the Fix

```bash
# Quick test - verify responses work
docker compose run --rm tofu-aicl bash experiments/quick_test.sh
# Expected: ✅ SUCCESS! Response found: Hello World
```

## Run Workflows

```bash
# Single persona (fastest)
docker compose run --rm tofu-aicl python3 run.py experiments/test_single_persona.aicl

# Quick workflow - 3 personas (~30 seconds)
docker compose run --rm tofu-aicl python3 run.py experiments/n1n_quick_workflow.aicl

# Full workflow - 14 personas (~2-3 minutes)
docker compose run --rm tofu-aicl python3 experiments/run_full_n1n_workflow.py
```

## Extract Responses

```bash
# View PM response
docker compose run --rm tofu-aicl python3 -c "
import json
with open('terraform.tfstate.d/default-exp.tfstate') as f:
    state = json.load(f)
print(state['resources']['naga_completion-pm']['attributes']['response'])
"

# View all responses
docker compose run --rm tofu-aicl bash -c "
python3 << 'EOF'
import json
with open('terraform.tfstate.d/default-exp.tfstate') as f:
    state = json.load(f)
for key in state['resources']:
    if 'naga_completion' in key:
        resp = state['resources'][key]['attributes'].get('response', 'N/A')
        print(f'{key}: {resp[:100]}...')
EOF
"
```

## Check Response Files

```bash
# List all persona responses
ls -lh experiments/n1n_provider/responses/

# Read specific persona
cat experiments/n1n_provider/responses/01_pm_review.md

# Read all responses
for f in experiments/n1n_provider/responses/*.md; do
    echo "=== $f ==="
    cat "$f"
    echo ""
done
```

## Debug Commands

```bash
# Check if fix is applied
docker compose run --rm tofu-aicl grep -n "naga_completion" /app/providers/naga/server.py
# Should show line 76 with naga_completion in the list

# View state file structure
docker compose run --rm tofu-aicl python3 -c "
import json
with open('terraform.tfstate.d/default-exp.tfstate') as f:
    state = json.load(f)
print('Resources:', list(state['resources'].keys())[:5])
"

# Check resource attributes
docker compose run --rm tofu-aicl python3 -c "
import json
with open('terraform.tfstate.d/default-exp.tfstate') as f:
    state = json.load(f)
res = list(state['resources'].values())[0]
print('Attributes:', list(res.get('attributes', {}).keys()))
"
```

## Rebuild & Test

```bash
# Rebuild Docker image (after code changes)
docker compose build tofu-aicl

# Clear cache and rebuild
docker compose build --no-cache tofu-aicl

# Run test immediately after rebuild
docker compose build tofu-aicl && \
docker compose run --rm tofu-aicl bash experiments/quick_test.sh
```

## Development Workflow

```bash
# 1. Make changes to provider
vim providers/naga/server.py

# 2. Rebuild
docker compose build tofu-aicl

# 3. Test
docker compose run --rm tofu-aicl bash experiments/quick_test.sh

# 4. If works, run full workflow
docker compose run --rm tofu-aicl python3 experiments/run_full_n1n_workflow.py
```

## Baseline Tests

```bash
# Run all provider tests
docker compose run --rm tofu-aicl bash baseline_all.sh

# Run specific provider test
docker compose run --rm tofu-aicl python3 run.py experiments/tests/test_naga.aicl

# Parallel test execution
docker compose run --rm tofu-aicl python3 run_parallel_tests.py
```

## State Management

```bash
# View current state
docker compose run --rm tofu-aicl python3 -c "
import json
with open('terraform.tfstate.d/default-exp.tfstate') as f:
    state = json.load(f)
print(json.dumps(state, indent=2))
" | less

# Clear state (start fresh)
rm -f terraform.tfstate.d/default-exp.tfstate

# Backup state
cp terraform.tfstate.d/default-exp.tfstate \
   terraform.tfstate.d/default-exp.tfstate.backup
```

## Logs & Debugging

```bash
# View provider logs
docker compose run --rm tofu-aicl python3 run.py experiments/test_single_persona.aicl 2>&1 | grep -i "error\|debug"

# Check provider startup
docker compose run --rm tofu-aicl python3 run.py experiments/test_single_persona.aicl 2>&1 | grep -i "starting\|provider"

# Full verbose output
docker compose run --rm tofu-aicl python3 run.py experiments/test_single_persona.aicl 2>&1 | tee /tmp/debug.log
```

## Cost Tracking

```bash
# View costs for all resources
docker compose run --rm tofu-aicl python3 -c "
import json
with open('terraform.tfstate.d/default-exp.tfstate') as f:
    state = json.load(f)
total = 0
for key, res in state['resources'].items():
    if 'naga_completion' in key:
        cost = res['attributes'].get('cost', {}).get('total_usd', 0)
        total += cost
        print(f'{key}: \${cost:.6f}')
print(f'Total: \${total:.6f}')
"
```

## Performance Metrics

```bash
# View performance for all LLM calls
docker compose run --rm tofu-aicl python3 -c "
import json
with open('terraform.tfstate.d/default-exp.tfstate') as f:
    state = json.load(f)
for key, res in state['resources'].items():
    if 'naga_completion' in key:
        perf = res['attributes'].get('performance', {})
        print(f'{key}:')
        print(f'  Latency: {perf.get(\"latency_ms\", 0)}ms')
        print(f'  Tokens/sec: {perf.get(\"tokens_per_second\", 0)}')
"
```

## One-Liners

```bash
# Count persona responses
docker compose run --rm tofu-aicl python3 -c "import json; print(len([k for k in json.load(open('terraform.tfstate.d/default-exp.tfstate'))['resources'] if 'naga_completion' in k]))"

# Total tokens used
docker compose run --rm tofu-aicl python3 -c "import json; print(sum(r['attributes'].get('usage',{}).get('total_tokens',0) for r in json.load(open('terraform.tfstate.d/default-exp.tfstate'))['resources'].values() if 'naga_completion' in r.get('id','')))"

# Average response time
docker compose run --rm tofu-aicl python3 -c "import json; times=[r['attributes'].get('performance',{}).get('latency_ms',0) for r in json.load(open('terraform.tfstate.d/default-exp.tfstate'))['resources'].values() if 'naga_completion' in r.get('id','')]; print(f'{sum(times)/len(times):.0f}ms' if times else 'N/A')"
```

## Cleanup

```bash
# Remove all generated files
rm -rf experiments/n1n_provider/responses/*.md
rm -f terraform.tfstate.d/default-exp.tfstate

# Stop all containers
docker compose down

# Remove images (full cleanup)
docker compose down --rmi all
```

## Documentation

```bash
# View all documentation
ls -lh *.md experiments/personas/*.md

# Quick reference
cat experiments/personas/QUICK_REFERENCE.md

# Usage guide
cat experiments/personas/USAGE_GUIDE.md

# Session summary
cat SESSION_SUMMARY.md
```

---

**Pro Tip**: Add these to your shell aliases:

```bash
alias tm-test='docker compose run --rm tofu-aicl bash experiments/quick_test.sh'
alias tm-quick='docker compose run --rm tofu-aicl python3 run.py experiments/n1n_quick_workflow.aicl'
alias tm-full='docker compose run --rm tofu-aicl python3 experiments/run_full_n1n_workflow.py'
alias tm-rebuild='docker compose build tofu-aicl'
```
