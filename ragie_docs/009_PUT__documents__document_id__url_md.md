# PUT /documents/{document_id}/url

**Source**: OpenAPI Spec

---

# PUT /documents/{document_id}/url

Update Document Url

## Description

Updates a document from a publicly accessible URL. On ingest, the document goes through a series of steps before it is ready for retrieval. Each step is reflected in the status of the document which can be one of [`pending`, `partitioning`, `partitioned`, `refined`, `chunked`, `indexed`, `summary_indexed`, `keyword_indexed`, `ready`, `failed`]. The document is available for retrieval once it is in ready state. The summary index step can take a few seconds. You can optionally use the document for retrieval once it is in `indexed` state. However the summary will only be available once the state has changed to `summary_indexed` or `ready`. PDF files over 2000 pages are not supported in hi_res mode.


## Parameters

- **document_id** (path): The id of the document.
- **partition** (header): An optional partition to scope the request to. If omitted, accounts created after 1/9/2025 will have the request scoped to the default partition, while older accounts will have the request scoped to all partitions. Older accounts may opt in to strict partition scoping by contacting support@ragie.ai. Older accounts using the partitions feature are strongly recommended to scope the request to a partition.



## Request Body

**Content-Type**: application/json

```json
{
  "$ref": "#/components/schemas/UpdateDocumentFromUrlParams"
}
```



## Responses

### 200

Successful Response

### 401

Unauthorized

### 402

Payment Required

### 429

Too Many Requests

### 500

Internal Server Error

### 404

Not Found

### 422

Validation Error



