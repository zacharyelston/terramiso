# GET /documents/{document_id}/chunks/{chunk_id}/content

**Source**: OpenAPI Spec

---

# GET /documents/{document_id}/chunks/{chunk_id}/content

Get Document Chunk Content

## Description

Returns the content of a document chunk in the requested format. Can be used to stream media of the content for audio/video documents.


## Parameters

- **document_id** (path): The id of the document.
- **chunk_id** (path): The ID of the chunk.
- **media_type** (query): The desired media type of the content to return described as a mime type. An error will be returned if the requested media type is not supported for the chunk's document type.
- **download** (query): Whether to return the content as a file download or a raw stream. If set to `true`, the content will be returned as a named file for download.
- **partition** (header): An optional partition to scope the request to. If omitted, accounts created after 1/9/2025 will have the request scoped to the default partition, while older accounts will have the request scoped to all partitions. Older accounts may opt in to strict partition scoping by contacting support@ragie.ai. Older accounts using the partitions feature are strongly recommended to scope the request to a partition.
- **range** (header): N/A





## Responses

### 200

Returns the source content of the document chunk.

### 401

Unauthorized

### 402

Payment Required

### 429

Too Many Requests

### 500

Internal Server Error

### 422

Validation Error



