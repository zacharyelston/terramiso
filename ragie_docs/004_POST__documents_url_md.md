# POST /documents/url

**Source**: OpenAPI Spec

---

# POST /documents/url

Create Document From Url

## Description

Ingest a document from a publicly accessible URL. On ingest, the document goes through a series of steps before it is ready for retrieval. Each step is reflected in the status of the document which can be one of [`pending`, `partitioning`, `partitioned`, `refined`, `chunked`, `indexed`, `summary_indexed`, `keyword_indexed`, `ready`, `failed`]. The document is available for retrieval once it is in ready state. The summary index step can take a few seconds. You can optionally use the document for retrieval once it is in `indexed` state. However the summary will only be available once the state has changed to `summary_indexed` or `ready`. PDF files over 2000 pages are not supported in hi_res mode.




## Request Body

**Content-Type**: application/json

```json
{
  "$ref": "#/components/schemas/CreateDocumentFromUrlParams"
}
```



## Responses

### 201

Successful Response

### 401

Unauthorized

### 402

Payment Required

### 429

Too Many Requests

### 500

Internal Server Error

### 400

Bad Request

### 422

Validation Error



