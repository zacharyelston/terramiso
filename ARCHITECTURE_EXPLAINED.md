# Terramiso Architecture Explained

## 🎯 The Core Design

Terramiso is a **declarative AI infrastructure framework** that works like Terraform, but for AI workflows.

---

## How It Works Today (Replit)

### Current Architecture (Subprocess Mode)

```
┌─────────────────────────────────────────────────────┐
│  Your Machine (Replit)                              │
│                                                      │
│  ┌──────────────────────────────────────────────┐  │
│  │  Main Engine (run.py)                        │  │
│  │  - Reads .aicl config                        │  │
│  │  - Parses HCL                                │  │
│  │  - Plans execution                           │  │
│  │  - Starts providers as Python subprocesses   │  │
│  └──────────────────────────────────────────────┘  │
│           │                                          │
│           │ Starts subprocesses                      │
│           ↓                                          │
│  ┌─────────────────────────────────────────────┐   │
│  │  Provider: file_loader (port 50056)         │   │
│  │  Provider: naga (port 50052)                │   │
│  │  Provider: ragie (port 50053)               │   │
│  │  Provider: pinecone (port 50054)            │   │
│  └─────────────────────────────────────────────┘   │
│           ↑                                          │
│           │ gRPC calls (localhost:5005X)             │
│           │                                          │
│  ┌──────────────────────────────────────────────┐  │
│  │  Executor                                    │  │
│  │  - Calls providers via gRPC                  │  │
│  │  - Manages resource lifecycle                │  │
│  └──────────────────────────────────────────────┘  │
│                                                      │
└─────────────────────────────────────────────────────┘
```

**Key Point:** Everything runs on **one machine** with Python installed.

**Environment Variable:**
```bash
AICL_SUBPROCESS_MODE=true  # Default in Replit
```

---

## What We Need: Docker Mode

### Target Architecture (Containerized)

```
┌─────────────────────────────────────────────────────────────┐
│  Docker Network: terramiso-network                          │
│                                                              │
│  ┌────────────────────────────────────────────────────┐    │
│  │  Container: terramiso-engine                       │    │
│  │  - Runs run.py                                     │    │
│  │  - Reads .aicl config from volume                  │    │
│  │  - Connects to providers via Docker hostnames      │    │
│  └────────────────────────────────────────────────────┘    │
│           │                                                  │
│           │ gRPC calls via Docker network                   │
│           ↓                                                  │
│  ┌────────────────────────────────────────────────────┐    │
│  │  Container: provider-file-loader                   │    │
│  │  Hostname: provider-file-loader                    │    │
│  │  Port: 50051 (internal)                            │    │
│  └────────────────────────────────────────────────────┘    │
│                                                              │
│  ┌────────────────────────────────────────────────────┐    │
│  │  Container: provider-naga                          │    │
│  │  Hostname: provider-naga                           │    │
│  │  Port: 50051 (internal)                            │    │
│  └────────────────────────────────────────────────────┘    │
│                                                              │
│  ┌────────────────────────────────────────────────────┐    │
│  │  Container: provider-ragie                         │    │
│  │  Hostname: provider-ragie                          │    │
│  │  Port: 50051 (internal)                            │    │
│  └────────────────────────────────────────────────────┘    │
│                                                              │
└─────────────────────────────────────────────────────────────┘
         ↑
         │ Volume mounts
         │
┌────────────────────────────┐
│  Host Machine              │
│  - experiments/            │
│  - .env (API keys)         │
│  - results/                │
└────────────────────────────┘
```

**Key Point:** Each component runs in **its own container**, no Python needed on host.

**Environment Variable:**
```bash
AICL_SUBPROCESS_MODE=false  # For Docker mode
```

---

## The Smart Part: Code Already Supports Both!

### In `engine.py` (line 20):
```python
USE_SUBPROCESS_MODE = os.getenv("AICL_SUBPROCESS_MODE", "true").lower() == "true"
```

### Two Execution Paths:

**Path 1: Subprocess Mode** (lines 82-155)
- Starts Python processes directly
- Connects to `localhost:5005X`
- Used in Replit

**Path 2: Docker Mode** (lines 156-220)
- Starts Docker containers
- Connects to `provider-name:50051`
- Used in containerized deployments

---

## What's Missing for Portability

### ❌ Current Problem:
```bash
# User downloads terramiso
git clone <repo>
cd terramiso

# User tries to run
python3 run.py experiment.aicl

# ❌ FAILS: "ModuleNotFoundError: No module named 'hcl2'"
# User must install Python dependencies manually
```

### ✅ Solution with Docker:
```bash
# User downloads terramiso
git clone <repo>
cd terramiso

# User runs with Docker (no Python needed!)
docker-compose up

# ✅ WORKS: Everything runs in containers
```

---

## What We Need to Create

### 1. **docker-compose.yml** - Orchestration File

**Purpose:** Tell Docker how to start and connect all containers

