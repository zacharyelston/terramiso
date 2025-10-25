# OpenTofu vs Terramiso v3: Architecture Comparison

## Core Philosophy

### OpenTofu
**Purpose**: Infrastructure as Code  
**Model**: Declarative resource management  
**State**: Central to operation (tracks real-world infrastructure)  
**Operations**: CRUD on long-lived resources

### Terramiso v3
**Purpose**: AI Operations as Code  
**Model**: Declarative operation execution  
**State**: Optional (for caching, rate limiting, cost tracking)  
**Operations**: Execute ephemeral AI tasks

## Protocol Comparison

### Similarities (Adopted from OpenTofu)

| Feature | OpenTofu | Terramiso v3 | Notes |
|---------|----------|--------------|-------|
| **Transport** | gRPC | gRPC | ✓ Same |
| **Serialization** | Protocol Buffers | Protocol Buffers | ✓ Same |
| **Process Model** | Plugin as subprocess | Provider as subprocess | ✓ Same |
| **Configuration** | HCL | HCL | ✓ Same syntax |
| **Versioning** | Protocol versions | Protocol versions | ✓ Same approach |
| **Schema System** | Dynamic schemas | Dynamic schemas | ✓ Same |

### Key Differences

| Aspect | OpenTofu | Terramiso v3 | Reason |
|--------|----------|--------------|--------|
| **Primary Concept** | Resources | Operations | AI tasks are ephemeral |
| **State Management** | Required (infrastructure tracking) | Optional for execution, essential for experimentation | Track experiments for replay/review/regrade |
| **Lifecycle** | Create/Read/Update/Delete | Configure/Execute/Stream | Different operation model |
| **Response Type** | Request-Response | Streaming | LLMs stream responses |
| **Idempotency** | Required | Not required | AI operations aren't idempotent |
| **Dependencies** | Resource graph | Operation DAG | Similar but simpler |

## RPC Methods Comparison

### OpenTofu Provider Interface

```protobuf
service Provider {
    // Metadata
    rpc GetMetadata
    rpc GetProviderSchema
    
    // Configuration
    rpc ValidateProviderConfig
    rpc ConfigureProvider
    
    // Resources (CRUD)
    rpc ValidateResourceConfig
    rpc UpgradeResourceState
    rpc ReadResource
    rpc PlanResourceChange
    rpc ApplyResourceChange
    
    // Data Sources
    rpc ValidateDataResourceConfig
    rpc ReadDataSource
    
    // Functions
    rpc GetFunctions
    rpc CallFunction
    
    // Lifecycle
    rpc Stop
}
```

### Terramiso v3 Provider Interface

```protobuf
service AIProvider {
    // Metadata (same)
    rpc GetMetadata
    rpc GetProviderSchema
    
    // Configuration (same)
    rpc ValidateProviderConfig
    rpc ConfigureProvider
    
    // Operations (replaces Resources)
    rpc ValidateOperationConfig
    rpc PlanOperation          // Cost/token estimation
    rpc ExecuteOperation       // Streaming responses
    
    // Functions (same)
    rpc GetFunctions
    rpc CallFunction
    
    // Lifecycle (same)
    rpc Stop
}
```

## Configuration Syntax Comparison

### OpenTofu Resource

```hcl
resource "aws_instance" "web" {
  ami           = "ami-123456"
  instance_type = "t2.micro"
  
  tags = {
    Name = "WebServer"
  }
}

data "aws_ami" "ubuntu" {
  most_recent = true
  owners      = ["099720109477"]
}
```

### Terramiso v3 Operation

```hcl
operation "completion" "summarize" {
  provider = openai
  
  model       = "gpt-4"
  prompt      = "Summarize: ${file.input}"
  temperature = 0.7
  max_tokens  = 500
}

stream "chat" "assistant" {
  provider = anthropic
  
  model = "claude-3-opus"
  messages = [
    {
      role    = "user"
      content = var.query
    }
  ]
}
```

