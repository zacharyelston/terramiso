# Provider Issue in tofu-aicl-core

**Status:** Providers not starting in subprocess mode

---

## Problem

When running experiments, providers are declared but not starting:

```
"provider.count": 0,
"provider.mode": "subprocess"
```

Error: `Provider 'loader' not found for resource 'codebase'`

---

## Root Cause

The provider infrastructure expects providers to start as subprocesses, but they're not being launched.

**Evidence:**
1. Provider configs exist: `file_loader`, `naga`, `command` all present in `providers/`
2. Provider loader finds them: `loader.list_all()` returns all providers
3. Parsed config is correct: `{'loader': {'source': 'aicl/file_loader'}}`
4. But subprocess count = 0 (no providers actually start)

---

## What Works

✅ Provider configuration loading  
✅ Provider discovery  
✅ Config parsing  
✅ Resource type matching  

## What Doesn't Work

❌ Provider subprocess startup  
❌ Provider registration with executor  
❌ Resource execution  

---

## Comparison

### Working (tofu-aicl original)
- Full provider infrastructure
- Providers start as subprocesses
- gRPC communication works

### Not Working (tofu-aicl-core)
- Same provider code copied
- Same config files
- Providers don't start

---

## Hypothesis

The issue is likely in the provider startup logic in `engine.py` or `executor.py`. The subprocess mode initialization isn't actually launching the provider processes.

---

## Workaround

Until providers work, use Python scripts directly:

```python
# Instead of .aicl file
from pathlib import Path

# Load code
files = list(Path("src/aicl").rglob("*.py"))

# Analyze
print(f"Found {len(files)} files")
```

---

## Next Steps

1. Debug provider subprocess startup in `engine.py`
2. Check if provider server.py files are executable
3. Verify gRPC port allocation
4. Test provider startup manually

---

## Files Involved

- `src/aicl/core/engine.py` - Provider initialization
- `src/aicl/executor.py` - Provider lookup
- `providers/file_loader/server.py` - Provider server
- `v2/config/provider_loader.py` - Provider discovery

---

## Status

**tofu-aicl-core is functional for:**
- Learning AICL concepts
- Reading documentation
- Running unit tests
- Understanding architecture

**Not yet functional for:**
- Running `.aicl` experiments
- Provider-based workflows
- Self-healing RAG tests

**Recommendation:** Use original tofu-aicl for provider-based experiments until this is resolved.
