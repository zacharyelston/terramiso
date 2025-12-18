# GET /documents/{document_id}/chunks/{chunk_id}

**Source**: OpenAPI Spec

---

# GET /documents/{document_id}/chunks/{chunk_id}

Get Document Chunk

## Description

Gets a document chunk by its document and chunk ID.


## Parameters

- **document_id** (path): The id of the document.
- **chunk_id** (path): The ID of the chunk.
- **partition** (header): An optional partition to scope the request to. If omitted, accounts created after 1/9/2025 will have the request scoped to the default partition, while older accounts will have the request scoped to all partitions. Older accounts may opt in to strict partition scoping by contacting support@ragie.ai. Older accounts using the partitions feature are strongly recommended to scope the request to a partition.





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



