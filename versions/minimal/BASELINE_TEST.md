# Terramiso Baseline Test Suite

## Overview

The baseline test suite validates all core providers with simple operations and generates a status matrix showing system health. Run this test regularly to ensure all providers are operational.

## Quick Start

```bash
# Run the baseline test
./baseline_runner.sh
```

## What It Tests

The baseline test validates 4 core operations across 3 providers:

### 1. File Loader Provider (2 tests)
- **Test 1**: Load markdown documentation files
- **Test 2**: Load Python source code files

### 2. Text Splitter Provider (1 test)
- **Test 1**: Split text into chunks with overlap

### 3. Naga LLM Provider (1 test)
- **Test 1**: Execute LLM completion with GPT-4o-mini

## Expected Output

```
╔════════════════════════════════════════════════════════════════════╗
║           TERRAMISO BASELINE TEST SUITE                            ║
╚════════════════════════════════════════════════════════════════════╝

📅 Test Run: 2025-10-14 14:42:10

🔬 Running baseline tests...

┌────────────────────────────────────────────────────────────────────┐
│ PROVIDER        │ TEST                      │ STATUS   │ CATEGORY  │
├────────────────────────────────────────────────────────────────────┤
│ file_loader     │ Load markdown docs        │ ✅ PASS  │ File I/O  │
│ file_loader     │ Load Python code          │ ✅ PASS  │ File I/O  │
│ text_splitter   │ Chunk text                │ ✅ PASS  │ Text Proc │
│ naga            │ LLM completion            │ ✅ PASS  │ AI/LLM    │
└────────────────────────────────────────────────────────────────────┘

╔════════════════════════════════════════════════════════════════════╗
║                            SUMMARY                                 ║
╚════════════════════════════════════════════════════════════════════╝

  Total Tests:        4
  Passed:             4 ✅
  Failed:             0
  Health:             100%

  ✅ file_loader       2/2 tests passed
  ✅ text_splitter     1/1 tests passed
  ✅ naga              1/1 tests passed

  🎉 ══════════════════════════════════════════════════════════════
     ALL SYSTEMS OPERATIONAL - Ready for production!
  ════════════════════════════════════════════════════════════════
```

## Files

- **`experiments/baseline_test.aicl`** - The baseline test configuration
- **`baseline_runner.sh`** - Shell script that runs the test and formats output
- **`BASELINE_TEST.md`** - This documentation file

## When to Run

Run the baseline test:

1. **After initial setup** - Verify all providers are configured correctly
2. **Before major experiments** - Ensure system health before production runs
3. **After configuration changes** - Validate that changes didn't break anything
4. **During debugging** - Identify which providers are having issues
5. **In CI/CD pipelines** - Automated validation of deployments

## Exit Codes

- **0** - All tests passed (100% health)
- **1** - One or more tests failed

## Troubleshooting

### All Tests Failing

Check that Docker is running and containers can start:
```bash
docker compose ps
```

### File Loader Tests Failing

Verify that the `docs/` and `src/` directories exist and contain files:
```bash
ls -la docs/
ls -la src/
```

### Text Splitter Tests Failing

Check that the text_splitter provider is installed and accessible:
```bash
docker compose run --rm tofu-aicl ls -la providers/text_splitter/
```

### Naga LLM Tests Failing

1. Verify `NAGA_API_KEY` is set in `.env`:
   ```bash
   grep NAGA_API_KEY .env
   ```

2. Check that the API key is valid

3. Verify the model name is correct: `gpt-4o-mini-2024-07-18`

## Customization

### Adding More Tests

Edit `experiments/baseline_test.aicl` to add new provider tests:

```hcl
resource "new_provider_resource" "test_name" {
  # Your test configuration
  aiclResourceName = "test_name"
}
```

Then update `baseline_runner.sh` to parse the new test results.

### Changing Test Parameters

Modify the test configuration in `experiments/baseline_test.aicl`:

```hcl
# Example: Test more files
resource "loader_files" "test_docs" {
  path = "./docs"
  glob = "*.md"
  max_files = 10  # Changed from 3
  aiclResourceName = "test_docs"
}
```

## Integration with CI/CD

Add to your CI pipeline:

```yaml
# .github/workflows/test.yml
- name: Run Baseline Test
  run: |
    cd versions/minimal
    ./baseline_runner.sh
```

## Performance

- **Expected Runtime**: 5-10 seconds
- **API Calls**: 1 (LLM completion only)
- **Cost**: ~$0.0001 per run (GPT-4o-mini)

## Maintenance

The baseline test should be updated when:

1. New providers are added to the system
2. Core provider functionality changes
3. New critical operations need validation
4. API endpoints or model names change

## Support

If the baseline test consistently fails:

1. Check the detailed logs: `docker compose logs`
2. Verify environment variables in `.env`
3. Ensure all required providers are installed
4. Review provider-specific documentation

## Related Documentation

- [Main README](../../README.md)
- [Provider Documentation](../../outline/04-provider-system.md)
- [Docker Usage Guide](../../DOCKER_USAGE_GUIDE.md)
