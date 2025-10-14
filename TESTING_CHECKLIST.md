# Terramiso Container Testing Checklist

**Goal:** Verify current state and identify what's needed for containerization

---

## Phase 1: Current State Verification (No Changes)

### ✅ Test 1: Verify Dockerfile Builds
```bash
cd /Users/zacelston/code/terramiso
docker build -t terramiso:test .
```

**Expected Result:** Build succeeds
**What This Tests:** Dependencies install correctly, code copies properly
**Status:** 🔲 Not tested yet

---

### ✅ Test 2: Verify Provider Dockerfiles Build
```bash
# Test each provider with Dockerfile
docker build -f providers/command_assertion/Dockerfile -t terramiso-command:test .
docker build -f providers/file_loader/Dockerfile -t terramiso-file-loader:test .
docker build -f providers/naga/Dockerfile -t terramiso-naga:test .
docker build -f providers/openrouter/Dockerfile -t terramiso-openrouter:test .
docker build -f providers/pinecone/Dockerfile -t terramiso-pinecone:test .
docker build -f providers/text_splitter/Dockerfile -t terramiso-text-splitter:test .
```

**Expected Result:** All build successfully
**What This Tests:** Provider containers can be built
**Status:** 🔲 Not tested yet

---

### ✅ Test 3: Run Main Container (Standalone)
```bash
docker run --rm terramiso:test python3 -c "from aicl.core.engine import AICLEngine; print('✅ Import works')"
```

**Expected Result:** Import succeeds
**What This Tests:** Core engine is accessible in container
**Status:** 🔲 Not tested yet

---

### ✅ Test 4: Check What Experiments Exist
```bash
docker run --rm terramiso:test ls -la versions/minimal/
```

**Expected Result:** Shows available example experiments
**What This Tests:** Example files are copied into container
**Status:** 🔲 Not tested yet

---

## Phase 2: Identify Missing Pieces

### 🔍 Check 1: Do we have a simple test experiment?
```bash
ls -la /Users/zacelston/code/terramiso/versions/minimal/*.aicl
```

**What to look for:** A simple, self-contained test that doesn't need external providers

---

### 🔍 Check 2: What does the simplest experiment need?
```bash
cat /Users/zacelston/code/terramiso/versions/minimal/test_simple.aicl
```

**What to look for:** Which providers it requires

---

### 🔍 Check 3: Can we run without providers?
```bash
# Try to run a config that only uses core features
docker run --rm terramiso:test python3 run.py versions/minimal/test_simple.aicl
```

**Expected:** May fail if it needs providers, but we'll see the error
**What This Tests:** Whether subprocess provider discovery works in container

---

## Phase 3: Network Testing (After docker-compose.yml exists)

### 🔲 Test 5: Provider Containers Start
```bash
docker-compose up -d provider-file-loader
docker-compose logs provider-file-loader
```

**Expected Result:** Provider starts and listens on port 50051
**What This Tests:** Provider gRPC server works

---

### 🔲 Test 6: Main Container Can Reach Providers
```bash
docker-compose up -d
docker-compose exec terramiso ping provider-file-loader
```

**Expected Result:** Network connectivity works
**What This Tests:** Docker networking is configured correctly

---

### 🔲 Test 7: Full Integration Test
```bash
docker-compose run terramiso python3 run.py experiments/hello-world.aicl
```

**Expected Result:** Experiment runs successfully
**What This Tests:** End-to-end functionality

---

## Quick Diagnostic Commands

### Check if .env file exists
```bash
ls -la /Users/zacelston/code/terramiso/.env
```

### Check what's in pyproject.toml
```bash
cat /Users/zacelston/code/terramiso/pyproject.toml
```

### Check if proto files exist
```bash
ls -la /Users/zacelston/code/terramiso/proto/
```

### Check provider configurations
```bash
ls -la /Users/zacelston/code/terramiso/v2/
```

---

## Expected Findings

### ✅ Should Work (Already in place)
- Main Dockerfile builds
- Provider Dockerfiles build (6 of them)
- Core engine code is complete
- Proto definitions exist
- Dependencies are listed

### ⚠️ Likely Missing
- `docker-compose.yml` - Orchestration file
- `.env.example` - Environment template
- Simple test experiment that works standalone
- Documentation for Docker usage

### ❓ Unknown (Need to test)
- Does provider discovery work in containers?
- Do providers need to run as containers or can they be subprocess?
- What's the simplest working experiment we can test with?

---

## Test Execution Order

**Run these in order to diagnose the current state:**

1. **Test 1** - Build main container (validates Dockerfile)
2. **Check 1** - Find simplest experiment
3. **Check 2** - See what it needs
4. **Test 3** - Verify imports work
5. **Test 4** - Check experiments are copied
6. **Check 3** - Try to run simple experiment

**Stop here and evaluate results before proceeding to Phase 3**

---

## Success Criteria

### Minimum Viable Container
- ✅ Dockerfile builds without errors
- ✅ Core engine imports work
- ✅ Can run a simple experiment (even if it fails due to missing providers)
- ✅ Error messages are clear about what's missing

### Full Container Solution
- ✅ docker-compose orchestrates all services
- ✅ Providers run in separate containers
- ✅ Network connectivity works
- ✅ Experiments execute successfully
- ✅ Results are accessible on host

---

## Next Action

**START HERE:**
```bash
cd /Users/zacelston/code/terramiso
docker build -t terramiso:test .
```

Then report:
- ✅ Success or ❌ Failure
- Any error messages
- Build time
- Image size

This will tell us if the foundation is solid before we add orchestration.
