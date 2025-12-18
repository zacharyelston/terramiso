# Architecture Overview

## System Architecture

```
┌─────────────────────────────────────────┐
│         TofuMiso Engine                 │
│  Parser → Evaluator → Planner → Executor│
│                ↓                        │
│          State Manager                  │
└─────────────────────────────────────────┘
                 ↓
┌─────────────────────────────────────────┐
│    gRPC (tfplugin6.9 protocol)         │
└─────────────────────────────────────────┘
                 ↓
┌─────────────────────────────────────────┐
│           Providers                     │
│  ┌──────────────┐  ┌─────────────┐    │
│  │   OpenTofu   │  │  TofuMiso   │    │
│  │  (Standard)  │  │ (AI-Extended)│    │
│  └──────────────┘  └─────────────┘    │
└─────────────────────────────────────────┘
                 ↓
┌─────────────────────────────────────────┐
│      External Services                  │
│  Infrastructure + AI APIs               │
└─────────────────────────────────────────┘
```

---

## Core Principles

### 1. OpenTofu Protocol Foundation
- Base: tfplugin6.9 (all required RPCs)
- Extensions: Execute, Validate, GetCapabilities (optional)
- Data format: DynamicValue (msgpack/json)
- Compatible with OpenTofu providers

### 2. Provider Isolation
- Each provider = separate gRPC process
- No shared state between providers
- Graceful failure handling
- Independent lifecycle management

### 3. Declarative Configuration
- HCL syntax (OpenTofu-compatible)
- Resource dependency graph
- Automatic ordering via topological sort
- Reproducible workflows

### 4. Immutable State
- State files are snapshots
- Atomic writes (temp file + rename)
- No concurrent modification (sequential execution)

---

## Execution Flow

### Resource Lifecycle
```
Parse HCL → Build dependency graph → Execute in order
                                           ↓
                                    gRPC to provider
                                           ↓
                                    Update state
```

### Provider Lifecycle
```
1. Start    → Launch gRPC subprocess
2. Configure → Send provider config
3. Execute  → ApplyResourceChange RPC
4. Shutdown → Graceful termination
```

---

## Execution Model

### Current: Sequential
- Resources execute one at a time
- Dependency order enforced
- No state locking needed
- Simple and predictable

### Future: Parallel (Planned)
- Independent resources could run concurrently
- Would require state locking
- Configurable concurrency limits

---

## Error Handling

### Fail-Fast
- Invalid HCL aborts immediately
- Schema validation at parse time
- Provider availability checked before execution

### Graceful Degradation
- Provider failures marked in state
- Partial execution allowed
- Retry logic for transient errors

---

## Observability

### Tracing (OpenTelemetry)
- Span per resource operation
- Provider call tracking
- End-to-end visibility

### Metrics
- Token usage and costs
- API latency
- Success/failure rates

### Logging
- Structured JSON logs
- Contextual information (resource IDs, spans)
