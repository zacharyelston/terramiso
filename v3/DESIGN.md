# Terramiso v3: OpenTofu-Inspired LLM Provider Architecture

## Vision

Terramiso v3 adopts OpenTofu's proven provider architecture to create a robust, extensible framework for LLM and AI operations. By leveraging gRPC and a well-defined protocol, we enable:

- **Polyglot providers**: Write providers in any language
- **Process isolation**: Providers run as separate processes
- **Versioned protocol**: Clean evolution of capabilities
- **Type safety**: Strong schema validation
- **Streaming support**: Handle long-running AI operations

## Architecture Overview

```
┌─────────────────────────────────────────────────────────────┐
│                     Terramiso Core                          │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐     │
│  │   Parser     │→ │   Planner    │→ │   Executor   │     │
│  │   (HCL)      │  │  (DAG)       │  │  (Runtime)   │     │
│  └──────────────┘  └──────────────┘  └──────────────┘     │
│         ↓                                    ↓              │
│  ┌──────────────────────────────────────────────────┐      │
│  │         Provider Plugin Manager                  │      │
│  │  - Discovery  - Versioning  - Lifecycle         │      │
│  └──────────────────────────────────────────────────┘      │
└─────────────────────────────────────────────────────────────┘
                           ↓ gRPC
        ┌──────────────────┴──────────────────┐
        ↓                  ↓                   ↓
┌───────────────┐  ┌───────────────┐  ┌───────────────┐
│  OpenAI       │  │  Anthropic    │  │  Ragie        │
│  Provider     │  │  Provider     │  │  Provider     │
│  (Python)     │  │  (Go)         │  │  (Rust)       │
└───────────────┘  └───────────────┘  └───────────────┘
```

## Core Concepts

### 1. Resources vs Operations

**OpenTofu Model**:
- Resources: Infrastructure components (servers, databases)
- Data Sources: Read-only queries
- Lifecycle: Create, Read, Update, Delete (CRUD)

**Terramiso Model**:
- **Operations**: LLM/AI actions (completions, embeddings, retrievals)
- **Streams**: Long-running operations with streaming responses
- **Functions**: Reusable AI capabilities
- **Lifecycle**: Configure, Execute, Stream, Complete

### 2. Provider Interface

Based on OpenTofu's `tfplugin6.9.proto`, adapted for AI operations:

```protobuf
service AIProvider {
    // Metadata and capabilities
    rpc GetMetadata(GetMetadata.Request) returns (GetMetadata.Response);
    rpc GetProviderSchema(GetProviderSchema.Request) returns (GetProviderSchema.Response);
    
    // Configuration
    rpc ValidateProviderConfig(ValidateProviderConfig.Request) returns (ValidateProviderConfig.Response);
    rpc ConfigureProvider(ConfigureProvider.Request) returns (ConfigureProvider.Response);
    
    // Operations (replaces Resources)
    rpc ValidateOperationConfig(ValidateOperationConfig.Request) returns (ValidateOperationConfig.Response);
    rpc PlanOperation(PlanOperation.Request) returns (PlanOperation.Response);
    rpc ExecuteOperation(ExecuteOperation.Request) returns (stream ExecuteOperation.Response);
    
    // Functions
    rpc GetFunctions(GetFunctions.Request) returns (GetFunctions.Response);
    rpc CallFunction(CallFunction.Request) returns (CallFunction.Response);
    
    // Lifecycle
    rpc Stop(Stop.Request) returns (Stop.Response);
}
```

### 3. Operation Types

Unlike OpenTofu's resources, AI operations are ephemeral and stateless:

```hcl
operation "completion" "summarize" {
  provider = openai
  
  model = "gpt-4"
  prompt = "Summarize: ${file.input}"
  
  temperature = 0.7
  max_tokens = 500
}

operation "embedding" "vectorize" {
  provider = openai
  
  model = "text-embedding-3-small"
  input = var.documents
}

operation "retrieval" "search" {
  provider = ragie
  
  query = "architecture decisions"
  partition = "terramiso-design"
  top_k = 5
}
```

### 4. Streaming Operations

AI operations often need streaming responses:

```hcl
stream "chat" "assistant" {
  provider = anthropic
  
  model = "claude-3-opus"
  messages = [
    {
      role = "user"
      content = var.user_query
    }
  ]
  
  on_chunk = function.process_chunk
  on_complete = function.finalize
}
```

