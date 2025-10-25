# Design: A Guide to Managing Jira in Ragie

## 1. Objective

To transform your Jira instance into a queryable, AI-ready knowledge base. This design focuses on a robust metadata strategy that enables precise filtering and powerful RAG queries, allowing you to ask complex questions about your projects, tasks, and team activities.

## 2. The Metadata Strategy: Your Key to Success

Effective management hinges on a multi-layered metadata approach. This combines static metadata set during connection with dynamic metadata pulled directly from Jira.

### Layer 1: Static Metadata (Set in Ragie Connector)

This metadata provides a high-level context for all synced issues. Use this JSON block in the "Metadata" field during the Jira connector setup in Ragie.

```json
{
  "data_source_type": "issue_tracker",
  "jira_instance": "ancera",
  "primary_domain": "devops_and_testing"
}
```

**Rationale**:
- `data_source_type`: Broadly categorizes the data source.
- `jira_instance`: Identifies the specific Jira instance, useful if you connect more in the future.
- `primary_domain`: Describes the main focus of the projects being synced.

### Layer 2: Automatic Metadata (Provided by Ragie)

Ragie's connector automatically extracts these essential fields from every issue. You don't need to configure them, but you *must* use them for filtering.

- `source`: "jira"
- `project_key`: (e.g., "ASD", "DEVOPS")
- `issue_key`: (e.g., "ASD-3545")
- `issue_type`: (e.g., "Story", "Task", "Bug")
- `status`: (e.g., "In Development", "Done", "Backlog")
- `priority`: (e.g., "Priority 3: Medium")

### Layer 3: Dynamic Metadata (Managed within Jira)

This is the most powerful layer. By using Jira's native features consistently, you create a rich set of metadata that Ragie will automatically ingest.

**Best Practices for Your Team:**

1.  **Use `Labels` for Granular Topics**: Labels are perfect for cross-project topics.
    *   **Recommendation**: Standardize on labels like `automation`, `pipeline`, `bff`, `rag`, `monitoring`, `security`.
    *   *Example from your data*: The label `Automate` was found on ticket `ASD-3545`.

2.  **Use `Components` for Product Areas**: Components are ideal for linking issues to specific parts of your codebase or product.
    *   **Recommendation**: Define components like `auth-service`, `api`, `ui`, `jmeter-tests`, `playwright-tests`.
    *   *Example*: An issue related to the BFF service (`DEVOPS-392`) should have a `bff` component.

3.  **Use `Fix Versions` for Releases**: Link issues to specific release cycles.
    *   **Recommendation**: Use versions like `q4-2025-release`, `sprint-23.10.4`.

By managing metadata *at the source* (in Jira), your Ragie knowledge base becomes more powerful automatically with every sync.

## 3. Querying Your Jira Knowledge Base

With this strategy, you can now ask highly specific and useful questions.

### Example 1: Find all open pipeline-related bugs in the 'ASD' project.

```python
# Ragie API Request
{
    "query": "Show me all open bugs related to CI/CD pipelines",
    "filter": {
        "$and": [
            {"source": {"$eq": "jira"}},
            {"project_key": {"$eq": "ASD"}},
            {"issue_type": {"$eq": "Bug"}},
            {"labels": {"$in": ["pipeline", "automation"]}},
            {"status": {"$ne": "Done"}}
        ]
    }
}
```

### Example 2: Summarize recent work on the BFF service.

```python
# Ragie API Request
{
    "query": "What progress has been made on the Backend-for-Frontend service?",
    "filter": {
        "$and": [
            {"source": {"$eq": "jira"}},
            {"components": {"$in": ["bff"]}}
        ]
    }
}
```

### Example 3: Find all of Zac Elston's assigned tasks related to DevOps.

```python
# Ragie API Request
{
    "query": "What are my assigned DevOps tasks?",
    "filter": {
        "$and": [
            {"source": {"$eq": "jira"}},
            {"project_key": {"$eq": "DEVOPS"}},
            {"assignee.display_name": {"$eq": "Zac Elston"}}
        ]
    }
}
```

## 4. Maintenance and Automation

-   **Initial Sync**: After setting up the connector with the static metadata, perform a manual sync.
-   **Regular Syncs**: Rely on Ragie's 4-hour automatic sync to keep the data fresh.
-   **Manual Syncs**: After your team completes a major batch of Jira updates (like sprint planning), trigger a manual sync in the Ragie dashboard to see the results immediately.
-   **Webhooks (Advanced)**: For real-time updates, configure a Ragie webhook to notify a service (like a Slack bot) whenever a Jira sync is complete.

## 5. Summary of Recommendations

1.  **Connect Jira to Ragie**: Use the setup guide I provided earlier.
2.  **Apply Static Metadata**: During setup, use the recommended JSON block to provide high-level context.
3.  **Standardize Jira Usage**: Encourage your team to consistently use `Labels`, `Components`, and `Fix Versions` in Jira. This is the most critical step for long-term success.
4.  **Use Filters in Queries**: Always use metadata filters in your Ragie queries to narrow down the search space and get more accurate, relevant results.
5.  **Sync Strategically**: Use manual syncs after significant updates to ensure your knowledge base is always current.

By following this design, you will create a powerful, self-maintaining system where your team's daily work in Jira automatically enriches your AI's knowledge, enabling you to get fast, accurate answers to complex questions about your operations.
