# Parallel Test Execution

## Overview

The parallel test runner executes provider tests **concurrently within a single Docker container** using Python's ThreadPoolExecutor. This provides significant speed improvements while using fewer resources than running multiple containers.

## Architecture

```
Single Docker Container
├── Main Thread (Progress Display)
└── Thread Pool (5 workers)
    ├── Worker 1: Running test_file_loader_docs.aicl
    ├── Worker 2: Running test_naga.aicl
    ├── Worker 3: Running test_pinecone.aicl
    ├── Worker 4: Running test_openai.aicl
    └── Worker 5: Running test_ragie.aicl
```

## Usage

```bash
cd versions/minimal

# Run with default 5 workers
python3 run_parallel_tests.py

# Run with custom worker count
PARALLEL_WORKERS=3 python3 run_parallel_tests.py
```

## Features

### ✅ Real-Time Progress
- Animated spinners showing running tests
- Live completion counter
- Category-grouped display
- Elapsed time tracking

### ✅ Concurrent Execution
- 5 tests run simultaneously by default
- Thread pool manages worker threads
- Queue-based task distribution

### ✅ Performance Metrics
- Total runtime
- Average time per test
- Speedup vs sequential
- Tests per second efficiency

## Test Files

Individual test files in `experiments/tests/`:
- `test_file_loader_docs.aicl` - File I/O test
- `test_file_loader_code.aicl` - File I/O test
- `test_text_splitter.aicl` - Text processing
- `test_naga.aicl` - LLM test
- `test_openrouter.aicl` - LLM test
- `test_openai.aicl` - LLM test
- `test_azure.aicl` - LLM test
- `test_pinecone.aicl` - Vector DB test
- `test_ragie.aicl` - RAG test
- `test_command.aicl` - System test

## Performance Comparison

| Method | Runtime | Concurrency | Resource Usage |
|--------|---------|-------------|----------------|
| **Sequential** | ~30s | 1 test at a time | Low |
| **Parallel (5 workers)** | ~24s | 5 tests at a time | Medium |
| **Parallel (10 workers)** | ~15s | 10 tests at a time | Higher |

## Live Progress Example

```
╔════════════════════════════════════════════════════════════════════╗
║   TERRAMISO PARALLEL BASELINE TEST - LIVE PROGRESS                ║
╚════════════════════════════════════════════════════════════════════╝

📅 Started: 15:02:03
⏱️  Elapsed: 12.3s
📊 Progress: 6/10 tests completed
🔄 Workers: 5 concurrent threads

File I/O:
  ✅ file_loader        Load markdown docs       
  ✅ file_loader        Load Python code         

LLM:
  ✅ naga               Naga completion          
  ⠹  openrouter         OpenRouter query         
  ⠹  openai             OpenAI completion        
  ⠹  azure_openai       Azure completion         

Vector DB:
  ✅ pinecone           Pinecone upsert          

Text Processing:
  ✅ text_splitter      Chunk text               
```

## Configuration

### Worker Count
Adjust based on your system resources:

```bash
# Conservative (low resource usage)
PARALLEL_WORKERS=3 python3 run_parallel_tests.py

# Balanced (default)
PARALLEL_WORKERS=5 python3 run_parallel_tests.py

# Aggressive (faster but more resources)
PARALLEL_WORKERS=10 python3 run_parallel_tests.py
```

### Timeout
Each test has a 30-second timeout. Tests that exceed this are marked as TIMEOUT.

## Benefits

1. **Faster Execution** - 1.2-2x speedup depending on worker count
2. **Resource Efficient** - Single container vs multiple containers
3. **Real-Time Feedback** - See progress as tests complete
4. **Better UX** - Animated spinners and live updates
5. **Flexible** - Adjust concurrency based on needs

## How It Works

1. **Test Queue** - All 10 tests are queued
2. **Thread Pool** - 5 worker threads pull from queue
3. **Concurrent Execution** - Each worker runs `docker compose run` for its test
4. **Progress Updates** - Main thread displays live status every 150ms
5. **Result Aggregation** - Results collected as tests complete
6. **Final Report** - Comprehensive summary with metrics

## Comparison with Shell Script

| Feature | Shell Script | Parallel Python |
|---------|-------------|-----------------|
| Execution | Sequential | Concurrent |
| Progress | Static | Live animated |
| Runtime | ~30s | ~24s |
| Feedback | End only | Real-time |
| Flexibility | Fixed | Configurable workers |

## Next Steps

- Adjust `PARALLEL_WORKERS` for your system
- Add more provider tests as needed
- Integrate into CI/CD pipeline
- Monitor performance metrics

The parallel test runner provides the best balance of speed, resource usage, and user experience! 🚀