### 5. Provider Configuration

```hcl
provider "openai" {
  api_key = env("OPENAI_API_KEY")
  organization = "org-123"
  
  default_model = "gpt-4-turbo"
  timeout = 60
}

provider "ragie" {
  api_key = env("RAGIE_API_KEY")
  partition = "default"
}
```

## Protocol Definition

### Core Messages

```protobuf
message Operation {
  string type = 1;  // "completion", "embedding", "retrieval"
  string name = 2;
  DynamicValue config = 3;
  Schema schema = 4;
}

message ExecuteOperation {
  message Request {
    string type_name = 1;
    DynamicValue config = 2;
    DynamicValue prior_state = 3;  // For stateful operations
  }
  
  message Response {
    DynamicValue new_state = 1;
    repeated Diagnostic diagnostics = 2;
    bool is_complete = 3;  // For streaming
    bytes chunk_data = 4;  // Streaming chunk
  }
}

message Schema {
  int64 version = 1;
  Block block = 2;
  
  message Block {
    repeated Attribute attributes = 1;
    repeated NestedBlock block_types = 2;
  }
  
  message Attribute {
    string name = 1;
    bytes type = 2;  // JSON-encoded type
    string description = 3;
    bool required = 4;
    bool optional = 5;
    bool computed = 6;
    bool sensitive = 7;
  }
}
```

## Project Structure

```
terramiso/
├── v3/
│   ├── DESIGN.md                    # This file
│   ├── proto/
│   │   ├── aiprovider.proto         # Main protocol definition
│   │   ├── schema.proto             # Schema definitions
│   │   └── types.proto              # Common types
│   │
│   ├── core/
│   │   ├── parser/                  # HCL parsing
│   │   │   ├── config.go
│   │   │   ├── operation.go
│   │   │   └── provider.go
│   │   │
│   │   ├── planner/                 # Execution planning
│   │   │   ├── dag.go
│   │   │   ├── dependencies.go
│   │   │   └── optimizer.go
│   │   │
│   │   ├── executor/                # Runtime execution
│   │   │   ├── runtime.go
│   │   │   ├── streaming.go
│   │   │   └── state.go
│   │   │
│   │   └── plugin/                  # Provider management
│   │       ├── discovery.go
│   │       ├── client.go
│   │       └── server.go
│   │
│   ├── providers/
│   │   ├── openai/
│   │   │   ├── main.go              # Provider entrypoint
│   │   │   ├── provider.go          # gRPC implementation
│   │   │   ├── operations.go        # Operation handlers
│   │   │   └── schema.go            # Schema definitions
│   │   │
│   │   ├── anthropic/
│   │   │   └── ...
│   │   │
│   │   ├── ragie/
│   │   │   └── ...
│   │   │
│   │   └── sdk/                     # Provider SDK
│   │       ├── framework.go
│   │       ├── schema.go
│   │       └── testing.go
│   │
│   ├── cli/
│   │   ├── main.go
│   │   ├── commands/
│   │   │   ├── init.go
│   │   │   ├── plan.go
│   │   │   ├── execute.go
│   │   │   └── providers.go
│   │   └── ui/
│   │
│   ├── examples/
│   │   ├── basic-completion.aicl
│   │   ├── rag-pipeline.aicl
│   │   ├── multi-provider.aicl
│   │   └── streaming-chat.aicl
│   │
│   └── docs/
│       ├── provider-development.md
│       ├── protocol-reference.md
│       └── migration-from-v2.md
```

## Key Differences from OpenTofu

### 1. Stateless by Default
- OpenTofu: State-heavy (tracks infrastructure)
- Terramiso: Stateless operations (AI calls are ephemeral)
- State only for: caching, rate limiting, cost tracking

### 2. Streaming First
- OpenTofu: Request-response
- Terramiso: Streaming responses for LLM operations
- Protocol supports both patterns

### 3. Function-Oriented
- OpenTofu: Resource-centric
- Terramiso: Function and operation-centric
- Better fit for AI/LLM workflows

### 4. Dynamic Schemas
- OpenTofu: Static resource schemas
- Terramiso: Dynamic operation schemas (models change frequently)
- Version negotiation built-in

## Provider SDK

### Go SDK Example

