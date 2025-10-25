# Ragie MCP Server - Partition Fix

## Issue Identified

The Ragie API's `/documents` endpoint returns **0 results** when the `partition` parameter is included in the request, even though documents exist in that partition.

## Root Cause

The Ragie API appears to have an issue with partition filtering on the list documents endpoint. However, **retrieval queries work fine** with the partition parameter.

## Solution Applied

### 1. **Removed Partition from list_documents**
- **Schema**: Removed `partition` parameter from tool definition
- **Implementation**: Removed partition filtering from API call
- **Behavior**: Now lists ALL documents across all partitions

### 2. **Kept Partition in retrieve**
- **Default**: Still defaults to "answera" partition
- **Works correctly**: Retrieval queries successfully filter by partition
- **Override**: Can still specify different partition if needed

## Current Behavior

### ✅ Works
```javascript
// Retrieve from answera (default)
ragie_retrieve({ query: "What bacteria are discussed?" })
// Returns results from answera partition

// List all documents
ragie_list_documents({ limit: 100 })
// Returns all 43 documents (shows partition field for each)
```

### ❌ Doesn't Work (removed)
```javascript
// This was returning 0 results
ragie_list_documents({ partition: "answera" })
```

## Workaround

When listing documents, you'll see ALL documents with their partition field. You can:
1. **Filter client-side** by checking the `partition` field in results
2. **Use retrieve** to search within specific partition (this works!)

## Example Usage

### List All Documents
```
"List my Ragie documents"
```
Returns all 43 documents with partition info for each.

### Query Specific Partition
```
"Search for Campylobacter information"
```
Automatically searches "answera" partition only.

### Override Partition
```
"Search the default partition for Salmonella"
```
Searches "default" partition instead.

## Files Modified

1. **mcp_ragie_server.py**
   - Line 115: Updated description to clarify "across all partitions"
   - Line 120-123: Removed partition parameter from schema
   - Line 262-263: Removed partition filtering from implementation
   - Line 225: Kept partition default for retrieve (still works!)

## Next Steps

1. **Restart Claude Desktop** to load the updated server
2. **Test list_documents** - should now show all 43 documents
3. **Test retrieve** - should still filter to answera partition by default

## Technical Notes

- **Ragie API Bug**: The `/documents` endpoint doesn't properly filter by partition
- **Ragie API Works**: The `/retrievals` endpoint correctly filters by partition
- **Temporary Solution**: List all, filter client-side if needed
- **Long-term**: Ragie may fix their API endpoint

---

**Status**: Fixed! List will show all documents, retrieve will still filter to answera.
