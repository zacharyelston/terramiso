# Terramiso v3 State Design: Experimentation & Evaluation

## Core Insight

**State is optional for operation execution, but essential for experimentation.**

Terramiso's purpose is to test methods of interacting with AI tools, capture outputs, and grade results. This requires comprehensive state management for:

1. **Replay**: Re-run experiments with same inputs
2. **Review**: Analyze AI responses across iterations
3. **Regrade**: Apply different evaluation methods to past results
4. **Compare**: Diff outputs across runs
5. **Audit**: Track what was tried and what worked

## State Philosophy

### OpenTofu State
**Purpose**: Track real-world infrastructure  
**Required**: Yes (infrastructure must be tracked)  
**Storage**: Remote state (S3, Azure Blob)  
**Format**: JSON with resource state

### Terramiso State
**Purpose**: Track experiments and enable analysis  
**Required**: Optional for execution, essential for experimentation  
**Storage**: Document database (MongoDB, DynamoDB)  
**Format**: Rich documents with full context

## State Document Structure

### Experiment Run Document

```json
{
  "_id": "run_2025-01-24_abc123",
  "version": "1.0",
  "terramiso_version": "3.0.0",
  
  "metadata": {
    "run_id": "abc123",
    "timestamp": "2025-01-24T15:30:00Z",
    "user": "researcher@example.com",
    "project": "rag-evaluation",
    "experiment": "prompt-comparison",
    "iteration": 5,
    "tags": ["gpt-4", "rag", "baseline"]
  },
  
  "configuration": {
    "source": "experiments/rag-eval.aicl",
    "hash": "sha256:...",
    "content": "provider \"openai\" { ... }"
  },
  
  "operations": [
    {
      "type": "retrieval",
      "name": "context",
      "provider": "ragie",
      "
      
      "input": {
        "query": "What is the provider architecture?",
        "partition": "terramiso-design",
        "top_k": 5
      },
      
      "output": {
        "chunks": [...],
        "scores": [0.95, 0.87, 0.82, 0.78, 0.71]
      },
      
      "metadata": {
        "duration_ms": 234,
        "timestamp": "2025-01-24T15:30:01Z"
      }
    },
    {
      "type": "completion",
      "name": "answer",
      "provider": "openai",
      
      "input": {
        "model": "gpt-4-turbo",
        "messages": [...],
        "temperature": 0.7
      },
      
      "output": {
        "content": "The provider architecture...",
        "finish_reason": "stop"
      },
      
      "streaming": {
        "chunks": [
          {"index": 0, "content": "The", "timestamp": "2025-01-24T15:30:02.100Z"},
          {"index": 1, "content": " provider", "timestamp": "2025-01-24T15:30:02.150Z"},
          ...
        ],
        "total_chunks": 45
      },
      
      "metadata": {
        "tokens_used": 1250,
        "cost": 0.025,
        "duration_ms": 3400,
        "model_used": "gpt-4-turbo-2024-04-09"
      }
    }
  ],
  
  "evaluation": {
    "method": "human-review",
    "timestamp": "2025-01-24T16:00:00Z",
    "reviewer": "expert@example.com",
    "scores": {
      "accuracy": 4.5,
      "completeness": 4.0,
      "relevance": 5.0
    },
    "notes": "Good answer, minor factual error in paragraph 2"
  },
  
  "cost": {
    "total": 0.025,
    "by_provider": {
      "openai": 0.025,
      "ragie": 0.000
    }
  },
  
  "status": "completed",
  "errors": []
}
```

## Document Database Choice

### Why Document DB?

1. **Flexible Schema**: Experiments evolve, schema must adapt
2. **Rich Queries**: Query by provider, model, cost, scores
3. **Nested Data**: Operations contain complex nested structures
4. **Time Series**: Experiments are time-ordered
5. **Aggregations**: Analyze trends across runs

### Recommended: MongoDB

**Pros**:
- Flexible document model
- Rich query language
- Aggregation pipeline
- Time-series collections
- Change streams for real-time updates
- Excellent Go and Python drivers

**Schema**:
```javascript
// Collections
experiments.runs          // Individual experiment runs
experiments.evaluations   // Evaluation results
experiments.comparisons   // Cross-run comparisons

// Indexes
db.runs.createIndex({ "metadata.timestamp": -1 })
db.runs.createIndex({ "metadata.experiment": 1, "metadata.iteration": 1 })
db.runs.createIndex({ "operations.provider": 1 })
db.runs.createIndex({ "operations.metadata.model_used": 1 })
db.runs.createIndex({ "cost.total": 1 })
```

