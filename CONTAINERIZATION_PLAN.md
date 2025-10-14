# Terramiso Containerization Plan

**Goal:** Enable anyone to run Terramiso experiments without installing Python dependencies on their host system.

**Current Status:** ✅ Code works perfectly in Replit (Python runtime environment)

**Target:** 🎯 Make it work in Docker containers on any system

---

## What We Have (Working in Replit)

### ✅ Core Components
- **Engine**: `src/aicl/` - Parser, Planner, Executor, Evaluator
- **Providers**: 9 providers (subprocess mode working)
- **Entry Point**: `run.py` - Simple CLI runner
- **Dependencies**: Listed in `pyproject.toml`
- **Configuration**: `.env` file with API keys

### ✅ Current Dockerfile
- Base: `python:3.9-slim`
- Installs dependencies via `pip install -e .`
- Copies all code
- Default CMD runs a test config

---

## What's Needed for Containerization

### 1. Docker Compose Configuration ⚠️ MISSING

**Why:** Orchestrate main app + provider containers + environment

**Create:** `docker-compose.yml`

```yaml
version: '3.8'

services:
  # Main AICL engine
  terramiso:
    build:
      context: .
      dockerfile: Dockerfile
    container_name: terramiso-engine
    env_file:
      - .env
    volumes:
      # Mount experiments directory for easy access
      - ./experiments:/app/experiments
      # Mount versions for examples
      - ./versions:/app/versions
      # Mount state directory for persistence
      - ./terraform.tfstate.d:/app/terraform.tfstate.d
    networks:
      - terramiso-network
    depends_on:
      - provider-file-loader
      - provider-naga
      - provider-ragie
      - provider-pinecone
    command: ["python3", "run.py", "experiments/test.aicl"]

  # Provider: File Loader
  provider-file-loader:
    build:
      context: .
      dockerfile: providers/file_loader/Dockerfile
    container_name: terramiso-file-loader
    networks:
      - terramiso-network
    ports:
      - "50056:50051"

  # Provider: Naga (LLM)
  provider-naga:
    build:
      context: .
      dockerfile: providers/naga/Dockerfile
    container_name: terramiso-naga
    env_file:
      - .env
    networks:
      - terramiso-network
    ports:
      - "50052:50051"

  # Provider: Ragie (RAG)
  provider-ragie:
    build:
      context: .
      dockerfile: providers/ragie/Dockerfile
    container_name: terramiso-ragie
    env_file:
      - .env
    networks:
      - terramiso-network
    ports:
      - "50053:50051"

  # Provider: Pinecone (Vector DB)
  provider-pinecone:
    build:
      context: .
      dockerfile: providers/pinecone/Dockerfile
    container_name: terramiso-pinecone
    env_file:
      - .env
    networks:
      - terramiso-network
    ports:
      - "50054:50051"

networks:
  terramiso-network:
    driver: bridge
```

---

### 2. Provider Dockerfiles for Subprocess Providers ⚠️ MISSING

**Providers without Dockerfiles:**
- `openai` (port 50051)
- `azure_openai` (port 50059)
- `ragie` (port 50053)

**Create:** `providers/ragie/Dockerfile`

```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Install dependencies
RUN pip install --no-cache-dir \
    grpcio==1.60.0 \
    grpcio-tools==1.60.0 \
    protobuf==4.25.1 \
    requests==2.31.0

# Copy proto files and generate code
COPY proto/ ./proto/
RUN python -m grpc_tools.protoc \
    -I. \
    --python_out=. \
    --grpc_python_out=. \
    proto/provider.proto

# Copy provider code
COPY providers/ragie/server.py .

EXPOSE 50051

CMD ["python", "server.py"]
```

**Similar for:** `openai` and `azure_openai`

---

### 3. Environment Configuration ✅ EXISTS (needs documentation)

**Current:** `.env` file with API keys

**Needed:** 
- Document required environment variables
- Create `.env.example` template
- Add to `.gitignore` if not already

**Create:** `.env.example`

```bash
# OpenAI API Key (for embeddings)
OPENAI_API_KEY=sk-...

# Naga API Key (for LLM access)
NAGA_API_KEY=...

# Ragie API Key (for RAG engine)
RAGIE_API_KEY=...

# Pinecone Configuration
PINECONE_API_KEY=...
PINECONE_HOST_URL=https://...

# OpenRouter API Key (optional)
OPENROUTER_API_KEY=sk-...

# Azure OpenAI (optional)
AZURE_OPENAI_API_KEY=...
AZURE_OPENAI_ENDPOINT=...
```

---

### 4. Provider Discovery Configuration ⚠️ NEEDS UPDATE

**Issue:** In Replit, providers run as subprocesses on localhost.
In Docker, providers run in separate containers with different hostnames.

**Current (subprocess mode):**
```python
# Connects to localhost:50051, localhost:50052, etc.
```

**Needed (Docker mode):**
```python
# Connects to provider-naga:50051, provider-ragie:50051, etc.
```

**Solution:** Environment variable for provider mode

