# Ragie Jira Connector Setup Guide

## Overview

The Ragie Jira connector automatically syncs your Jira Projects, Issues, and Comments to Ragie for RAG queries.

## What Gets Synced

- ✅ **Projects**: All Jira projects you have access to
- ✅ **Issues**: All issues within those projects
- ✅ **Comments**: All comments on those issues

## Setup Steps

### 1. Navigate to Connections

1. Go to Ragie dashboard: https://app.ragie.ai
2. Click **Connections** tab in left navigation
3. Click **Add Connection** button (top right)
4. Select **Jira** from the connector list

### 2. Configure Connection

**API Key Selection**:
- Select an API key from the dropdown
- All documents will be attributed to this API key

**Metadata (Optional)**:
- Add JSON metadata to filter data later
- Example:
  ```json
  {
    "company": "acme",
    "team": "engineering"
  }
  ```

**Import Mode**:
- Choose how documents are processed
- Options: `fast` (default) or `hi_res`

### 3. Authenticate

1. Click **Create Connection**
2. You'll be redirected to Jira to authenticate
3. Grant Ragie permissions to access your Jira data
4. After authentication, you'll be redirected back to Ragie

### 4. Sync Process

- **Initial Sync**: Starts immediately after setup
- **Automatic Sync**: Every 4 hours
- **Manual Sync**: Click ellipsis (...) on connection → "Sync now"

## Querying Your Jira Data

### Basic Query

```bash
# Query across all partitions (including Jira)
python3 scripts/query_rag.py default "project management tasks"
```

### With Metadata Filter

If you set metadata like `{"team": "engineering"}`:

```python
# Using Ragie API
payload = {
    "query": "high priority bugs",
    "filter": {
        "team": {"$eq": "engineering"}
    }
}
```

### Example Queries

```bash
# Find specific issues
"What are the open bugs in project XYZ?"

# Search comments
"What did the team say about the authentication feature?"

# Project status
"What's the status of the Q1 roadmap items?"

# Find by assignee
"What issues are assigned to John?"
```

## Metadata Added by Connector

Ragie automatically adds connector-specific metadata:

- `source`: "jira"
- `project_key`: Jira project key
- `issue_key`: Jira issue key (e.g., "PROJ-123")
- `issue_type`: Type of issue (Bug, Story, Task, etc.)
- `status`: Issue status
- `priority`: Issue priority

## Filtering Examples

### By Project

```python
{
    "filter": {
        "project_key": {"$eq": "PROJ"}
    }
}
```

### By Issue Type

```python
{
    "filter": {
        "issue_type": {"$eq": "Bug"}
    }
}
```

### By Status

```python
{
    "filter": {
        "status": {"$in": ["In Progress", "To Do"]}
    }
}
```

## Sync Behavior

### What Triggers Sync

1. **Automatic**: Every 4 hours
2. **Manual**: "Sync now" button
3. **Smart Detection**:
   - New issues created
   - Existing issues updated
   - Issues deleted
   - Comments added/modified

### Sync Timing

- **Initial sync**: May take several minutes depending on data volume
- **Incremental syncs**: Only changed data is processed
- **Indexing delay**: 5-10 minutes after sync for documents to be queryable

## Connection Limits

You can set a page/document limit on the connection:

- Prevents excessive data ingestion
- Stops processing when limit reached
- Triggers `connection_limit_exceeded` webhook event

## Troubleshooting

### Documents Not Appearing

1. **Wait for indexing**: Allow 5-10 minutes after sync
2. **Check sync status**: Look at connection status in dashboard
3. **Verify permissions**: Ensure Jira permissions are granted
4. **Manual sync**: Trigger a manual sync

### Authentication Issues

1. **Re-authenticate**: Delete and recreate connection
2. **Check Jira permissions**: Verify you have access to projects
3. **API key**: Ensure selected API key is valid

### Query Not Finding Issues

1. **Check partition**: Jira data might be in specific partition
2. **Verify metadata**: Use correct metadata filters
3. **Wait for indexing**: Recent syncs need time to index
4. **Check query**: Try broader search terms

## API Integration

### Create Connection via API

```python
import requests

response = requests.post(
    "https://api.ragie.ai/connections",
    headers={"Authorization": f"Bearer {API_KEY}"},
    json={
        "connector_type": "jira",
        "metadata": {
            "team": "engineering"
        },
        "mode": "fast"
    }
)
```

### Query Jira Data

```python
response = requests.post(
    "https://api.ragie.ai/retrievals",
    headers={"Authorization": f"Bearer {API_KEY}"},
    json={
        "query": "authentication bugs",
        "filter": {
            "source": {"$eq": "jira"},
            "issue_type": {"$eq": "Bug"}
        },
        "top_k": 10
    }
)
```

## Best Practices

### 1. Use Metadata

Add meaningful metadata during setup:
```json
{
    "team": "engineering",
    "product": "api",
    "environment": "production"
}
```

### 2. Set Connection Limits

Prevent excessive data ingestion:
- Set reasonable page limits
- Monitor usage via webhooks

### 3. Organize by Partition

Use partitions to separate:
- Different teams
- Different products
- Different environments

### 4. Regular Syncs

- Don't rely only on 4-hour auto-sync
- Trigger manual syncs after major updates
- Monitor sync status via webhooks

## Webhooks

Monitor sync progress:

```python
# Webhook events
- connection_sync_started
- connection_sync_progress
- connection_sync_finished
- connection_limit_exceeded
```

## Use Cases

### 1. Project Status Reports

Query: "What's the status of all high-priority items?"

### 2. Bug Tracking

Query: "Show me all critical bugs reported this week"

### 3. Team Workload

Query: "What tasks are assigned to the frontend team?"

### 4. Feature Research

Query: "What discussions happened about the new authentication system?"

### 5. Sprint Planning

Query: "What items are in the current sprint?"

## Next Steps

1. ✅ Set up Jira connector in Ragie dashboard
2. ✅ Wait for initial sync to complete
3. ✅ Test queries to verify data is accessible
4. ✅ Set up metadata filters for your use case
5. ✅ Integrate into your application

## Resources

- **Ragie Dashboard**: https://app.ragie.ai
- **Jira Connector Docs**: https://docs.ragie.ai/docs/jira-connection
- **Connections Overview**: https://docs.ragie.ai/docs/connections
- **API Reference**: https://docs.ragie.ai/reference

---

**Note**: This guide was created by querying the Ragie documentation that's now stored in Ragie itself (self-documenting RAG!). Once the `ragie-docs` partition finishes indexing, you can query it directly for more details.
