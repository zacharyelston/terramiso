# Dual RAG Strategy for Codebase Analysis

## The Problem

When building RAG systems for codebases, mixing code and design docs in the same index causes issues:

1. **Code Drift** - Design docs become outdated, but code is always current
2. **Context Dilution** - Design philosophy overwhelms implementation details
3. **Accuracy Issues** - LLM may cite outdated design docs instead of actual code
4. **Priority Confusion** - All context treated equally, but code should be trusted more

## The Solution: Separate RAG Indices with Priority Weighting

### Architecture

```
┌─────────────────────────────────────────────────────────┐
│  Pinecone Index: terramiso-codebase                     │
│                                                          │
│  ┌────────────────────────────────────────────────┐    │
│  │  Namespace: "standards" (weight: 2.0)          │    │
│  │  - ARCHITECTURE*.md                            │    │
│  │  - DESIGN_PATTERNS.md                          │    │
│  │  - CODING_STANDARDS.md                         │    │
│  │  Priority: CRITICAL                            │    │
│  └────────────────────────────────────────────────┘    │
│                                                          │
│  ┌────────────────────────────────────────────────┐    │
│  │  Namespace: "code" (weight: 1.5)               │    │
│  │  - src/**/*.py                                 │    │
│  │  - Actual implementation                       │    │
│  │  Priority: HIGH                                │    │
│  └────────────────────────────────────────────────┘    │
│                                                          │
│  ┌────────────────────────────────────────────────┐    │
│  │  Namespace: "design" (weight: 1.0)             │    │
│  │  - docs/**/*.md                                │    │
│  │  - README files                                │    │
│  │  Priority: MEDIUM                              │    │
│  └────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────┘
```

### Query Strategies

#### Strategy 1: Code-Only (Implementation Questions)
**Question:** "How does the engine start providers?"

```hcl
resource "pinecone_query" "code_only" {
  namespace = "code"
  top_k = 5
  filter = { priority = "high" }
}
```

**Benefits:**
- ✅ Most accurate for "how it works"
- ✅ No outdated design doc interference
- ✅ Fast and focused

**Use for:**
- Implementation details
- Debugging
- Code reviews
- Refactoring

---

#### Strategy 2: Weighted Multi-Namespace (Best Practices)
**Question:** "What's the best way to add a new provider?"

```hcl
# Query all namespaces, apply weights
locals {
  weighted_results = [
    for result in all_results : {
      score = result.score * result.metadata.weight
      text = result.text
    }
  ]
}
```

**Priority Order:**
1. Standards (2.0x) - Architecture patterns
2. Code (1.5x) - Actual implementation
3. Design (1.0x) - Context and rationale

**Benefits:**
- ✅ Standards always prioritized
- ✅ Code implementation trusted over docs
- ✅ Design provides context without overwhelming

**Use for:**
- Best practices questions
- New feature planning
- Architecture decisions
- Onboarding

---

#### Strategy 3: Design + Standards (Why Questions)
**Question:** "Why was the provider system designed this way?"

```hcl
resource "pinecone_query" "design_focused" {
  # Query design and standards namespaces
  filter = { 
    priority = ["critical", "medium"]
  }
}
```

**Benefits:**
- ✅ Gets architectural rationale
- ✅ Explains design decisions
- ✅ Historical context

**Use for:**
- Understanding decisions
- Architecture reviews
- Documentation
- Training

---

## Implementation Options

### Option A: Pinecone Namespaces (Recommended)
```hcl
resource "pinecone_upsert" "code" {
  index_name = "terramiso-codebase"
  namespace = "code"
  metadata = {
    type = "code"
    priority = "high"
    weight = 1.5
  }
}

resource "pinecone_upsert" "design" {
  index_name = "terramiso-codebase"
  namespace = "design"
  metadata = {
    type = "design"
    priority = "medium"
    weight = 1.0
  }
}
```

**Pros:**
- ✅ Single index (simpler management)
- ✅ Logical separation
- ✅ Easy to query individually or combined
- ✅ Cost-effective

**Cons:**
- ⚠️ Namespaces share quota

---

### Option B: Metadata Filtering
```hcl
resource "pinecone_upsert" "all_content" {
  index_name = "terramiso-codebase"
  metadata = {
    content_type = "code" | "design" | "standard"
    priority = "critical" | "high" | "medium"
    weight = 2.0 | 1.5 | 1.0
  }
}
```

**Pros:**
- ✅ Flexible filtering
- ✅ Single namespace

