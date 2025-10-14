# Terramiso Repository Scope

**Purpose:** Core engine and essential documentation only  
**Parent Project:** tofu-aicl (full development repository)

---

## What Terramiso Contains

### ✅ Core Engine
- **Parser** - HCL configuration parsing
- **Evaluator** - Variable interpolation and expression resolution
- **Planner** - Dependency graph and topological sorting
- **Executor** - Resource provisioning and lifecycle
- **State Manager** - Persistent state tracking
- **Provider System** - gRPC provider architecture

### ✅ Essential Providers (9 total)
- `file_loader` - File system operations
- `command_assertion` - Shell command execution
- `text_splitter` - Text chunking
- `openai` - OpenAI embeddings
- `azure_openai` - Azure OpenAI embeddings
- `openrouter` - Multi-model LLM access
- `naga` - Universal LLM provider (multi-backend)
- `ragie` - RAG engine integration
- `pinecone` - Vector database operations

### ✅ Complete Documentation
- **Architecture Outline** (12 documents) - Full system design
- **User Guides** - Quick start, experiment builder, external codebase analysis
- **Development Guides** - CLI setup, Docker, contributing
- **Examples** - Reference implementations

### ✅ Essential Configuration
- Protocol buffers (gRPC definitions)
- Provider configurations
- Example configs
- Docker support

---

## What Terramiso Does NOT Contain

### ❌ Development & Testing Infrastructure
- Matrix experiment runners
- RAG testing frameworks
- Performance benchmarking tools
- LLM grading systems
- Comparison matrices

### ❌ Integration Examples
- Redmine/Redmica integration
- Self-assessment experiments
- Self-review systems
- CI/CD templates

### ❌ Advanced Documentation
- v2.1, v2.2, v2.3 specification versions
- Redmine workflows
- Integration validation reports
- Architecture refactor plans

### ❌ Development Artifacts
- Test results and logs
- Experiment outputs
- Performance reports
- Validation reports

---

## Repository Relationship

```
tofu-aicl (Development)
├── Core Engine ────────────┐
├── Providers ──────────────┤
├── Architecture Docs ──────┤──> Copied to ──> terramiso (Production)
├── User Guides ────────────┤
├── Dev Guides ─────────────┘
│
├── Matrix Experiments ─────┐
├── RAG Testing ────────────┤
├── Self-Assessment ────────┤──> Stays in ──> tofu-aicl only
├── Integration Examples ───┤
├── Performance Tools ──────┤
└── Development Artifacts ──┘
```

---

## Use Cases

### Use Terramiso When:
- ✅ Building production applications
- ✅ Deploying to production environments
- ✅ Need stable, tested core engine
- ✅ Want minimal dependencies
- ✅ Need comprehensive documentation
- ✅ Building on top of the framework

### Use tofu-aicl When:
- ✅ Developing new features
- ✅ Running experiments
- ✅ Testing integrations
- ✅ Benchmarking performance
- ✅ Contributing to the project
- ✅ Need development tools

---

## Sync Strategy

### What Gets Synced
1. **Core Engine** - Any bug fixes or improvements
2. **Essential Providers** - Provider updates and fixes
3. **Architecture Docs** - Design and specification updates
4. **User Guides** - Tutorial and guide improvements
5. **Dev Guides** - Setup and contribution updates

### What Stays Separate
1. **Experiments** - Development and testing experiments
2. **Integration Examples** - Specific integration code
3. **Testing Tools** - Matrix runners, benchmarks
4. **Development Artifacts** - Logs, reports, results

### Sync Frequency
- **Core Engine**: On stable releases
- **Documentation**: On significant updates
- **Providers**: On version releases
- **Guides**: As needed for clarity

---

## Version Management

### Terramiso Versions
- Track stable releases only
- Version tags match tofu-aicl stable releases
- No development branches

### tofu-aicl Versions
- Active development on multiple branches
- Feature branches for experiments
- Main branch for stable work
- Development artifacts in experiments/

---

## File Count Comparison

### Terramiso (Minimal)
```
~50 files total
├── Core engine: ~15 files
├── Providers: ~20 files
├── Documentation: ~20 files
└── Configuration: ~5 files
```

### tofu-aicl (Complete)
```
~500+ files total
├── Core engine: ~15 files
├── Providers: ~20 files
├── Documentation: ~100+ files
├── Experiments: ~200+ files
├── Tests: ~50+ files
└── Development tools: ~100+ files
```

---

## Maintenance

### Terramiso Maintenance
- Pull stable updates from tofu-aicl
- Keep documentation current
- Maintain clean, minimal structure
- Focus on production readiness

### tofu-aicl Maintenance
- Active development and experimentation
- Integration testing
- Performance benchmarking
- Feature development

---

## Summary

**Terramiso** = Production-ready core + Complete documentation  
**tofu-aicl** = Development + Experiments + Testing + Everything

Terramiso is the **stable, documented, production-ready** subset of tofu-aicl.