```yaml
services:
  # Main engine
  terramiso:
    build: .
    volumes:
      - ./experiments:/app/experiments  # User's experiments
      - ./.env:/app/.env                # API keys
    environment:
      - AICL_SUBPROCESS_MODE=false      # Use Docker mode
    depends_on:
      - provider-naga
      - provider-ragie
    networks:
      - terramiso-network

  # Provider containers
  provider-naga:
    build:
      context: .
      dockerfile: providers/naga/Dockerfile
    networks:
      - terramiso-network
    environment:
      - NAGA_API_KEY=${NAGA_API_KEY}

  provider-ragie:
    # Similar setup...

networks:
  terramiso-network:
    driver: bridge
```

**What this does:**
- Starts all containers together
- Creates network so they can talk
- Mounts user's files into containers
- Passes environment variables (API keys)

---

### 2. **.env.example** - API Key Template

**Purpose:** Show users what API keys they need

```bash
# Copy this to .env and add your keys
OPENAI_API_KEY=sk-...
NAGA_API_KEY=...
RAGIE_API_KEY=...
PINECONE_API_KEY=...
```

---

### 3. **Simple Test Experiment**

**Purpose:** Verify everything works without complex dependencies

```hcl
# experiments/hello-world.aicl
provider "loader" {
  source = "aicl/file_loader"
}

resource "loader_files" "readme" {
  path = "README.md"
  aiclResourceName = "readme"
}

output "success" {
  value = "✅ Terramiso works!"
}
```

---

## The User Experience We Want

### Before (Requires Python Setup):
```bash
# Install Python 3.9+
# Install pip
pip install python-hcl2 docker grpcio grpcio-tools protobuf python-dotenv requests
# Set up environment
export PYTHONPATH=/path/to/terramiso/src
# Finally run
python3 run.py experiment.aicl
```

### After (Just Docker):
```bash
# Copy environment template
cp .env.example .env
# Edit .env with your API keys

# Run everything
docker-compose up

# That's it! ✅
```

---

## Why This Design Works

### 1. **Code Doesn't Change**
The engine already has both modes built in. We just need to:
- Set `AICL_SUBPROCESS_MODE=false`
- Provide Docker hostnames instead of localhost

### 2. **Providers Are Already Containerized**
We have Dockerfiles for 6 providers:
- ✅ `providers/naga/Dockerfile`
- ✅ `providers/file_loader/Dockerfile`
- ✅ `providers/pinecone/Dockerfile`
- ✅ `providers/openrouter/Dockerfile`
- ✅ `providers/command_assertion/Dockerfile`
- ✅ `providers/text_splitter/Dockerfile`

### 3. **Volume Mounts Give Access**
```yaml
volumes:
  - ./experiments:/app/experiments  # User's experiments
  - ./results:/app/results          # Output goes here
  - ./.env:/app/.env                # API keys
```

Users can:
- Add their own `.aicl` files to `experiments/`
- See results in `results/`
- Update API keys in `.env`

---

## Example: How a User Would Use It

### Step 1: Clone Repository
```bash
git clone https://github.com/your-org/terramiso.git
cd terramiso
```

### Step 2: Configure API Keys
```bash
cp .env.example .env
# Edit .env:
# NAGA_API_KEY=your-key-here
# RAGIE_API_KEY=your-key-here
```

### Step 3: Run Example
```bash
docker-compose up
```

**Output:**
```
✅ Starting provider containers...
✅ Provider 'naga' is running
✅ Provider 'ragie' is running
✅ Executing experiment...
✅ Success!
```

### Step 4: Run Their Own Experiment
```bash
# Create custom experiment
cat > experiments/my-experiment.aicl << 'EOF'
provider "naga" {
  source = "aicl/naga"
}

resource "naga_completion" "analysis" {
  model = "claude-3-5-sonnet"
  prompt = "Analyze this code..."
}
EOF

# Run it
docker-compose run terramiso python3 run.py experiments/my-experiment.aicl
```

---

## Summary: What's Needed

### 🔴 Critical (Must Create)
1. **`docker-compose.yml`** - Orchestrate all containers
2. **`.env.example`** - Template for API keys
3. **Simple test experiment** - Verify it works

### 🟡 Important (Should Create)
4. **README section** - "Quick Start with Docker"
5. **`docker-run.sh`** - Convenience script

### 🟢 Already Have
- ✅ Main Dockerfile
- ✅ Provider Dockerfiles (6 of them)
- ✅ Code that supports both modes
- ✅ gRPC provider system

---

## Key Insight

**This is NOT a code rewrite.** 

The system was **designed for this** from the start. We just need:
1. Configuration files (docker-compose.yml, .env.example)
2. Documentation (README updates)
3. A simple test to verify it works

**Estimated time:** 1-2 hours to create files and test.

**Result:** Anyone can download and run Terramiso without installing Python dependencies.
