# Terramiso v3: AI Operations as Code

> OpenTofu-inspired architecture for LLM and AI operations

## Vision

Terramiso v3 brings the proven patterns of infrastructure-as-code to AI operations. By adopting OpenTofu's gRPC provider architecture, we create a robust, extensible framework for declarative AI workflows.

## Quick Example

```hcl
provider "openai" {
  api_key = env("OPENAI_API_KEY")
}

provider "ragie" {
  api_key = env("RAGIE_API_KEY")
}

operation "retrieval" "context" {
  provider = ragie
  
  query     = var.user_question
  partition = "terramiso-design"
  top_k     = 5
}

stream "completion" "answer" {
  provider = openai
  
  model = "gpt-4-turbo"
  messages = [
    {
      role    = "system"
      content = "You are a helpful assistant."
    },
    {
      role    = "user"
      content = "${operation.context.results}\n\nQuestion: ${var.user_question}"
    }
  ]
  
  temperature = 0.7
}

output "answer" {
  value = stream.answer.content
}
```

## Architecture

### Core Principles

1. **Declarative Configuration**: Describe what you want, not how to get it
2. **Provider Isolation**: Providers run as separate processes via gRPC
3. **Language Agnostic**: Write providers in any language
4. **Streaming First**: Native support for LLM streaming responses
5. **Type Safe**: Strong schema validation via Protocol Buffers

### System Diagram

```
┌─────────────────────────────────────────┐
│         Terramiso CLI                   │
│  ┌──────────┐  ┌──────────┐           │
│  │  Parser  │→ │ Planner  │→ Executor │
│  │  (HCL)   │  │  (DAG)   │           │
│  └──────────┘  └──────────┘           │
└─────────────────────────────────────────┘
              ↓ gRPC
    ┌─────────┴─────────┐
    ↓                   ↓
┌─────────┐      ┌─────────┐
│ OpenAI  │      │ Ragie   │
│Provider │      │Provider │
└─────────┘      └─────────┘
```

## Key Features

### From OpenTofu

✅ **gRPC Protocol**: Battle-tested, performant, language-agnostic  
✅ **Plugin Architecture**: Process isolation, crash resilience  
✅ **Schema System**: Dynamic, versioned, type-safe  
✅ **HCL Configuration**: Familiar, expressive, validated  
✅ **Provider Registry**: Discovery, versioning, installation  

### Adapted for AI

🔄 **Operations not Resources**: Ephemeral AI tasks vs persistent infrastructure  
🔄 **Streaming Responses**: Native support for LLM streaming  
🔄 **Optional State**: Caching and cost tracking, not infrastructure tracking  
🔄 **Cost Estimation**: Token and dollar cost planning  
🔄 **Rate Limiting**: Built-in rate limit management  

## Project Structure

```
v3/
├── README.md                 # This file
├── DESIGN.md                 # Detailed architecture
├── COMPARISON.md             # OpenTofu vs Terramiso
├── ROADMAP.md                # 8-week implementation plan
│
├── proto/                    # Protocol definitions
│   ├── aiprovider.proto      # Main service
│   ├── schema.proto          # Type system
│   └── types.proto           # Common types
│
├── core/                     # Core implementation (Go)
│   ├── parser/               # HCL parsing
│   ├── planner/              # DAG construction
│   ├── executor/             # Runtime execution
│   └── plugin/               # Provider management
│
├── providers/                # Provider implementations
│   ├── openai/               # OpenAI provider (Go)
│   ├── anthropic/            # Anthropic provider (Go)
│   ├── ragie/                # Ragie provider (Python)
│   └── sdk/                  # Provider SDK
│
├── cli/                      # Command-line interface
│   ├── commands/             # CLI commands
│   └── ui/                   # User interface
│
├── examples/                 # Example configurations
│   ├── basic-completion.aicl
│   ├── rag-pipeline.aicl
│   └── streaming-chat.aicl
│
└── docs/                     # Documentation
    ├── getting-started.md
    ├── provider-development.md
    └── protocol-reference.md
```

## Documentation

### For Users
- [Getting Started](docs/getting-started.md) - First steps with Terramiso
- [Configuration Guide](docs/configuration.md) - HCL syntax and patterns
- [Provider Reference](docs/providers.md) - Available providers
- [CLI Reference](docs/cli.md) - Command-line usage

### For Developers
- [DESIGN.md](DESIGN.md) - Complete architecture
- [COMPARISON.md](COMPARISON.md) - OpenTofu comparison
- [Provider Development](docs/provider-development.md) - Build providers
- [Protocol Reference](docs/protocol-reference.md) - gRPC protocol

### Planning
- [ROADMAP.md](ROADMAP.md) - 8-week implementation plan

## Why v3?

