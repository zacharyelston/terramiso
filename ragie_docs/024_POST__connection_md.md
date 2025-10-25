# POST /connection

**Source**: OpenAPI Spec

---

# POST /connection

Create Connection

## Description

Create a connection. This is only for non-oauth connections such as S3 compatible connections, Freshdesk, and Zendesk.




## Request Body

**Content-Type**: application/json

```json
{
  "$ref": "#/components/schemas/PublicCreateConnection"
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