```go
package main

import (
    "context"
    "github.com/terramiso/v3/sdk"
)

type OpenAIProvider struct {
    client *openai.Client
}

func (p *OpenAIProvider) Schema() *sdk.ProviderSchema {
    return &sdk.ProviderSchema{
        Version: 1,
        Config: sdk.Block{
            Attributes: []sdk.Attribute{
                {
                    Name:        "api_key",
                    Type:        sdk.String,
                    Required:    true,
                    Sensitive:   true,
                    Description: "OpenAI API key",
                },
            },
        },
        Operations: map[string]*sdk.OperationSchema{
            "completion": {
                Version: 1,
                Block: sdk.Block{
                    Attributes: []sdk.Attribute{
                        {Name: "model", Type: sdk.String, Required: true},
                        {Name: "prompt", Type: sdk.String, Required: true},
                        {Name: "temperature", Type: sdk.Number, Optional: true},
                    },
                },
            },
        },
    }
}

func (p *OpenAIProvider) Execute(ctx context.Context, req *sdk.ExecuteRequest) (*sdk.ExecuteResponse, error) {
    switch req.OperationType {
    case "completion":
        return p.executeCompletion(ctx, req)
    default:
        return nil, fmt.Errorf("unknown operation: %s", req.OperationType)
    }
}

func main() {
    sdk.Serve(&sdk.ServeConfig{
        Provider: &OpenAIProvider{},
    })
}
```

### Python SDK Example

```python
from terramiso.sdk import Provider, Operation, Attribute, Schema

class RagieProvider(Provider):
    def schema(self) -> Schema:
        return Schema(
            version=1,
            config={
                "api_key": Attribute(type="string", required=True, sensitive=True),
                "partition": Attribute(type="string", optional=True),
            },
            operations={
                "retrieval": {
                    "query": Attribute(type="string", required=True),
                    "top_k": Attribute(type="number", optional=True, default=5),
                    "rerank": Attribute(type="bool", optional=True, default=True),
                }
            }
        )
    
    async def execute(self, operation: Operation) -> dict:
        if operation.type == "retrieval":
            return await self.retrieve(operation.config)
    
    async def retrieve(self, config: dict) -> dict:
        response = await self.client.post("/retrievals", json=config)
        return response.json()

if __name__ == "__main__":
    serve(RagieProvider())
```

## Migration Path

### From v2 (Minimal) to v3

1. **Phase 1: Protocol Definition**
   - Define `.proto` files
   - Generate Go/Python bindings
   - Create SDK packages

2. **Phase 2: Core Implementation**
   - Implement parser (HCL → AST)
   - Build planner (DAG construction)
   - Create executor (runtime)

3. **Phase 3: Provider Migration**
   - Port existing providers to gRPC
   - Add streaming support
   - Implement SDK helpers

4. **Phase 4: CLI & Tools**
   - Build CLI commands
   - Add debugging tools
   - Create provider registry

## Benefits of v3 Architecture

### 1. Language Agnostic
- Providers in any language (Go, Python, Rust, etc.)
- Core in Go for performance
- gRPC handles serialization

### 2. Process Isolation
- Provider crashes don't affect core
- Easy to kill hung operations
- Better resource management

### 3. Versioning
- Protocol versioning (6.9, 7.0, etc.)
- Provider versioning
- Backward compatibility

### 4. Ecosystem
- Provider registry
- Community providers
- Standardized testing

### 5. Performance
- Parallel execution
- Streaming responses
- Connection pooling

## Next Steps

1. **Prototype Protocol** (Week 1)
   - Define `.proto` files
   - Generate bindings
   - Test basic RPC

2. **Build SDK** (Week 2)
   - Go SDK
   - Python SDK
   - Example provider

3. **Core Implementation** (Week 3-4)
   - Parser
   - Planner
   - Executor

4. **Provider Migration** (Week 5-6)
   - Port OpenAI provider
   - Port Ragie provider
   - Add streaming

5. **CLI & Docs** (Week 7-8)
   - Command-line interface
   - Documentation
   - Examples

## References

- OpenTofu Architecture: `/docs/architecture.md`
- Plugin Protocol: `/docs/plugin-protocol/README.md`
- Provider Interface: `/internal/providers/provider.go`
- gRPC Protocol: `/docs/plugin-protocol/tfplugin6.9.proto`
