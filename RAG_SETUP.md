# TofuMiso RAG Knowledge Base Setup

## Overview

Three RAG systems to guide TofuMiso development:

1. **TofuMiso Outline RAG** - Design decisions and architecture
2. **Terramiso Source RAG** - Current implementation to migrate
3. **OpenTofu Source RAG** - Patterns and best practices to adopt

---

## RAG 1: TofuMiso Outline

### Purpose
Answer design questions, ensure consistency, guide implementation

### Sources
```
/Users/zacelston/code/terramiso/outline/
├── 00-TOFUMISO-OVERVIEW.md          # New overview
├── 01-vision-and-goals.md           # Updated for OpenTofu alignment
├── 02-architecture-overview.md      # Updated protocol details
├── 03-core-components.md            # Updated for tfplugin6
├── 04-provider-system.md            # OpenTofu compatibility
├── 05-configuration-format.md       # HCL syntax
├── 06-api-specifications.md         # Protocol specs
├── 07-data-models.md                # DynamicValue format
├── 08-storage-layer.md              # State management
├── 09-experiment-system.md          # AI extensions
└── 10-deployment-model.md           # Deployment patterns

/Users/zacelston/code/terramiso/
├── MIGRATION_PLAN.md                # Migration strategy
├── PROTOCOL_ALIGNMENT_ANALYSIS.md   # Protocol decisions
└── ARCHITECTURAL_DECISION.md        # Design rationale
```

### AICL Configuration
```hcl
# rag_setup_outline.aicl
terraform {
  required_providers {
    loader = { source = "aicl/file_loader" }
    text_splitter = { source = "aicl/text_splitter" }
    naga = { source = "aicl/naga" }
    pinecone = { source = "aicl/pinecone" }
  }
}

# Load outline documents
resource "loader_files" "outline" {
  path = "outline"
  glob = "*.md"
  recursive = false
  aiclResourceName = "outline_docs"
}

# Load decision documents
resource "loader_files" "decisions" {
  path = "."
  glob = "*DECISION*.md"
  recursive = false
  aiclResourceName = "decision_docs"
}

# Chunk documents
resource "text_splitter" "chunks" {
  texts = concat(
    resource.loader_files.outline.files,
    resource.loader_files.decisions.files
  )
  chunk_size = 1000
  chunk_overlap = 200
  aiclResourceName = "outline_chunks"
}

# Generate embeddings
resource "naga_embedding" "vectors" {
  texts = resource.text_splitter.chunks.chunks
  model = "text-embedding-3-small"
  aiclResourceName = "outline_embeddings"
}

# Upsert to Pinecone
resource "pinecone_upsert" "store" {
  vectors = resource.naga_embedding.vectors.embeddings
  index = "tofumiso-outline"
  namespace = "design"
  aiclResourceName = "outline_store"
}

output "chunks_created" {
  value = length(resource.text_splitter.chunks.chunks)
}

output "vectors_stored" {
  value = length(resource.pinecone_upsert.store.ids)
}
```

---

## RAG 2: Terramiso Source

### Purpose
Understand current implementation, identify migration needs, preserve patterns

### Sources
```
/Users/zacelston/code/terramiso/versions/minimal/
├── src/aicl/
│   ├── core/engine.py              # Main orchestrator
│   ├── parser.py                   # HCL parser
│   ├── planner.py                  # Dependency graph
│   ├── executor.py                 # Resource execution
│   ├── evaluator.py                # Variable resolution
│   ├── observability.py            # Telemetry
│   └── state/manager.py            # State persistence
├── providers/
│   ├── naga/server.py              # LLM provider
│   ├── file_loader/server.py       # File operations
│   ├── command_assertion/server.py # Shell commands
│   ├── pinecone/server.py          # Vector DB
│   └── text_splitter/server.py     # Text processing
└── proto/
    └── provider.proto              # Current protocol
```

