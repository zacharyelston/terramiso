# Provider System

## Overview

**TofuMiso uses OpenTofu's provider protocol (tfplugin6.9) with optional AI extensions.**

### Provider Types

1. **OpenTofu Providers** - Standard infrastructure providers (AWS, Azure, etc.)
2. **TofuMiso Providers** - AI-specific providers with optional extensions

### Protocol Foundation

- **Base**: tfplugin6.9 (all required RPCs)
- **Transport**: gRPC
- **Data Format**: DynamicValue (msgpack or json)
- **Extensions**: Execute, Validate, GetCapabilities (optional)

---

## Protocol Definition

### Required RPCs (OpenTofu tfplugin6.9)

```protobuf
service Provider {
  // Schema & Configuration
  rpc GetProviderSchema(...) returns (...);
  rpc ValidateProviderConfig(...) returns (...);
  rpc ConfigureProvider(...) returns (...);
  
  // Resource Lifecycle
  rpc ValidateResourceConfig(...) returns (...);
  rpc PlanResourceChange(...) returns (...);
  rpc ApplyResourceChange(...) returns (...);
  rpc ReadResource(...) returns (...);
  rpc ImportResourceState(...) returns (...);
  
  // Data Sources
  rpc ReadDataSource(...) returns (...);
  
  // Shutdown
  rpc StopProvider(...) returns (...);
}
```

### Optional RPCs (TofuMiso AI Extensions)

```protobuf
service Provider {
  // AI-specific operations
  rpc Execute(ExecuteRequest) returns (stream ExecuteResponse);
  rpc Validate(ValidateRequest) returns (ValidateResponse);
  rpc GetCapabilities(GetCapabilitiesRequest) returns (GetCapabilitiesResponse);
}
```

---

## Provider Lifecycle

### Startup
```
1. Start gRPC subprocess
2. Call GetProviderSchema
3. Call ConfigureProvider
4. Provider ready
```

### Execution
```
1. ValidateResourceConfig (optional)
2. PlanResourceChange
3. ApplyResourceChange
4. Update state with response
```

### Shutdown
```
1. Call StopProvider
2. Wait for graceful shutdown (5s timeout)
3. Force kill if needed
```

---

## Provider Configuration

### TofuMiso Provider Config

```yaml
provider:
  name: naga
  source: tofumiso/naga
  version: "1.0.0"
  
  runtime:
    entrypoint: server.py
    port: 50052
    mode: subprocess
  
  environment:
    required: ["NAGA_API_KEY"]
  
  capabilities:
    execute: true      # Supports streaming
    validate: true     # Supports assertions
    cost_tracking: true
```

### OpenTofu Provider Usage

```hcl
# Use standard OpenTofu provider
terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}
```

---

## Implementation Guide

### Minimal TofuMiso Provider

```python
import tfplugin6_pb2 as tf
import tfplugin6_pb2_grpc as tf_grpc

class MyProvider(tf_grpc.ProviderServicer):
    def GetProviderSchema(self, request, context):
        # Return schema definition
        pass
    
    def ConfigureProvider(self, request, context):
        # Configure provider (API keys, etc.)
        pass
    
    def ApplyResourceChange(self, request, context):
        # Create/update resource
        # Return new state as DynamicValue
        pass
    
    def ReadResource(self, request, context):
        # Read current resource state
        pass
    
    # Optional AI extensions
    def Execute(self, request, context):
        # Stream responses for long-running operations
        for chunk in generate_response():
            yield ExecuteResponse(data=chunk)
    
    def Validate(self, request, context):
        # Perform quality checks
        pass
```

---

## TofuMiso AI Providers

### Naga Provider
- LLM completions and embeddings
- Streaming support via Execute RPC
- Cost tracking built-in
- Requires: `NAGA_API_KEY`

### Pinecone Provider
- Vector database operations
- Index management, upsert, query
- Requires: `PINECONE_API_KEY`

### File Loader Provider
- Load documents from filesystem
- Supports multiple formats
- No external dependencies

### Text Splitter Provider
- Chunk text for embeddings
- Configurable chunk size/overlap
- No external dependencies

### Command Provider
- Execute shell commands
- Capture stdout/stderr
- No external dependencies

---

## OpenTofu Provider Compatibility

### Tested Providers
- `hashicorp/local` - Local file operations
- `hashicorp/null` - Null resource for testing
- `hashicorp/random` - Random value generation

### Usage Example

```hcl
# Mix OpenTofu and TofuMiso providers
terraform {
  required_providers {
    aws = { source = "hashicorp/aws" }
    naga = { source = "tofumiso/naga" }
  }
}

# Infrastructure (OpenTofu)
resource "aws_s3_bucket" "data" {
  bucket = "ai-data"
}

# AI workflow (TofuMiso)
resource "naga_completion" "analyze" {
  prompt = "Analyze bucket: ${resource.aws_s3_bucket.data.id}"
}
```

---

## Best Practices

### For Provider Developers
- Implement all required OpenTofu RPCs
- Use DynamicValue for state
- Add AI extensions (Execute/Validate) as needed
- Follow OpenTofu schema patterns

### For Users
- Use OpenTofu providers for infrastructure
- Use TofuMiso providers for AI workflows
- Mix both in the same configuration
- Leverage dependency management
