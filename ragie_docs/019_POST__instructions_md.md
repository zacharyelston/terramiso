# POST /instructions

**Source**: OpenAPI Spec

---

# POST /instructions

Create Instruction

## Description

Create a new instruction. Instructions are applied to documents as they are created or updated. The results of the instruction are stored as structured data in the schema defined by the `entity_schema` parameter. The `prompt` parameter is a natural language instruction which will be applied to documents. This feature is in beta and may change in the future.




## Request Body

**Content-Type**: application/json

```json
{
  "$ref": "#/components/schemas/CreateInstructionParams"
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

### 422

Validation Error