### Problems with v2 (Minimal)

- **Tight Coupling**: Providers embedded in core
- **Python Only**: Hard to write providers in other languages
- **No Streaming**: Request-response only
- **Limited Validation**: Weak type checking
- **Process Sharing**: Provider crashes affect core

### Solutions in v3

- **Loose Coupling**: Providers as separate processes
- **Language Agnostic**: gRPC enables any language
- **Streaming First**: Native streaming support
- **Strong Typing**: Protocol Buffer schemas
- **Process Isolation**: Providers can't crash core

## Comparison with OpenTofu

| Aspect | OpenTofu | Terramiso v3 |
|--------|----------|--------------|
| **Purpose** | Infrastructure as Code | AI Operations as Code |
| **Primary Concept** | Resources (CRUD) | Operations (Execute) |
| **State** | Required (tracks infra) | Optional (caching) |
| **Lifecycle** | Create/Update/Delete | Configure/Execute/Stream |
| **Protocol** | gRPC (tfplugin6.9) | gRPC (aiprovider) |
| **Configuration** | HCL | HCL |
| **Providers** | Separate processes | Separate processes |

## Getting Started

### Prerequisites

- Go 1.21+ (for core)
- Python 3.11+ (for Python providers)
- Protocol Buffers compiler
- API keys (OpenAI, Anthropic, Ragie)

### Installation (Future)

```bash
# Install Terramiso CLI
brew install terramiso

# Or download binary
curl -L https://releases.terramiso.io/v3/latest/terramiso-darwin-amd64 -o terramiso
chmod +x terramiso
sudo mv terramiso /usr/local/bin/
```

### Quick Start (Future)

```bash
# Initialize workspace
terramiso init

# Create configuration
cat > main.aicl <<EOF
provider "openai" {
  api_key = env("OPENAI_API_KEY")
}

operation "completion" "hello" {
  provider = openai
  model    = "gpt-4"
  prompt   = "Say hello!"
}
EOF

# Plan operations
terramiso plan

# Execute operations
terramiso execute
```

## Development Status

### Current Phase: Design & Planning

- [x] Analyze OpenTofu architecture
- [x] Design v3 architecture
- [x] Define protocol buffers
- [x] Create comparison document
- [x] Build implementation roadmap
- [ ] Generate protocol bindings
- [ ] Implement core parser
- [ ] Build execution engine
- [ ] Create provider SDK
- [ ] Implement providers

### Timeline

- **Weeks 1-2**: Protocol & SDK
- **Weeks 3-4**: Core implementation
- **Weeks 5-6**: Provider implementation
- **Weeks 7-8**: CLI & documentation
- **Week 9+**: Alpha release

## Contributing

### How to Help

1. **Review Design**: Read DESIGN.md and provide feedback
2. **Test Protocol**: Try the protocol definition
3. **Build Providers**: Implement providers for new services
4. **Write Docs**: Improve documentation
5. **Report Issues**: Find bugs and edge cases

### Development Setup

```bash
# Clone repository
git clone https://github.com/terramiso/terramiso
cd terramiso/v3

# Install dependencies
make deps

# Generate protocol bindings
make proto

# Run tests
make test

# Build CLI
make build
```

## Research & References

### RAG Partitions

Query the terramiso RAG for architecture insights:

```bash
# OpenTofu provider architecture
python3 scripts/query_rag.py terramiso-opentofu "gRPC provider protocol"

# Terramiso design decisions
python3 scripts/query_rag.py terramiso-design "provider architecture"

# Implementation reference
python3 scripts/query_rag.py terramiso-minimal "AICL parser executor"
```

### External References

- [OpenTofu Architecture](https://github.com/opentofu/opentofu/blob/main/docs/architecture.md)
- [OpenTofu Plugin Protocol](https://github.com/opentofu/opentofu/tree/main/docs/plugin-protocol)
- [gRPC Documentation](https://grpc.io/docs/)
- [Protocol Buffers](https://protobuf.dev/)
- [HCL Specification](https://github.com/hashicorp/hcl)

## License

MPL-2.0 (same as OpenTofu)

## Acknowledgments

- **OpenTofu Team**: For the excellent architecture we're adapting
- **HashiCorp**: For pioneering infrastructure-as-code patterns
- **gRPC Team**: For the robust RPC framework

## Contact

- GitHub: [github.com/terramiso/terramiso](https://github.com/terramiso/terramiso)
- Discussions: [github.com/terramiso/terramiso/discussions](https://github.com/terramiso/terramiso/discussions)
- Issues: [github.com/terramiso/terramiso/issues](https://github.com/terramiso/terramiso/issues)

---

**Status**: Design Phase  
**Version**: 3.0.0-alpha (planned)  
**Last Updated**: 2025-01-24