**Add to `.env`:**
```bash
# Provider execution mode: subprocess or docker
AICL_PROVIDER_MODE=docker

# Provider hostnames (for docker mode)
PROVIDER_FILE_LOADER_HOST=provider-file-loader
PROVIDER_NAGA_HOST=provider-naga
PROVIDER_RAGIE_HOST=provider-ragie
PROVIDER_PINECONE_HOST=provider-pinecone
```

**Code already supports this via:** `v2/config/` provider configurations

---

### 5. Volume Mounts for Experiments 📁 NEEDED

**Why:** Users want to:
- Add their own `.aicl` experiments
- Access results/state
- Use their own data files

**Solution:** Mount directories in docker-compose (already shown above)

```yaml
volumes:
  - ./experiments:/app/experiments        # User experiments
  - ./versions:/app/versions              # Example experiments
  - ./terraform.tfstate.d:/app/terraform.tfstate.d  # State persistence
```

---

### 6. Quick Start Script ⚠️ MISSING

**Create:** `docker-run.sh`

```bash
#!/bin/bash
# Quick start script for Terramiso

set -e

echo "🚀 Starting Terramiso in Docker..."

# Check if .env exists
if [ ! -f .env ]; then
    echo "❌ .env file not found!"
    echo "📝 Copy .env.example to .env and add your API keys:"
    echo "   cp .env.example .env"
    exit 1
fi

# Build and start containers
docker-compose up --build

echo "✅ Terramiso is running!"
```

**Make executable:**
```bash
chmod +x docker-run.sh
```

---

### 7. Example Experiment ⚠️ NEEDS SIMPLE VERSION

**Create:** `experiments/hello-world.aicl`

```hcl
# Simple test to verify Terramiso works

provider "loader" {
  source = "aicl/file_loader"
}

resource "loader_files" "readme" {
  path = "README.md"
  aiclResourceName = "readme"
}

output "success" {
  value = "✅ Terramiso is working! Loaded README.md"
}
```

---

### 8. Documentation Updates 📚 NEEDED

**Update:** `README.md` - Add Docker quick start section

```markdown
## Quick Start with Docker

### Prerequisites
- Docker and Docker Compose installed
- API keys for providers you want to use

### Steps

1. **Clone the repository:**
   ```bash
   git clone <repo-url>
   cd terramiso
   ```

2. **Configure environment:**
   ```bash
   cp .env.example .env
   # Edit .env and add your API keys
   ```

3. **Run with Docker:**
   ```bash
   ./docker-run.sh
   ```

4. **Run a custom experiment:**
   ```bash
   docker-compose run terramiso python3 run.py experiments/your-experiment.aicl
   ```

### Without Docker (Local Python)
If you prefer to run locally:
```bash
pip install -e .
python3 run.py experiments/hello-world.aicl
```
```

---

## Testing Plan (No Code Changes)

### Test 1: Build Main Container
```bash
cd /Users/zacelston/code/terramiso
docker build -t terramiso:test .
```

**Expected:** ✅ Build succeeds

### Test 2: Build Provider Containers
```bash
docker build -f providers/naga/Dockerfile -t terramiso-naga:test .
docker build -f providers/file_loader/Dockerfile -t terramiso-file-loader:test .
```

**Expected:** ✅ Builds succeed

### Test 3: Run Simple Test
```bash
docker run --rm terramiso:test python3 run.py versions/minimal/test_simple.aicl
```

**Expected:** ⚠️ May fail if providers not running (expected)

### Test 4: Full Docker Compose (after creating docker-compose.yml)
```bash
docker-compose up --build
```

**Expected:** ✅ All containers start, experiment runs

---

## Summary: What's Needed

### 🔴 Critical (Must Have)
1. **`docker-compose.yml`** - Orchestrate all containers
2. **Provider Dockerfiles** - For openai, azure_openai, ragie (if using Docker mode)
3. **`.env.example`** - Template for API keys
4. **Provider host configuration** - Environment variables for Docker networking

### 🟡 Important (Should Have)
5. **`docker-run.sh`** - Quick start script
6. **Simple example** - `experiments/hello-world.aicl`
7. **README updates** - Docker quick start section

### 🟢 Nice to Have
8. **`.dockerignore`** - Optimize build context
9. **Health checks** - In docker-compose for providers
10. **Makefile** - Common commands (build, run, clean)

---

## Next Steps (In Order)

1. ✅ **Test current Dockerfile** - Verify it builds
2. 📝 **Create docker-compose.yml** - Basic orchestration
3. 📝 **Create .env.example** - Document required keys
4. 🧪 **Test with docker-compose** - Run hello-world experiment
5. 📝 **Create missing provider Dockerfiles** - If needed for Docker mode
6. 📝 **Update README.md** - Add Docker instructions
7. 🧪 **Test end-to-end** - Full experiment with all providers

---

## Current Status

**Working:** ✅ Replit (subprocess mode)
**Needed:** 🎯 Docker Compose setup for containerized deployment
**Blockers:** None - just need configuration files
**ETA:** ~2 hours to create all files and test

---

## Key Insight

**The code doesn't need to change!** 

The system already supports both subprocess and Docker modes via configuration. We just need to:
1. Create the Docker Compose orchestration
2. Document the environment variables
3. Provide simple examples

This is purely an **infrastructure and documentation task**, not a code change task.
