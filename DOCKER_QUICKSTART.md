# Docker Quick Start Guide

Get Terramiso running in **under 5 minutes** without installing Python dependencies.

---

## Prerequisites

- **Docker Desktop** or **Docker Engine** installed
- **Docker Compose v2+** (included with Docker Desktop)

Check your installation:
```bash
docker --version          # Should show 20.10+
docker compose version    # Should show 2.0+
```

---

## Quick Start (3 Steps)

### Step 1: Clone Repository
```bash
git clone <repository-url>
cd terramiso
```

### Step 2: Configure Environment (Optional for hello-world)
```bash
cp .env.example .env
# Edit .env and add your API keys (skip for hello-world test)
```

### Step 3: Run Hello World Test
```bash
./docker-run.sh hello
```

**Expected Output:**
```
🚀 Terramiso Docker Quick Start
================================
👋 Running hello-world test (no API keys required)...
🏗️  Building containers...
✅ Provider 'file_loader' is running
✅ Executing experiment...
✅ Terramiso is working! Successfully loaded README.md
✅ Done!
```

---

## Usage Examples

### Run Default Experiment
```bash
docker compose up
```

### Run Custom Experiment
```bash
./docker-run.sh test experiments/my-experiment.aicl
```

### Interactive Shell (Debugging)
```bash
./docker-run.sh shell
```

Inside the shell:
```bash
# Run experiments manually
python3 run.py experiments/hello-world.aicl

# Check provider connectivity
ping provider-naga

# View logs
ls -la /app/
```

### View Logs
```bash
./docker-run.sh logs
```

### Stop Services
```bash
./docker-run.sh down
```

### Clean Up Everything
```bash
./docker-run.sh clean
```

---

## Architecture

### Container Layout
```
┌─────────────────────────────────────────┐
│  Docker Network: terramiso-network      │
│                                         │
│  ┌───────────────────────────────────┐ │
│  │  terramiso-engine                 │ │
│  │  - Main orchestrator              │ │
│  │  - Reads .aicl configs            │ │
│  └───────────────────────────────────┘ │
│           │                             │
│           │ gRPC                        │
│           ↓                             │
│  ┌───────────────────────────────────┐ │
│  │  provider-file-loader             │ │
│  │  provider-naga                    │ │
│  │  provider-pinecone                │ │
│  │  provider-text-splitter           │ │
│  └───────────────────────────────────┘ │
└─────────────────────────────────────────┘
         ↑
         │ Volume Mounts
         │
┌────────────────────────────┐
│  Host Machine              │
│  - experiments/            │
│  - .env                    │
│  - results/                │
└────────────────────────────┘
```

### Volume Mounts
- `./experiments` → `/app/experiments` - Your custom experiments
- `./results` → `/app/results` - Output files
- `./.env` → `/app/.env` - API keys and configuration

---

## Configuration

### Environment Variables (.env)

**Required for most experiments:**
```bash
NAGA_API_KEY=your-key-here          # LLM access
PINECONE_API_KEY=your-key-here      # Vector storage
PINECONE_HOST_URL=https://...       # Pinecone index URL
```

**Optional providers:**
```bash
OPENAI_API_KEY=sk-...               # OpenAI embeddings
OPENROUTER_API_KEY=sk-or-...        # Multi-model access
RAGIE_API_KEY=...                   # RAG engine
```

### Provider Profiles

**Default providers** (always start):
- file_loader
- naga
- pinecone
- text_splitter

**Optional providers** (start with `--profile full`):
- openrouter
- command_assertion

```bash
docker compose --profile full up
```

---

## Creating Custom Experiments

### 1. Create Experiment File
```bash
cat > experiments/my-experiment.aicl << 'EOF'
terraform {
  required_providers {
    naga = {
      source = "aicl/naga"
    }
  }
}

provider "naga" {}

resource "naga_completion" "analysis" {
  model = "claude-3-5-sonnet"
  prompt = "Explain Docker in one sentence"
  max_tokens = 100
}

output "result" {
  value = resource.naga_completion.analysis.response
}
EOF
```

### 2. Run Your Experiment
```bash
./docker-run.sh test experiments/my-experiment.aicl
```

---

## Troubleshooting

### Issue: "Cannot connect to Docker daemon"
**Solution:** Start Docker Desktop or Docker service
```bash
# macOS/Windows: Start Docker Desktop
# Linux:
sudo systemctl start docker
```

### Issue: "Port already in use"
**Solution:** Stop conflicting services or change ports in docker-compose.yml
```bash
# Check what's using the port
lsof -i :50051

# Stop Terramiso containers
./docker-run.sh down
```

### Issue: "API key not found"
**Solution:** Check your .env file
```bash
# Verify .env exists
cat .env | grep API_KEY

# Make sure it's not .env.example
cp .env.example .env
# Edit .env with your keys
```

### Issue: "Provider not responding"
**Solution:** Check provider logs
```bash
docker compose logs provider-naga
docker compose logs provider-pinecone
```

### Issue: "Build fails"
**Solution:** Clean and rebuild
```bash
./docker-run.sh clean
./docker-run.sh build
```

---

## Advanced Usage

### Run Specific Providers Only
```bash
docker compose up provider-naga provider-file-loader
```

### Override Default Command
```bash
docker compose run terramiso python3 run.py experiments/custom.aicl
```

### Mount Additional Directories
Edit `docker-compose.yml`:
```yaml
volumes:
  - ./my-data:/app/data
  - ./my-configs:/app/configs
```

### Debug Provider Issues
```bash
# Start providers individually
docker compose up provider-naga

# Check provider health
docker compose exec provider-naga ps aux

# View provider logs
docker compose logs -f provider-naga
```

### Use Different Python Version
Edit `Dockerfile`:
```dockerfile
FROM python:3.11-slim  # Change version here
```

---

## Performance Tips

### 1. Use BuildKit for Faster Builds
```bash
export DOCKER_BUILDKIT=1
docker compose build
```

### 2. Cache Dependencies
Dependencies are cached in Docker layers. Only rebuild when needed:
```bash
# Just rebuild main app (fast)
docker compose build terramiso

# Rebuild everything (slow)
docker compose build --no-cache
```

### 3. Limit Resource Usage
Edit `docker-compose.yml`:
```yaml
services:
  terramiso:
    deploy:
      resources:
        limits:
          cpus: '2'
          memory: 4G
```

---

## Comparison: Docker vs Local

### Docker Mode (Recommended)
✅ No Python installation needed  
✅ Consistent environment  
✅ Easy to share  
✅ Isolated dependencies  
❌ Slightly slower startup  

### Local Mode (Advanced)
✅ Faster iteration  
✅ Direct file access  
❌ Requires Python 3.9+  
❌ Manual dependency management  

---

## Next Steps

1. ✅ Run hello-world test
2. 📝 Add your API keys to .env
3. 🧪 Try example experiments in `versions/minimal/`
4. 🚀 Create your own experiments in `experiments/`
5. 📚 Read the full documentation in `docs/`

---

## Getting Help

- **Documentation:** See `docs/` directory
- **Examples:** See `examples/` directory
- **Issues:** Check existing issues or create new one
- **Architecture:** Read `ARCHITECTURE_EXPLAINED.md`

---

## Summary

```bash
# Quick start (3 commands)
git clone <repo> && cd terramiso
cp .env.example .env
./docker-run.sh hello

# That's it! 🎉
```

**No Python installation required. Just Docker.**
