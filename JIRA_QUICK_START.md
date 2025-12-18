# Jira Connector Quick Start

## TL;DR

1. Go to https://app.ragie.ai → Connections → Add Connection → Jira
2. Select your API key
3. Authenticate with Jira
4. Wait 5-10 minutes for sync + indexing
5. Query your Jira data!

## Setup (5 minutes)

```bash
# 1. Go to Ragie dashboard
open https://app.ragie.ai

# 2. Navigate: Connections → Add Connection → Jira

# 3. Configure:
#    - Select API key
#    - Add metadata (optional): {"team": "your-team"}
#    - Choose import mode: fast
#    - Click "Create Connection"

# 4. Authenticate with Jira when prompted
```

## What Gets Synced

- ✅ All Projects you have access to
- ✅ All Issues in those projects
- ✅ All Comments on those issues

**Sync Schedule**: Every 4 hours (or manual "Sync now")

## Query Examples

### Using Python Script

```bash
# Wait for indexing (5-10 min after sync)
python3 scripts/query_rag.py default "high priority bugs"
python3 scripts/query_rag.py default "what's the status of project XYZ?"
python3 scripts/query_rag.py default "authentication feature discussions"
```

### Using Ragie API

```python
import requests
import os

response = requests.post(
    "https://api.ragie.ai/retrievals",
    headers={"Authorization": f"Bearer {os.getenv('RAGIE_API_KEY')}"},
    json={
        "query": "open bugs in authentication",
        "filter": {
            "source": {"$eq": "jira"},
            "issue_type": {"$eq": "Bug"},
            "status": {"$eq": "Open"}
        },
        "top_k": 10
    }
)

results = response.json()
for chunk in results['scored_chunks']:
    print(f"Issue: {chunk['document_name']}")
    print(f"Content: {chunk['text'][:200]}...")
    print(f"Score: {chunk['score']}\n")
```

## Metadata Filters

Ragie automatically adds:
- `source`: "jira"
- `project_key`: "PROJ"
- `issue_key`: "PROJ-123"
- `issue_type`: "Bug", "Story", "Task"
- `status`: "Open", "In Progress", "Done"
- `priority`: "High", "Medium", "Low"

### Filter by Project

```python
"filter": {"project_key": {"$eq": "MYPROJECT"}}
```

### Filter by Type

```python
"filter": {"issue_type": {"$in": ["Bug", "Task"]}}
```

### Filter by Status

```python
"filter": {"status": {"$ne": "Done"}}
```

## Troubleshooting

**Documents not showing up?**
- Wait 5-10 minutes after sync for indexing
- Check connection status in dashboard
- Try manual "Sync now"

**Can't find specific issues?**
- Use broader search terms
- Check metadata filters
- Verify you have Jira access to those projects

**Authentication failed?**
- Delete connection and recreate
- Verify Jira permissions
- Check API key is valid

## Next Steps

1. Set up connection (5 min)
2. Wait for sync + indexing (10 min)
3. Test queries
4. Add to your application
5. Set up webhooks for sync monitoring (optional)

## Full Documentation

See `JIRA_CONNECTOR_SETUP.md` for complete details.
