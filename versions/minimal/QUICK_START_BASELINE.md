# Baseline Test - Quick Start

## Run the Test

```bash
cd versions/minimal
./baseline_runner.sh
```

## Expected Result

```
✅ ALL SYSTEMS OPERATIONAL - Ready for production!
```

## What It Tests

| # | Provider | Test | Expected |
|---|----------|------|----------|
| 1 | file_loader | Load markdown docs | ✅ PASS |
| 2 | file_loader | Load Python code | ✅ PASS |
| 3 | text_splitter | Chunk text | ✅ PASS |
| 4 | naga | LLM completion | ✅ PASS |

## Troubleshooting

### ❌ Naga test failing?
```bash
# Check API key is set
grep NAGA_API_KEY .env

# Should show: NAGA_API_KEY=ng-...
```

### ❌ File loader tests failing?
```bash
# Verify directories exist
ls -la docs/ src/
```

### ❌ All tests failing?
```bash
# Check Docker is running
docker compose ps
```

## When to Run

- ✅ After initial setup
- ✅ Before major experiments
- ✅ After configuration changes
- ✅ During debugging
- ✅ In CI/CD pipelines

## Files

- `experiments/baseline_test.aicl` - Test configuration
- `baseline_runner.sh` - Test runner
- `BASELINE_TEST.md` - Full documentation

## Next Steps

Once baseline passes:
1. ✅ System is validated and healthy
2. ✅ Safe to run production experiments
3. ✅ All providers are operational

---

**Runtime**: ~5-10 seconds | **Cost**: ~$0.0001 | **Exit Code**: 0 = pass, 1 = fail
