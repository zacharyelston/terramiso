# Terramiso RAG Setup

This document describes the Ragie RAG (Retrieval-Augmented Generation) setup for the terramiso project.

## Overview

The terramiso codebase is organized into three separate RAG partitions for efficient retrieval:

### 1. terramiso-design
**Purpose**: Design documents, architecture decisions, and planning materials

**Contents**:
- Architecture documentation (`ARCHITECTURAL_DECISION.md`, `PROTOCOL_ALIGNMENT_ANALYSIS.md`)
- Design docs in `/docs`
- Project outlines in `/outline`
- Migration plans and repository scope
- Session summaries and status documents

**Use Cases**:
- Understanding project goals and architecture
- Reviewing design decisions
- Planning new features
- Understanding project evolution

### 2. terramiso-minimal
**Purpose**: Minimal AICL implementation reference

**Contents**:
- Complete `versions/minimal` implementation
- Python source files (`.py`)
- AICL scripts (`.aicl`)
- Configuration files (`.yml`, `.yaml`, `.toml`)
- Implementation documentation

**Use Cases**:
- Understanding AICL language implementation
- Reference for building AICL providers
- Learning minimal viable implementation patterns
- Debugging AICL execution

### 3. terramiso-opentofu
**Purpose**: OpenTofu reference implementation

**Contents**:
- OpenTofu Go source code
- OpenTofu documentation
- RFCs and design proposals
- Plugin protocol documentation

**Use Cases**:
- Understanding Terraform/OpenTofu internals
- Reference for provider development
- Learning HCL processing
- Understanding state management

## Usage

### Upload Documents

Upload all partitions:
```bash
python3 scripts/upload_to_ragie.py
```

Upload specific partition:
```bash
python3 scripts/upload_to_ragie.py terramiso-design
python3 scripts/upload_to_ragie.py terramiso-minimal
python3 scripts/upload_to_ragie.py terramiso-opentofu
```

### Query RAG

Use the Ragie MCP server or API to query specific partitions:

```python
# Query design docs
retrieve(
    query="What is the architecture decision for provider communication?",
    partition="terramiso-design"
)

# Query minimal implementation
retrieve(
    query="How does AICL handle state management?",
    partition="terramiso-minimal"
)

# Query OpenTofu reference
retrieve(
    query="How does Terraform handle provider plugins?",
    partition="terramiso-opentofu"
)
```

### Clear Partitions

To clear and re-upload:
```bash
# Clear specific partition
python3 scripts/clear_ragie_partition.py terramiso-design

# Clear all terramiso partitions
python3 scripts/clear_ragie_partition.py terramiso-design
python3 scripts/clear_ragie_partition.py terramiso-minimal
python3 scripts/clear_ragie_partition.py terramiso-opentofu
```

## Configuration

API key is stored in `.env`:
```bash
RAGIE_API_KEY=tnt_GKCGslFVPkI_iAhLNuIzrZlhTta5ywWH2h6BcECiDuzn4AaUF1mexSU
```

## File Patterns

### Design Docs
- `docs/**/*.md`
- `outline/**/*.md`
- Root level markdown files
- Architecture and planning documents

### Minimal Implementation
- `versions/minimal/**/*.py`
- `versions/minimal/**/*.aicl`
- `versions/minimal/**/*.yml`
- Configuration and documentation

### OpenTofu Reference
- `../../opentofu/**/*.go`
- `../../opentofu/docs/**/*`
- `../../opentofu/rfc/**/*.md`
- Go source and documentation

## Exclusions

Files excluded from upload:
- `__pycache__` and `.pyc` files
- `.git` directories
- `node_modules` and `vendor` directories
- `.terraform` state directories
- Test cache directories

## Metadata

Each uploaded file includes metadata:
- `path`: Relative path from repo root
- `partition`: Partition name
- `type`: File extension/type

## Best Practices

1. **Partition Selection**: Choose the most specific partition for your query
2. **Query Specificity**: Use detailed queries for better retrieval
3. **Reranking**: Enable reranking for complex queries
4. **Regular Updates**: Re-upload when significant changes are made
5. **Metadata Usage**: Use metadata filters to narrow results

## Integration

### MCP Server
The Ragie MCP server (`mcp_ragie_server.py`) provides tools for:
- `ragie_retrieve`: Query documents with partition filtering
- `ragie_upload_document`: Upload new documents
- `ragie_list_documents`: List documents in partitions
- `ragie_delete_document`: Remove documents

### AICL Integration
Use the Ragie provider in AICL scripts:
```aicl
provider ragie {
    partition = "terramiso-minimal"
}

retrieve "How to implement state management" {
    top_k = 10
    rerank = true
}
```

## Maintenance

### Regular Updates
- Upload new design docs as they're created
- Re-upload minimal implementation after significant changes
- Update OpenTofu reference when upgrading versions

### Monitoring
- Check retrieval quality periodically
- Review metadata for accuracy
- Monitor partition sizes

### Cleanup
- Remove outdated documents
- Consolidate duplicate content
- Archive old versions
