# Terramiso

**Declarative AI Infrastructure - Core Engine**

A declarative infrastructure-as-code framework using HCL (HashiCorp Configuration Language) syntax to orchestrate AI workflows, manage resources, and execute operations through a provider-based architecture. Think "Terraform for AI."

---

## 📚 Documentation

- **[Complete Architecture Outline](outline/README.md)** - Full system design and specifications
- **[Experiment Builder Guide](docs/EXPERIMENT_BUILDER_GUIDE.md)** - Build experiments with external codebases
- **[Quick Start Guide](docs/QUICK_START_EXTERNAL.md)** - Get started in 5 minutes
- **[Docker Usage Guide](DOCKER_USAGE_GUIDE.md)** - Container deployment
- **[CLI Setup](CLI_SETUP.md)** - Command-line interface
- **[Contributing](CONTRIBUTING.md)** - Development guidelines

---

## Core Components

```
terramiso/
├── src/aicl/          # Core engine
│   ├── parser.py      # HCL parser
│   ├── planner.py     # Dependency graph
│   ├── executor.py    # Resource execution
│   ├── evaluator.py   # Variable interpolation
│   └── core/
│       └── engine.py  # Main orchestrator
├── providers/         # Provider implementations
│   ├── file_loader/   # File system operations
│   ├── command_assertion/ # Shell commands
│   ├── openai/        # OpenAI embeddings
│   ├── azure_openai/  # Azure OpenAI embeddings
│   ├── openrouter/    # Multi-model LLM access
│   ├── naga/          # Universal LLM provider
│   ├── ragie/         # RAG engine integration
│   ├── pinecone/      # Vector database
│   └── text_splitter/ # Text processing
├── proto/             # gRPC protocol definitions
├── outline/           # Complete architecture documentation
├── docs/              # User guides and tutorials
├── examples/          # Example configurations
└── run.py             # CLI entry point
```

---

## Quick Start

### 1. Install Dependencies

```bash
pip install -e .
```

### 2. Create a Configuration File

Create `example.aicl`:

```hcl
terraform {
  required_providers {
    loader = {
      source = "aicl/file_loader"
    }
  }
}

resource "loader_files" "docs" {
  path = "docs"
  pattern = "*.md"
  recursive = true
}

output "files_loaded" {
  value = "Loaded ${length(resource.loader_files.docs.attributes.files)} files"
}
```

### 3. Run

```bash
python3 run.py example.aicl
```

---

## Architecture

### Execution Flow

```
HCL File → Parser → Planner → Executor → Providers → Resources
```

1. **Parser**: Reads `.aicl` files and converts to Python dict
2. **Planner**: Builds dependency graph from resources
3. **Executor**: Executes resources in topological order
4. **Providers**: gRPC services that implement resource operations
5. **Resources**: Individual units of work (files, API calls, etc.)

### Provider System

Providers run as subprocess gRPC servers:
- **Subprocess Mode**: Lightweight, fast startup
- **Docker Mode**: Isolated, reproducible (future)
- **gRPC Communication**: Standardized protocol

---

## Configuration Syntax

### Provider Declaration

```hcl
terraform {
  required_providers {
    loader = {
      source  = "aicl/file_loader"
      version = "~> 1.0"
    }
  }
}
```

### Resource Definition

```hcl
resource "loader_files" "codebase" {
  path = "src"
  pattern = "*.py"
  recursive = true
}
```

### Variable Interpolation

```hcl
resource "command_exec" "test" {
  command = "echo ${resource.loader_files.codebase.attributes.count}"
}
```

### Outputs

```hcl
output "result" {
  value = resource.command_exec.test.stdout
}
```

---

## Available Providers

| Provider | Purpose | Resources |
|----------|---------|-----------|
| `file_loader` | File system operations | `loader_files` |
| `command_assertion` | Shell command execution | `command_exec` |
| `text_splitter` | Text chunking | `splitter_text` |
| `openai` | OpenAI embeddings | `embedding` |
| `azure_openai` | Azure OpenAI embeddings | `embedding` |
| `openrouter` | Multi-model LLM access | `chat`, `completion` |
| `naga` | Universal LLM provider | `completion`, `embedding` |
| `ragie` | RAG engine integration | `document`, `query` |
| `pinecone` | Vector database | `pinecone_upsert`, `pinecone_query` |

---

## Development

### Running Tests

```bash
pytest tests/
```

### Building Providers

```bash
# Build all provider Docker images
./scripts/build_providers.sh
```

### Adding a New Provider

1. Create provider directory: `providers/my_provider/`
2. Implement gRPC server: `server.py`
3. Add configuration: `v2/config/providers/my_provider.yaml`
4. Create Dockerfile (optional)

---

## Environment Variables

Create `.env` file:

```bash
# API Keys (if using AI providers)
OPENAI_API_KEY=sk-...
OPENROUTER_API_KEY=sk-...
PINECONE_API_KEY=...
ANTHROPIC_API_KEY=sk-...
```

---

## License

See [LICENSE](LICENSE) file.

---

## Status

**Core Engine**: ✅ Functional  
**Provider System**: ✅ Working  
**Documentation**: 🚧 In Progress  
**Tests**: ✅ Passing (21/22)