**Cons:**
- ⚠️ All content in one namespace
- ⚠️ Harder to isolate queries

---

### Option C: Separate Indices
```hcl
resource "pinecone_upsert" "code_index" {
  index_name = "terramiso-code"
}

resource "pinecone_upsert" "design_index" {
  index_name = "terramiso-design"
}
```

**Pros:**
- ✅ Complete isolation
- ✅ Independent scaling

**Cons:**
- ❌ More expensive (2+ indices)
- ❌ Complex to query both
- ❌ Harder to manage

---

## Example: Adding a New Provider

### Bad Approach (Single Index)
```
Query: "How do I add a new provider?"

Results (mixed):
1. [Design Doc] "Providers follow a plugin architecture..." (outdated)
2. [Code] "def _start_providers_subprocess()..." (current)
3. [Design Doc] "We plan to support Docker..." (future, not current)
4. [Code] "USE_SUBPROCESS_MODE = os.getenv..." (current)

Problem: LLM gets confused by outdated design docs
```

### Good Approach (Dual RAG)
```
Query: "How do I add a new provider?"

Step 1: Query standards namespace (weight: 2.0)
- "Provider interface must implement gRPC..."
- "All providers must have config.yaml..."

Step 2: Query code namespace (weight: 1.5)
- "def _start_providers_subprocess()..."
- "class ProviderContainer..."

Step 3: Query design namespace (weight: 1.0)
- "Provider architecture overview..."

Result: LLM gets standards first, then actual code, then context
```

---

## Metadata Schema

### Code Namespace
```json
{
  "id": "code-engine-123",
  "metadata": {
    "type": "code",
    "priority": "high",
    "weight": 1.5,
    "file_path": "src/aicl/core/engine.py",
    "function": "_start_providers_subprocess",
    "language": "python",
    "last_modified": "2025-10-13"
  }
}
```

### Design Namespace
```json
{
  "id": "design-arch-456",
  "metadata": {
    "type": "design",
    "priority": "medium",
    "weight": 1.0,
    "file_path": "docs/ARCHITECTURE.md",
    "section": "Provider System",
    "created": "2025-01-15"
  }
}
```

### Standards Namespace
```json
{
  "id": "standard-provider-789",
  "metadata": {
    "type": "standard",
    "priority": "critical",
    "weight": 2.0,
    "file_path": "ARCHITECTURE_EXPLAINED.md",
    "category": "provider-interface",
    "version": "1.0"
  }
}
```

---

## Testing the Experiments

### Simple Test (No Pinecone Required)
```bash
./docker-run.sh test experiments/simple-dual-rag.aicl
```

This compares three approaches:
1. Code-only
2. Weighted (code + design)
3. Design-first (wrong)

### Full Test (Requires Pinecone)
```bash
./docker-run.sh test experiments/dual-rag-codebase-analysis.aicl
```

This demonstrates:
1. Indexing code, design, and standards separately
2. Querying with different strategies
3. Weighted result merging
4. LLM analysis with priority context

---

## Benefits Summary

### ✅ Accuracy
- Code is always current
- Standards are always prioritized
- Design docs don't mislead

### ✅ Flexibility
- Query code-only for implementation
- Query all for best practices
- Query design for rationale

### ✅ Maintainability
- Update code without touching design
- Update design without affecting code queries
- Clear separation of concerns

### ✅ Performance
- Smaller result sets per namespace
- Faster queries
- Better relevance

---

## Recommendation for Terramiso

**Use Option A: Pinecone Namespaces**

```hcl
# Index structure
index_name = "terramiso-codebase"

namespaces = {
  "standards" = { weight = 2.0, priority = "critical" }
  "code"      = { weight = 1.5, priority = "high" }
  "design"    = { weight = 1.0, priority = "medium" }
}

# Query patterns
implementation_query = query(namespace="code")
best_practices_query = query(all_namespaces, weighted=true)
rationale_query = query(namespaces=["standards", "design"])
```

This gives you:
- ✅ Single index (cost-effective)
- ✅ Logical separation (clear boundaries)
- ✅ Flexible querying (code-only or weighted)
- ✅ Priority enforcement (standards always win)
- ✅ Easy to maintain (update one namespace at a time)

---

## Next Steps

1. Run `simple-dual-rag.aicl` to see the difference
2. Review the output comparisons
3. Implement the namespace strategy in your RAG system
4. Test with real codebase questions
5. Adjust weights based on results
