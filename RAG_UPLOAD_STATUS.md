# Terramiso RAG Upload Status

## Summary

Successfully created 2 RAG partitions in Ragie with curated essential files.

## Partitions Created

### 1. terramiso-design ✅
**Status**: Complete  
**Files**: 21/21 uploaded  
**Purpose**: Design documents, architecture, and planning

**Contents**:
- ARCHITECTURAL_DECISION.md
- REPOSITORY_SCOPE.md
- MIGRATION_PLAN.md
- PROTOCOL_ALIGNMENT_ANALYSIS.md
- Complete outline/ directory (14 files)
- docs/ directory (3 files)

### 2. terramiso-minimal ✅
**Status**: Complete (7/8 files)  
**Purpose**: Minimal AICL implementation reference

**Contents**:
- versions/minimal/README.md
- Core engine files (engine.py, parser.py, executor.py, planner.py)
- State manager
- Example AICL script (query_for_outline.aicl)

**Missing**: cli/main.py (file not found)

### 3. terramiso-opentofu ⏸️
**Status**: Not uploaded  
**Reason**: Skipped to avoid rate limits

**Plan**: Can be added later if needed for OpenTofu reference

## Usage

### Query Design Docs
```python
retrieve(
    query="What is the architecture decision for AICL?",
    partition="terramiso-design",
    top_k=5
)
```

### Query Implementation
```python
retrieve(
    query="How does the AICL parser work?",
    partition="terramiso-minimal",
    top_k=5
)
```

## Rate Limit Details

- **Plan**: Developer (free tier)
- **Limit**: 30 requests per minute
- **Strategy**: 3 second delays between uploads
- **Total uploaded**: 28 files
- **Time taken**: ~2 minutes

## Next Steps

1. ⏳ Wait for Ragie to index documents (may take 5-10 minutes)
2. ⏸️ Test retrieval from both partitions
3. ⏸️ Verify document quality and relevance
4. ⏸️ Add more files if needed (respecting rate limits)
5. ⏸️ Consider OpenTofu partition if needed

## Important Notes

- **Indexing Time**: Ragie needs time to process and index uploaded documents
- **Partition Access**: Use `partition` parameter in retrieve() calls
- **Rate Limits**: Respect 30 requests/minute limit for all operations
- **Old Data**: The "answera" partition still contains old documents (ABM tutorial PDFs)

## Scripts Available

- `scripts/upload_curated.py` - Upload essential files (recommended)
- `scripts/upload_to_ragie_auto.py` - Upload all files (use with caution)
- `scripts/clear_ragie_partition.py` - Clear partition for re-upload
- `scripts/check_ragie_documents.py` - Check what's in Ragie

## Documentation

- `RAGIE_RAG_SETUP.md` - Complete RAG setup guide
- `RAGIE_RATE_LIMITS.md` - Rate limit details and strategies
- `MCP_RAGIE_SETUP.md` - MCP server integration guide