## State Management

### OpenTofu State
**Purpose**: Track real-world infrastructure  
**Required**: Yes (must track what exists)

```json
{
  "version": 4,
  "terraform_version": "1.6.0",
  "resources": [
    {
      "mode": "managed",
      "type": "aws_instance",
      "name": "web",
      "provider": "provider[\"registry.opentofu.org/hashicorp/aws\"]",
      "instances": [
        {
          "schema_version": 1,
          "attributes": {
            "id": "i-1234567890abcdef0",
            "ami": "ami-123456",
            "instance_type": "t2.micro"
          }
        }
      ]
    }
  ]
}
```

### Terramiso v3 State
**Purpose**: Track experiments for replay, review, and regrading  
**Required**: Optional for execution, essential for experimentation  
**Storage**: Document database (MongoDB) for rich queries

```json
{
  "_id": "run_2025-01-24_abc123",
  "version": "1.0",
  "terramiso_version": "3.0.0",
  
  "metadata": {
    "run_id": "abc123",
    "experiment": "rag-evaluation",
    "iteration": 5,
    "timestamp": "2025-01-24T14:00:00Z"
  },
  
  "operations": [
    {
      "type": "completion",
      "name": "summarize",
      "provider": "openai",
      
      "input": {
        "model": "gpt-4",
        "prompt": "Summarize...",
        "temperature": 0.7
      },
      
      "output": {
        "content": "The summary is...",
        "finish_reason": "stop"
      },
      
      "streaming": {
        "chunks": [...],  // Full streaming capture
        "total_chunks": 45
      },
      
      "metadata": {
        "tokens_used": 450,
        "cost": 0.009,
        "duration_ms": 2300,
        "model_used": "gpt-4-turbo-2024-04-09"
      }
    }
  ],
  
  "evaluation": {
    "method": "human-review",
    "scores": {
      "accuracy": 4.5,
      "completeness": 4.0
    }
  },
  
  "cost": {
    "total": 0.009
  }
}
```

**Key Insight**: State enables systematic experimentation - replay runs with different parameters, regrade with different methods, analyze trends over time.

## Execution Flow

### OpenTofu Flow

```
1. Parse HCL → Configuration
2. Load State → Current Infrastructure
3. Plan Changes → Diff (desired vs current)
4. Apply Changes → Execute CRUD operations
5. Update State → New infrastructure state
```

### Terramiso v3 Flow

```
1. Parse HCL → Configuration
2. Build DAG → Operation dependencies
3. Plan Operations → Cost/token estimation
4. Execute Operations → Run AI tasks (streaming)
5. Cache Results → Optional state for reuse
```

## Provider Implementation

### OpenTofu Provider (Go)

```go
type Provider struct {
    client *aws.Client
}

func (p *Provider) ReadResource(ctx context.Context, req *ReadResourceRequest) (*ReadResourceResponse, error) {
    // Read current state from AWS
    instance, err := p.client.DescribeInstance(req.ID)
    if err != nil {
        return nil, err
    }
    
    return &ReadResourceResponse{
        NewState: encodeState(instance),
    }, nil
}

func (p *Provider) ApplyResourceChange(ctx context.Context, req *ApplyResourceChangeRequest) (*ApplyResourceChangeResponse, error) {
    // Apply changes to AWS
    if req.PlannedState.ID == "" {
        // Create new instance
        instance, err := p.client.CreateInstance(req.Config)
        return &ApplyResourceChangeResponse{
            NewState: encodeState(instance),
        }, err
    }
    // Update or delete...
}
```

### Terramiso v3 Provider (Go)

