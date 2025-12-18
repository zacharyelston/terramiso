# Ragie MCP Server - Answera Partition Setup

## Configuration Complete ✅

The Ragie MCP server has been configured to target the **"answera" partition** by default.

## Changes Made

### 1. MCP Server (`mcp_ragie_server.py`)
- **Default partition**: Set to "answera" for all retrieve queries
- **Schema update**: Partition parameter now defaults to "answera"
- **Implementation**: Retrieve function uses "answera" if no partition specified

### 2. Claude Desktop Config
- **Location**: `/Users/zacelston/Library/Application Support/Claude/claude_desktop_config.json`
- **Server added**: `ragie` MCP server
- **Command**: `python3 /Users/zacelston/code/terramiso/mcp_ragie_server.py`
- **API Key**: Configured with correct key for answera partition

## Usage

After restarting Claude Desktop, you can now:

### Query Answera Documents
```
"Search my Ragie documents for information about Campylobacter detection methods"
```

The query will automatically search the "answera" partition containing your 43 microbiology documents.

### Override Partition (if needed)
```
"Search the default partition for Salmonella information"
```

You can still specify a different partition if needed.

### Upload to Answera
```
"Upload this PDF to Ragie in the answera partition"
```

## Available Documents (43 total)

### Bacterial Taxonomy
- Ch. 3 Clostridia in foods
- Ch. 4 Bacillus
- Ch. 14 Shigella
- Ch. 15 Yersinia
- Ch. 18 Vibrio
- Ch. 19 Campylobacter
- Ch. 22 Flavobacteria
- Ch. 23 Yeasts and Moulds

### Testing Methods
- Romer RapidChek Select S. Enteritidis
- 2014 Bird et al. 3M method modification AOAC
- ABMtutorial

### Reference Materials
- Summary of organisms and recommended media
- RV Broth protocols
- Culture media guides

## Example Queries

### Method Comparison
```
"Compare the sensitivity and specificity of different Salmonella detection methods"
```

### Protocol Information
```
"What enrichment media should I use for Campylobacter isolation?"
```

### Regulatory Compliance
```
"What are the AOAC requirements for Vibrio testing?"
```

### Troubleshooting
```
"Why might I get false positives with Shigella detection?"
```

### Cross-Reference
```
"Which bacterial species are related to foodborne illness?"
```

## Technical Details

### API Configuration
- **Base URL**: `https://api.ragie.ai`
- **Partition**: `answera` (default)
- **Top K**: 8 results (default)
- **Reranking**: Enabled by default
- **Timeout**: 60 seconds

### MCP Tools Available
1. **ragie_retrieve** - Query documents (defaults to answera)
2. **ragie_upload_document** - Upload new documents
3. **ragie_list_documents** - List all documents
4. **ragie_delete_document** - Remove documents

## Next Steps

1. **Restart Claude Desktop** to load the new configuration
2. **Test the connection** with a simple query
3. **Explore the knowledge base** with specific microbiology questions

## Troubleshooting

If queries return no results:
1. Verify Claude Desktop was restarted
2. Check that documents are in "answera" partition (not "default")
3. Ensure API key is correct in config
4. Check MCP server logs for errors

## Benefits

✅ **Automatic partition targeting** - No need to specify "answera" each time
✅ **43 documents indexed** - Comprehensive microbiology knowledge base
✅ **Fast retrieval** - Optimized for food safety and bacterial testing queries
✅ **Intelligent reranking** - Most relevant results first
✅ **Cross-document connections** - Find relationships between methods and organisms

---

**Status**: Ready to use! Restart Claude Desktop and start querying your microbiology knowledge base.