### AICL Configuration
```hcl
# rag_setup_source.aicl
terraform {
  required_providers {
    loader = { source = "aicl/file_loader" }
    text_splitter = { source = "aicl/text_splitter" }
    naga = { source = "aicl/naga" }
    pinecone = { source = "aicl/pinecone" }
  }
}

# Load source code
resource "loader_files" "source" {
  path = "versions/minimal/src"
  glob = "*.py"
  recursive = true
  aiclResourceName = "source_code"
}

# Load providers
resource "loader_files" "providers" {
  path = "versions/minimal/providers"
  glob = "*.py"
  recursive = true
  aiclResourceName = "provider_code"
}

# Load protocol
resource "loader_files" "proto" {
  path = "versions/minimal/proto"
  glob = "*.proto"
  recursive = true
  aiclResourceName = "proto_files"
}

# Chunk code
resource "text_splitter" "chunks" {
  texts = concat(
    resource.loader_files.source.files,
    resource.loader_files.providers.files,
    resource.loader_files.proto.files
  )
  chunk_size = 1500  # Larger chunks for code
  chunk_overlap = 300
  aiclResourceName = "source_chunks"
}

# Generate embeddings
resource "naga_embedding" "vectors" {
  texts = resource.text_splitter.chunks.chunks
  model = "text-embedding-3-small"
  aiclResourceName = "source_embeddings"
}

# Upsert to Pinecone
resource "pinecone_upsert" "store" {
  vectors = resource.naga_embedding.vectors.embeddings
  index = "tofumiso-source"
  namespace = "terramiso"
  aiclResourceName = "source_store"
}

output "files_loaded" {
  value = length(resource.loader_files.source.files) + 
          length(resource.loader_files.providers.files) +
          length(resource.loader_files.proto.files)
}

output "chunks_created" {
  value = length(resource.text_splitter.chunks.chunks)
}
```

---

## RAG 3: OpenTofu Source

### Purpose
Learn OpenTofu patterns, ensure compatibility, adopt best practices

### Sources
```
/Users/zacelston/code/opentofu/
├── docs/plugin-protocol/
│   ├── tfplugin6.9.proto           # Latest protocol
│   ├── tfplugin6.8.proto           # Previous versions
│   └── ...
├── internal/plugin/
│   ├── serve.go                    # Provider serving
│   ├── grpc_provider.go            # gRPC implementation
│   └── plugin.go                   # Plugin system
├── internal/plugin6/
│   ├── serve.go                    # Protocol v6 serving
│   └── grpc_provider.go            # v6 implementation
├── internal/providers/
│   └── provider.go                 # Provider interface
└── internal/tfplugin6/
    ├── tfplugin6.pb.go             # Generated code
    └── tfplugin6_grpc.pb.go        # gRPC stubs
```

### AICL Configuration
```hcl
# rag_setup_opentofu.aicl
terraform {
  required_providers {
    loader = { source = "aicl/file_loader" }
    text_splitter = { source = "aicl/text_splitter" }
    naga = { source = "aicl/naga" }
    pinecone = { source = "aicl/pinecone" }
  }
}

# Load protocol definitions
resource "loader_files" "proto" {
  path = "/Users/zacelston/code/opentofu/docs/plugin-protocol"
  glob = "*.proto"
  recursive = false
  aiclResourceName = "opentofu_proto"
}

# Load plugin system
resource "loader_files" "plugin" {
  path = "/Users/zacelston/code/opentofu/internal/plugin"
  glob = "*.go"
  recursive = false
  aiclResourceName = "opentofu_plugin"
}

# Load plugin6 system
resource "loader_files" "plugin6" {
  path = "/Users/zacelston/code/opentofu/internal/plugin6"
  glob = "*.go"
  recursive = false
  aiclResourceName = "opentofu_plugin6"
}

# Load provider interface
resource "loader_files" "providers" {
  path = "/Users/zacelston/code/opentofu/internal/providers"
  glob = "*.go"
  recursive = false
  aiclResourceName = "opentofu_providers"
}

# Chunk code
resource "text_splitter" "chunks" {
  texts = concat(
    resource.loader_files.proto.files,
    resource.loader_files.plugin.files,
    resource.loader_files.plugin6.files,
    resource.loader_files.providers.files
  )
  chunk_size = 1500
  chunk_overlap = 300
  aiclResourceName = "opentofu_chunks"
}

# Generate embeddings
resource "naga_embedding" "vectors" {
  texts = resource.text_splitter.chunks.chunks
  model = "text-embedding-3-small"
  aiclResourceName = "opentofu_embeddings"
}

# Upsert to Pinecone
resource "pinecone_upsert" "store" {
  vectors = resource.naga_embedding.vectors.embeddings
  index = "tofumiso-source"
  namespace = "opentofu"
  aiclResourceName = "opentofu_store"
}

output "files_loaded" {
  value = length(resource.loader_files.proto.files) +
          length(resource.loader_files.plugin.files) +
          length(resource.loader_files.plugin6.files) +
          length(resource.loader_files.providers.files)
}

output "chunks_created" {
  value = length(resource.text_splitter.chunks.chunks)
}
```

---

## RAG Query Workflow

