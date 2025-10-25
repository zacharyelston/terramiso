# GET /documents/{document_id}/content

**Source**: OpenAPI Spec

---

# GET /documents/{document_id}/content

Get Document Content

## Description

Get the content of a document. The `media_type` parameter can be used to request the content in a different format. When requesting as `application/json` additional metadata about the document will be included. If the original document contained content such as images or other non-textual media, this response will include a text description of that media instead of the original file data. Using mime types such as `audio/mpeg` or `video/mp4` will stream the file in a format that can be provided to an audio video player.


## Parameters

- **document_id** (path): The id of the document.
- **media_type** (query): The desired media type of the content to return described as a mime type. An error will be returned if the requested media type is not supported for the document's type.
- **download** (query): Whether to return the content as a file download or a raw stream. If set to `true`, the content will be returned as a named file for download.
- **partition** (header): An optional partition to scope the request to. If omitted, accounts created after 1/9/2025 will have the request scoped to the default partition, while older accounts will have the request scoped to all partitions. Older accounts may opt in to strict partition scoping by contacting support@ragie.ai. Older accounts using the partitions feature are strongly recommended to scope the request to a partition.
- **range** (header): N/A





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



