# Terramiso v3 Protocol Buffers

Modular protocol definition for the Terramiso AI Provider interface.

## File Structure

The protocol is split into focused, single-purpose files:

### Core Files

**`service.proto`** (65 lines)
- Main `AIProvider` service definition
- All RPC method signatures
- Import point for other proto files

**`common.proto`** (38 lines)
- `DynamicValue` - MessagePack/JSON encoding
- `Diagnostic` - Error and warning messages
- `AttributePath` - Configuration path references

**`schema.proto`** (48 lines)
- `Schema` - Configuration structure
- `Block` - Configuration blocks
- `Attribute` - Configuration attributes
- `NestedBlock` - Nested configuration structures

### Feature Files

**`provider.proto`** (88 lines)
- `GetMetadata` - Provider capabilities
- `GetProviderSchema` - Schema retrieval
- `ValidateProviderConfig` - Configuration validation
- `ConfigureProvider` - Provider setup

**`operations.proto`** (72 lines)
- `ValidateOperationConfig` - Operation validation
- `PlanOperation` - Cost and token estimation
- `ExecuteOperation` - Operation execution with streaming

**`functions.proto`** (58 lines)
- `Function` - Function definitions
- `FunctionParameter` - Parameter definitions
- `GetFunctions` - Function retrieval
- `CallFunction` - Function execution

## Import Graph

```
service.proto
├── provider.proto
│   ├── common.proto
│   ├── schema.proto
│   └── functions.proto
├── operations.proto
│   └── common.proto
└── functions.proto
    └── common.proto
```

## Usage

### Generate Go Bindings

```bash
protoc --go_out=. --go_opt=paths=source_relative \
    --go-grpc_out=. --go-grpc_opt=paths=source_relative \
    v3/proto/*.proto
```

### Generate Python Bindings

```bash
python -m grpc_tools.protoc -I. \
    --python_out=. \
    --grpc_python_out=. \
    v3/proto/*.proto
```

### Import in Go

```go
import (
    pb "github.com/terramiso/v3/proto"
)

// Use the service
type myProvider struct {
    pb.UnimplementedAIProviderServer
}

func (p *myProvider) GetMetadata(ctx context.Context, req *pb.GetMetadata_Request) (*pb.GetMetadata_Response, error) {
    // Implementation
}
```

### Import in Python

```python
from v3.proto import service_pb2
from v3.proto import service_pb2_grpc

class MyProvider(service_pb2_grpc.AIProviderServicer):
    def GetMetadata(self, request, context):
        # Implementation
        pass
```

## Design Principles

### Modularity
Each file focuses on a single concern:
- **common.proto**: Shared types
- **schema.proto**: Configuration structure
- **provider.proto**: Provider lifecycle
- **operations.proto**: Operation execution
- **functions.proto**: Reusable functions
- **service.proto**: Service interface

### Small Files
All files are under 100 lines for easy editing and review.

### Clear Dependencies
Import relationships are explicit and minimal.

### Backward Compatibility
Protocol versioning allows evolution without breaking changes.

## Protocol Version

**Version**: 1.0.0 (initial)  
**Based on**: OpenTofu tfplugin6.9  
**Adapted for**: AI operations with streaming support

## Key Differences from OpenTofu

1. **Operations not Resources**: Ephemeral AI tasks vs persistent infrastructure
2. **Streaming Support**: Native streaming in `ExecuteOperation`
3. **AI Metadata**: Tokens, cost, duration tracking
4. **Optional State**: Caching vs infrastructure tracking
5. **Simpler Lifecycle**: Configure/Execute vs CRUD

## Next Steps

1. Generate language bindings
2. Implement provider SDK
3. Create example providers
4. Write integration tests
5. Document best practices
