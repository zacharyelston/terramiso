# PATCH /documents/{document_id}/metadata

**Source**: OpenAPI Spec

---

# PATCH /documents/{document_id}/metadata

Patch Document Metadata

## Description

No description


## Parameters

- **document_id** (path): The id of the document.
- **partition** (header): An optional partition to scope the request to. If omitted, accounts created after 1/9/2025 will have the request scoped to the default partition, while older accounts will have the request scoped to all partitions. Older accounts may opt in to strict partition scoping by contacting support@ragie.ai. Older accounts using the partitions feature are strongly recommended to scope the request to a partition.



## Request Body

**Content-Type**: application/json

```json
{
  "$ref": "#/components/schemas/PatchDocumentMetadataParams"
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