### Query All Three RAGs

```hcl
# query_rags.aicl
terraform {
  required_providers {
    pinecone = { source = "aicl/pinecone" }
    naga = { source = "aicl/naga" }
  }
}

variable "question" {
  type = string
  description = "Question to ask the RAG systems"
}

# Generate query embedding
resource "naga_embedding" "query" {
  text = var.question
  model = "text-embedding-3-small"
  aiclResourceName = "query_embedding"
}

# Query TofuMiso outline
resource "pinecone_query" "outline" {
  query_vector = resource.naga_embedding.query.embedding
  index = "tofumiso-outline"
  namespace = "design"
  top_k = 5
  aiclResourceName = "outline_results"
}

# Query Terramiso source
resource "pinecone_query" "terramiso" {
  query_vector = resource.naga_embedding.query.embedding
  index = "tofumiso-source"
  namespace = "terramiso"
  top_k = 5
  aiclResourceName = "terramiso_results"
}

# Query OpenTofu source
resource "pinecone_query" "opentofu" {
  query_vector = resource.naga_embedding.query.embedding
  index = "tofumiso-source"
  namespace = "opentofu"
  top_k = 5
  aiclResourceName = "opentofu_results"
}

# Synthesize answer with LLM
resource "naga_completion" "answer" {
  model = "gpt-4"
  prompt = <<-EOT
    Question: ${var.question}
    
    Context from TofuMiso Design:
    ${resource.pinecone_query.outline.results}
    
    Context from Terramiso Source:
    ${resource.pinecone_query.terramiso.results}
    
    Context from OpenTofu Source:
    ${resource.pinecone_query.opentofu.results}
    
    Provide a comprehensive answer considering all three sources.
    Highlight any conflicts or differences between sources.
    Recommend the best approach for TofuMiso.
  EOT
  max_tokens = 2000
  aiclResourceName = "synthesized_answer"
}

output "answer" {
  value = resource.naga_completion.answer.response
}
```

---

## Setup Commands

### 1. Create Pinecone Indexes
```bash
# Create indexes (do this once)
pinecone create-index tofumiso-outline --dimension 1536 --metric cosine
pinecone create-index tofumiso-source --dimension 1536 --metric cosine
```

### 2. Load RAG 1 (Outline)
```bash
cd /Users/zacelston/code/terramiso
docker compose run --rm tofu-aicl python3 run.py rag_setup_outline.aicl
```

### 3. Load RAG 2 (Terramiso Source)
```bash
docker compose run --rm tofu-aicl python3 run.py rag_setup_source.aicl
```

### 4. Load RAG 3 (OpenTofu Source)
```bash
docker compose run --rm tofu-aicl python3 run.py rag_setup_opentofu.aicl
```

### 5. Query RAGs
```bash
docker compose run --rm tofu-aicl python3 run.py query_rags.aicl \
  -var="question=How should I implement the ApplyResourceChange RPC?"
```

---

## Example Queries

### Design Questions
```bash
# Query about architecture
tofumiso apply query_rags.aicl -var="question=Should TofuMiso use DynamicValue or Struct for state?"

# Query about protocol
tofumiso apply query_rags.aicl -var="question=What RPCs are required for OpenTofu compatibility?"
```

### Implementation Questions
```bash
# Query about migration
tofumiso apply query_rags.aicl -var="question=How do I migrate the Naga provider to tfplugin6?"

# Query about patterns
tofumiso apply query_rags.aicl -var="question=What's the OpenTofu pattern for schema validation?"
```

### Comparison Questions
```bash
# Compare approaches
tofumiso apply query_rags.aicl -var="question=How does Terramiso's state management differ from OpenTofu's?"

# Find best practices
tofumiso apply query_rags.aicl -var="question=What's the best way to handle provider configuration?"
```

---

## Maintenance

### Update RAGs
```bash
# When outline changes
tofumiso apply rag_setup_outline.aicl

# When source changes
tofumiso apply rag_setup_source.aicl

# When OpenTofu updates
tofumiso apply rag_setup_opentofu.aicl
```

### Monitor Quality
```bash
# Check chunk counts
tofumiso output -state=rag_setup_outline.tfstate chunks_created

# Verify vectors
pinecone describe-index tofumiso-outline
pinecone describe-index tofumiso-source
```

---

## Next Steps

1. ✅ Create AICL files for RAG setup
2. [ ] Run RAG setup workflows
3. [ ] Test query workflow
4. [ ] Use RAGs to guide migration
5. [ ] Update RAGs as design evolves
