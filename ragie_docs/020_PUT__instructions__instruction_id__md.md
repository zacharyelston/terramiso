# PUT /instructions/{instruction_id}

**Source**: OpenAPI Spec

---

# PUT /instructions/{instruction_id}

Update Instruction

## Description

No description


## Parameters

- **instruction_id** (path): The ID of the instruction.



## Request Body

**Content-Type**: application/json

```json
{
  "$ref": "#/components/schemas/UpdateInstructionParams"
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



