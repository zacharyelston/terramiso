# DELETE /documents/{document_id}

**Source**: OpenAPI Spec

---

# DELETE /documents/{document_id}

Delete Document

## Description

No description


## Parameters

- **document_id** (path): The id of the document.
- **async** (query): If true, performs document deletion asynchronously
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

### 202

Accepted

### 422

Validation Error



