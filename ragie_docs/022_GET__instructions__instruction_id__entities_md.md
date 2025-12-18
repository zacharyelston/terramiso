# GET /instructions/{instruction_id}/entities

**Source**: OpenAPI Spec

---

# GET /instructions/{instruction_id}/entities

Get Instruction Extracted Entities

## Description

No description


## Parameters

- **instruction_id** (path): The ID of the instruction.
- **cursor** (query): An opaque cursor for pagination
- **page_size** (query): The number of items per page (must be greater than 0 and less than or equal to 100)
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

### 422

Validation Error



