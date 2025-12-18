# Ragie Connections API - Now Available!

## ✅ Added to MCP Server

I've added **3 new tools** to the Ragie MCP server for managing connections:

### 1. **ragie_list_connections**
List all your Ragie connections (Google Drive, Notion, Confluence, etc.)

```
"List my Ragie connections"
"Show all data sources connected to Ragie"
```

### 2. **ragie_get_connection**
Get detailed information about a specific connection

```
"Get details about connection abc123"
"Show me the status of my Google Drive connection"
```

### 3. **ragie_sync_connection**
Trigger a manual sync to pull latest data from a connection

```
"Sync my Google Drive connection"
"Trigger a sync for connection abc123"
```

## What are Ragie Connections?

Ragie Connections allow you to automatically sync data from external sources:

### Supported Sources
- **Google Drive** - Sync documents, PDFs, spreadsheets
- **Notion** - Sync pages and databases
- **Confluence** - Sync wiki pages
- **SharePoint** - Sync documents
- **Dropbox** - Sync files
- **OneDrive** - Sync documents
- **GitHub** - Sync repositories and documentation
- **GitLab** - Sync repositories
- **Slack** - Sync messages and files
- **And more...**

## How It Works

1. **Create Connection** (via Ragie dashboard)
   - Choose source type (Google Drive, Notion, etc.)
   - Authenticate with OAuth
   - Configure sync settings

2. **Auto-Sync** (scheduled)
   - Ragie automatically syncs new/updated content
   - Configurable sync frequency
   - Incremental updates

3. **Manual Sync** (via MCP)
   - Use `ragie_sync_connection` to trigger immediate sync
   - Useful for testing or urgent updates

## Usage Examples

### List All Connections

**Via Claude Desktop:**
```
"List my Ragie connections"
```

**Response:**
```json
{
  "connections": [
    {
      "id": "conn_abc123",
      "name": "My Google Drive",
      "source_type": "google_drive",
      "status": "active",
      "last_sync": "2025-10-23T19:00:00Z",
      "document_count": 127,
      "enabled": true
    },
    {
      "id": "conn_xyz789",
      "name": "Engineering Notion",
      "source_type": "notion",
      "status": "active",
      "last_sync": "2025-10-23T18:30:00Z",
      "document_count": 43,
      "enabled": true
    }
  ]
}
```

### Get Connection Details

**Via Claude Desktop:**
```
"Get details about my Google Drive connection"
```

**Response:**
```json
{
  "id": "conn_abc123",
  "name": "My Google Drive",
  "source_type": "google_drive",
  "status": "active",
  "enabled": true,
  "created_at": "2025-10-01T10:00:00Z",
  "last_sync": "2025-10-23T19:00:00Z",
  "next_sync": "2025-10-24T01:00:00Z",
  "sync_frequency": "daily",
  "document_count": 127,
  "partition": "default",
  "config": {
    "folder_ids": ["folder_123", "folder_456"],
    "file_types": ["pdf", "docx", "txt"]
  },
  "stats": {
    "total_syncs": 23,
    "successful_syncs": 22,
    "failed_syncs": 1,
    "total_documents_synced": 127
  }
}
```

### Trigger Manual Sync

**Via Claude Desktop:**
```
"Sync my Google Drive connection now"
```

**Response:**
```json
{
  "success": true,
  "connection_id": "conn_abc123",
  "sync_id": "sync_def456",
  "status": "queued",
  "message": "Sync initiated successfully"
}
```

## Use Cases

### 1. **Auto-Sync Documentation**
```
- Connect your company's Google Drive
- Ragie automatically indexes all docs
- Query: "What's our vacation policy?"
- Get instant answers from HR docs
```

### 2. **Knowledge Base from Notion**
```
- Connect your Notion workspace
- Sync engineering wiki pages
- Query: "How do we deploy to production?"
- Get answers from runbooks
```

### 3. **Code Documentation**
```
- Connect GitHub repositories
- Sync README files and docs
- Query: "How do I use the authentication API?"
- Get answers from repo docs
```

### 4. **Customer Support**
```
- Connect Confluence wiki
- Sync support articles
- Query: "How do I reset a password?"
- Get answers from knowledge base
```

## Connection Lifecycle

### 1. **Create** (via Dashboard)
```
1. Go to Ragie dashboard
2. Click "Add Connection"
3. Choose source type
4. Authenticate with OAuth
5. Configure settings
6. Save connection
```

### 2. **Monitor** (via MCP)
```
# List connections
"Show my Ragie connections"

# Check status
"Get details about connection abc123"

# View stats
"How many documents are in my Google Drive connection?"
```

### 3. **Sync** (via MCP)
```
# Manual sync
"Sync my Google Drive connection"

# Check sync status
"What's the status of my last sync?"
```

### 4. **Query** (via MCP)
```
# Query documents from connection
"Search my Google Drive for budget documents"

# Filter by partition
"Search the engineering partition for API docs"
```

## Advanced Features

### Partition Mapping
```json
{
  "connection_id": "conn_abc123",
  "partition": "engineering",
  "description": "All engineering docs go to engineering partition"
}
```

### Metadata Enrichment
```json
{
  "connection_id": "conn_abc123",
  "metadata": {
    "department": "engineering",
    "team": "platform",
    "confidential": true
  }
}
```

### Sync Filters
```json
{
  "connection_id": "conn_abc123",
  "filters": {
    "file_types": ["pdf", "docx"],
    "folders": ["Engineering", "Product"],
    "exclude_patterns": ["**/archive/**", "**/temp/**"]
  }
}
```

## MCP Server Updates

### New Tools Added
```python
# List connections
ragie_list_connections(limit=100)

# Get connection details
ragie_get_connection(connection_id="conn_abc123")

# Trigger sync
ragie_sync_connection(connection_id="conn_abc123")
```

### Total Tools Available
1. ✅ ragie_upload_document
2. ✅ ragie_retrieve
3. ✅ ragie_list_documents
4. ✅ ragie_delete_document
5. ✅ **ragie_list_connections** (NEW)
6. ✅ **ragie_get_connection** (NEW)
7. ✅ **ragie_sync_connection** (NEW)

## Next Steps

1. **Restart Claude Desktop** to load the updated MCP server
2. **Create connections** via Ragie dashboard
3. **Test the new tools**:
   ```
   "List my Ragie connections"
   "Sync my Google Drive connection"
   ```

## Benefits

### Automated Knowledge Base
- ✅ No manual uploads
- ✅ Always up-to-date
- ✅ Incremental syncs
- ✅ Automatic indexing

### Centralized Search
- ✅ Search across all sources
- ✅ Unified query interface
- ✅ Semantic search
- ✅ Metadata filtering

### Easy Management
- ✅ Monitor sync status
- ✅ Trigger manual syncs
- ✅ View connection stats
- ✅ All via Claude Desktop

## Summary

The Ragie Connections API is now fully integrated into your MCP server! You can:

- 📋 **List** all your data source connections
- 🔍 **Get** detailed information about each connection
- 🔄 **Sync** connections manually when needed

**Restart Claude Desktop and try it out!** 🎉

```
"List my Ragie connections"
```
