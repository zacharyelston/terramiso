# Terramiso RAG Complete Setup

## ✅ Status: COMPLETE AND WORKING

Successfully created and tested 2 RAG partitions in Ragie for the terramiso project.

## Partitions

### 1. terramiso-design ✅
**Purpose**: Architecture, design decisions, and planning documents  
**Files**: 21 documents  
**Status**: Indexed and queryable

**Contents**:
- ARCHITECTURAL_DECISION.md
- REPOSITORY_SCOPE.md  
- MIGRATION_PLAN.md
- PROTOCOL_ALIGNMENT_ANALYSIS.md
- Complete outline/ directory (14 files)
- docs/ directory (3 files)

**Test Query**: "AICL architecture provider communication"  
**Result**: 2 relevant chunks found ✓

### 2. terramiso-minimal ✅
**Purpose**: Minimal AICL implementation reference  
**Files**: 7 documents  
**Status**: Indexed and queryable

**Contents**:
- versions/minimal/README.md
- Core engine (engine.py, parser.py, executor.py, planner.py)
- State manager
- Example AICL scripts

**Test Query**: "how does the AICL parser work"  
**Result**: 1 relevant chunk found ✓

### 3. terramiso-opentofu ⏸️
**Status**: Not created (skipped to avoid rate limits)  
**Can be added later if needed**

## Usage

### Query via Script (Recommended)
```bash
# Query design docs
python3 scripts/query_rag.py terramiso-design "AICL architecture"

# Query implementation
python3 scripts/query_rag.py terramiso-minimal "parser executor"
```

### Query via MCP Tool
```python
# After MCP server restart
mcp4_retrieve(
    query="AICL provider communication",
    partition="terramiso-design",
    top_k=5
)
```

## Configuration

### API Key
- Stored in `.env`: `RAGIE_API_KEY=tnt_GKCGslFVPkI_iAhLNuIzrZlhTta5ywWH2h6BcECiDuzn4AaUF1mexSU`
- Updated in MCP config: `/Users/zacelston/.codeium/windsurf/mcp_config.json`

### MCP Server Fix
- Changed default partition from "answera" to "default" (line 269)
- Updated schema description to include partition examples (line 103)

### Rate Limits
- **Plan**: Developer (free tier)
- **Limit**: 30 requests per minute
- **Strategy**: 3 second delays between uploads
- **Working**: All uploads completed successfully

## Scripts Available

### Upload Scripts
- `scripts/upload_curated.py` - Upload essential files (rate-limit friendly)
- `scripts/upload_to_ragie_auto.py` - Upload all files (use with caution)

### Query Scripts  
- `scripts/query_rag.py` - Query specific partition
- `scripts/verify_uploads.py` - Verify all partitions

### Management Scripts
- `scripts/clear_ragie_partition.py` - Clear partition for re-upload
- `scripts/check_ragie_documents.py` - Check document API

## Test Results

### Direct API Tests ✅
```
terramiso-design: 8 chunks found
terramiso-minimal: 8 chunks found  
default: 0 chunks (as expected)
```

### Query Tests ✅
```
Design query: 2 relevant results
Minimal query: 1 relevant result
```

## Next Steps

### Immediate
1. ✅ Test MCP tool after server restart
2. ⏸️ Add more curated files if needed
3. ⏸️ Create OpenTofu partition if needed

### Future Enhancements
1. Add more design documents
2. Include experiment results
3. Add provider implementations
4. Consider upgrading Ragie plan for higher limits

## Documentation

- `RAGIE_RAG_SETUP.md` - Complete setup guide
- `RAGIE_RATE_LIMITS.md` - Rate limit details
- `RAG_UPLOAD_STATUS.md` - Upload status
- `TEST_RAG_PARTITIONS.md` - Test results
- `MCP_RAGIE_SETUP.md` - MCP integration guide

## Summary

✅ **28 files uploaded** across 2 partitions  
✅ **Both partitions tested** and working  
✅ **Query scripts created** for easy access  
✅ **MCP server updated** with correct defaults  
✅ **Rate limits respected** (3 second delays)  

The terramiso RAG is now fully operational and ready for use!