### Alternative: DynamoDB

**Pros**:
- Serverless (no management)
- Pay per request
- Good for AWS deployments
- Strong consistency

**Cons**:
- Less flexible queries
- More complex aggregations
- Higher cost at scale

## State Operations

### 1. Record Run

```hcl
# Automatic state recording
provider "terramiso" {
  state_backend = "mongodb"
  state_config = {
    connection_string = env("MONGODB_URI")
    database = "terramiso"
    collection = "runs"
  }
}

# Every operation automatically recorded
operation "completion" "test" {
  provider = openai
  # ... config ...
}
```

### 2. Query Past Runs

```bash
# CLI queries
terramiso state list --experiment=rag-eval
terramiso state show run_abc123
terramiso state query --provider=openai --model=gpt-4
terramiso state compare run_abc123 run_def456
```

### 3. Replay Run

```bash
# Replay with same inputs
terramiso replay run_abc123

# Replay with different provider
terramiso replay run_abc123 --provider=anthropic

# Replay with different model
terramiso replay run_abc123 --model=gpt-4o
```

### 4. Regrade Run

```bash
# Apply new evaluation method
terramiso evaluate run_abc123 --method=llm-judge
terramiso evaluate run_abc123 --method=human-review
terramiso evaluate run_abc123 --method=automated-metrics
```

## State Schema Evolution

### Version 1.0 (Initial)
- Basic operation tracking
- Input/output capture
- Cost and timing

### Version 1.1 (Streaming)
- Streaming chunk capture
- Timing per chunk
- Streaming metadata

### Version 1.2 (Evaluation)
- Multiple evaluation methods
- Scoring rubrics
- Reviewer tracking

### Version 2.0 (Comparison)
- Cross-run comparisons
- Diff visualization
- Trend analysis

## State Backend Configuration

### MongoDB Backend

```hcl
terraform {
  backend "mongodb" {
    connection_string = env("MONGODB_URI")
    database = "terramiso"
    collection = "state"
    
    # Optional: Enable change streams
    watch_changes = true
    
    # Optional: TTL for old runs
    ttl_days = 90
  }
}
```

### Local File Backend (Development)

```hcl
terraform {
  backend "local" {
    path = ".terramiso/state"
    format = "json"  # or "jsonl" for append-only
  }
}
```

### No Backend (Ephemeral)

```hcl
# No backend = no state persistence
# Useful for one-off operations
```

## Query Language

### MongoDB Aggregation Examples

```javascript
// Average cost by model
db.runs.aggregate([
  { $unwind: "$operations" },
  { $group: {
    _id: "$operations.metadata.model_used",
    avg_cost: { $avg: "$operations.metadata.cost" },
    count: { $sum: 1 }
  }}
])

// Best performing prompts
db.runs.aggregate([
  { $match: { "evaluation.scores.accuracy": { $gte: 4.0 } }},
  { $group: {
    _id: "$operations.input.messages",
    avg_score: { $avg: "$evaluation.scores.accuracy" },
    runs: { $sum: 1 }
  }},
  { $sort: { avg_score: -1 }},
  { $limit: 10 }
])

// Cost trends over time
db.runs.aggregate([
  { $group: {
    _id: { $dateToString: { format: "%Y-%m-%d", date: "$metadata.timestamp" }},
    total_cost: { $sum: "$cost.total" },
    runs: { $sum: 1 }
  }},
  { $sort: { _id: 1 }}
])
```

## State Visualization

### Dashboard Queries

```javascript
// Real-time experiment monitoring
db.runs.watch([
  { $match: { "metadata.experiment": "rag-eval" }}
])

// Success rate by provider
db.runs.aggregate([
  { $group: {
    _id: "$operations.provider",
    total: { $sum: 1 },
    errors: { $sum: { $cond: [{ $gt: [{ $size: "$errors" }, 0] }, 1, 0] }}
  }},
  { $project: {
    provider: "$_id",
    success_rate: { $multiply: [{ $divide: [{ $subtract: ["$total", "$errors"] }, "$total"] }, 100] }
  }}
])
```

## State in Protocol

### Updated ExecuteOperation Response