```go
type Provider struct {
    client *openai.Client
}

func (p *Provider) PlanOperation(ctx context.Context, req *PlanOperationRequest) (*PlanOperationResponse, error) {
    // Estimate cost and tokens
    config := decodeConfig(req.Config)
    
    tokens := estimateTokens(config.Prompt)
    cost := calculateCost(config.Model, tokens)
    
    return &PlanOperationResponse{
        EstimatedTokens: tokens,
        EstimatedCost:   cost,
    }, nil
}

func (p *Provider) ExecuteOperation(req *ExecuteOperationRequest, stream AIProvider_ExecuteOperationServer) error {
    // Execute with streaming
    config := decodeConfig(req.Config)
    
    streamResp, err := p.client.CreateCompletionStream(ctx, config)
    if err != nil {
        return err
    }
    
    for chunk := range streamResp {
        stream.Send(&ExecuteOperationResponse{
            IsComplete: false,
            ChunkData:  chunk.Bytes(),
            ChunkIndex: chunk.Index,
        })
    }
    
    stream.Send(&ExecuteOperationResponse{
        IsComplete: true,
        TokensUsed: streamResp.TotalTokens,
        Cost:       streamResp.Cost,
    })
    
    return nil
}
```

## What We're Adopting

### ✅ From OpenTofu

1. **gRPC Protocol**: Proven, performant, language-agnostic
2. **Plugin Architecture**: Process isolation, crash resilience
3. **Schema System**: Dynamic, versioned, type-safe
4. **HCL Configuration**: Familiar, expressive, validated
5. **Provider Discovery**: Registry, versioning, installation
6. **Function System**: Reusable capabilities
7. **Diagnostic System**: Rich error reporting

### 🔄 Adapted for AI

1. **Resources → Operations**: Ephemeral vs persistent
2. **CRUD → Execute**: Different lifecycle
3. **State Optional**: Caching vs tracking
4. **Streaming**: Native support for LLM responses
5. **Cost Tracking**: Tokens and dollars
6. **Rate Limiting**: Built into state management

### ❌ Not Adopting

1. **Complex State Locking**: Not needed for ephemeral operations
2. **Resource Dependencies**: Simpler DAG for operations
3. **Import/Export**: AI operations aren't importable
4. **Workspaces**: Less relevant for AI tasks
5. **Remote State**: Simpler caching model

## Migration Benefits

### For Users

- **Familiar Syntax**: If you know Terraform/OpenTofu, you know Terramiso
- **Proven Patterns**: Battle-tested architecture
- **Ecosystem**: Leverage existing tools (HCL parsers, formatters)
- **Documentation**: Similar concepts, easier learning

### For Developers

- **Clear Specification**: Protocol buffers define the contract
- **Language Freedom**: Write providers in any language
- **Testing Tools**: gRPC testing frameworks
- **Debugging**: Standard gRPC debugging tools

### For the Project

- **Stability**: Proven architecture from OpenTofu
- **Extensibility**: Easy to add new providers
- **Performance**: gRPC is fast and efficient
- **Community**: Familiar to infrastructure engineers

## Implementation Phases

### Phase 1: Foundation (Weeks 1-2)
- Define protocol buffers
- Generate Go/Python bindings
- Create basic SDK

### Phase 2: Core (Weeks 3-4)
- HCL parser
- Operation planner
- Execution engine

### Phase 3: Providers (Weeks 5-6)
- Port OpenAI provider
- Port Ragie provider
- Add streaming support

### Phase 4: Polish (Weeks 7-8)
- CLI commands
- Documentation
- Examples and tutorials

## Success Metrics

- ✅ Protocol defined and documented
- ✅ SDK in Go and Python
- ✅ 3+ providers implemented
- ✅ Streaming operations working
- ✅ CLI functional
- ✅ Documentation complete
- ✅ Example workflows running

## Conclusion

Terramiso v3 adopts OpenTofu's proven architecture while adapting it for AI operations. We keep what works (gRPC, plugins, HCL, schemas) and change what doesn't (state management, CRUD lifecycle, synchronous operations).

The result is a familiar yet purpose-built system for AI operations as code.