```protobuf
message ExecuteOperation {
    message Response {
        // Existing fields
        DynamicValue new_state = 1;
        bytes private = 2;
        repeated Diagnostic diagnostics = 3;
        
        // Streaming support
        bool is_complete = 4;
        bytes chunk_data = 5;
        int64 chunk_index = 6;
        
        // AI-specific metadata
        int64 tokens_used = 7;
        double cost = 8;
        int64 duration_ms = 9;
        string model_used = 10;
        
        // NEW: State persistence metadata
        string state_id = 11;           // Document ID in state backend
        string run_id = 12;              // Run identifier
        bool state_persisted = 13;       // Whether state was saved
    }
}
```

## Use Cases

### 1. Prompt Engineering

```bash
# Run 10 variations of a prompt
for i in {1..10}; do
  terramiso execute --var="prompt_version=$i"
done

# Compare results
terramiso state compare --experiment=prompt-test --group-by=prompt_version

# Find best performing
terramiso state query --experiment=prompt-test --sort-by=evaluation.accuracy --limit=3
```

### 2. Model Comparison

```bash
# Run same prompt across models
terramiso execute --var="model=gpt-4"
terramiso execute --var="model=claude-3-opus"
terramiso execute --var="model=gemini-pro"

# Compare outputs
terramiso state compare --group-by=model --metric=cost
terramiso state compare --group-by=model --metric=accuracy
```

### 3. RAG Evaluation

```bash
# Test different retrieval strategies
terramiso execute --var="top_k=3"
terramiso execute --var="top_k=5"
terramiso execute --var="top_k=10"

# Analyze impact on quality
terramiso state query --experiment=rag-topk --plot=top_k,accuracy
```

### 4. Cost Optimization

```bash
# Find expensive operations
terramiso state query --sort-by=cost.total --limit=10

# Analyze cost by provider
terramiso state aggregate --group-by=provider --metric=cost.total

# Identify cost spikes
terramiso state query --cost-threshold=1.00 --alert
```

## State Lifecycle

```
1. Configuration Parsed
   ↓
2. Operations Planned
   ↓
3. Run Started → State Document Created
   ↓
4. Operations Execute → State Updated (streaming)
   ↓
5. Run Completed → Final State Saved
   ↓
6. Evaluation Applied → Scores Added
   ↓
7. State Queryable → Analysis & Replay
   ↓
8. TTL Expires (optional) → State Archived/Deleted
```

## Configuration Example

```hcl
# terramiso.hcl

terraform {
  backend "mongodb" {
    connection_string = env("MONGODB_URI")
    database = "terramiso_experiments"
    collection = "runs"
    
    # Automatically capture streaming chunks
    capture_streaming = true
    
    # TTL for old runs (90 days)
    ttl_days = 90
    
    # Enable change streams for real-time monitoring
    watch_changes = true
  }
  
  # Experiment metadata
  experiment {
    name = "rag-evaluation"
    description = "Testing RAG retrieval strategies"
    tags = ["rag", "evaluation", "baseline"]
  }
}

provider "openai" {
  api_key = env("OPENAI_API_KEY")
}

provider "ragie" {
  api_key = env("RAGIE_API_KEY")
}

# Operations automatically tracked in state
operation "retrieval" "context" {
  provider = ragie
  query = var.test_query
  partition = "terramiso-design"
  top_k = var.top_k
}

operation "completion" "answer" {
  provider = openai
  model = var.model
  messages = [
    {
      role = "system"
      content = "You are a helpful assistant."
    },
    {
      role = "user"
      content = "${operation.context.results}\n\nQuestion: ${var.test_query}"
    }
  ]
}

# Evaluation can be added later
evaluation "human_review" {
  operation = operation.answer
  method = "human"
  rubric = {
    accuracy = "1-5 scale"
    completeness = "1-5 scale"
    relevance = "1-5 scale"
  }
}
```

## Summary

**State in Terramiso is:**
- ✅ Optional for execution (operations run without state)
- ✅ Essential for experimentation (replay, review, regrade)
- ✅ Stored in document database (MongoDB recommended)
- ✅ Queryable and analyzable (rich queries, aggregations)
- ✅ Versioned and evolvable (schema can grow)

**State enables:**
- 🔄 Replay experiments with different parameters
- 📊 Analyze trends across runs
- 🎯 Grade outputs with multiple methods
- 💰 Track and optimize costs
- 🔍 Debug and improve prompts
- 📈 Measure progress over time

**This aligns perfectly with Terramiso's purpose: systematic experimentation with AI tools.**
