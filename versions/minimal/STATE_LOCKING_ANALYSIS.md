# State Locking Analysis

## Question
Does Terramiso need state locking for concurrent operations?

## TL;DR: **NO - State locking is NOT needed in current implementation**

## Current Architecture

### Execution Model (Sequential)
Looking at `src/aicl/core/engine.py` lines 329-332:

```python
for node_id in sorted_nodes:
    with self.tracer.start_as_current_span(f"execute_resource.{node_id}"):
        executor.execute_node(node_id, resource_map)
        self.resource_counter.add(1, {"operation": "create", "resource": node_id})
```

**Resources are executed SEQUENTIALLY in a single loop.**

### State Management (Single Process)
Looking at `src/aicl/state/manager.py`:

```python
def save(self) -> Optional[Path]:
    """Save state to git-tracked file"""
    if not self.current_state:
        return None

    state_file = self.state_dir / f"{self.current_state.experiment_id}.tfstate"
    self.current_state.metadata['last_modified'] = datetime.utcnow().isoformat()

    state_dict = asdict(self.current_state)

    temp_file = state_file.with_suffix('.tfstate.tmp')
    with open(temp_file, 'w') as f:
        json.dump(state_dict, f, indent=2)

    temp_file.replace(state_file)  # Atomic rename
    return state_file
```

**Key observations:**
1. No file locking mechanism implemented
2. No lock files created
3. Uses atomic rename (temp file → final file) for write safety
4. Single in-memory state object

### Workflow Pattern
```
1. Load state (once at start)
2. Execute resources sequentially
3. Save state (once at end)
```

## When Would Locking Be Needed?

### Scenario 1: Parallel Resource Execution (Within a Single Run)
**Status**: NOT IMPLEMENTED

The architecture document mentions:
> "Independent resources execute concurrently"

This implies that resources within a single AICL experiment that do not depend on each other could be executed in parallel. However, the current engine code shows this is not the case:
```python
for node_id in sorted_nodes:  # Sequential loop
    executor.execute_node(node_id, resource_map)
```

**Verdict**: Resources are executed sequentially. If this were to be changed to run in parallel (e.g., using a thread pool), then state locking **would be required** to prevent race conditions when multiple threads try to update the single in-memory state object and write to the state file.

### Scenario 2: Parallel Experiment Runs (Multiple Independent Runs)
**Status**: SAFE WITHOUT LOCKING

As you pointed out, this is the more likely meaning of "parallel execution" in the context of running multiple AICL experiments (e.g., in a CI/CD pipeline or a test suite).

The system is inherently safe in this scenario because each experiment run is associated with a unique `experiment_id`, which determines its state file name:
```python
state_file = self.state_dir / f"{self.current_state.experiment_id}.tfstate"
```

Since each parallel run writes to a different state file (e.g., `exp1.tfstate`, `exp2.tfstate`), there is no shared resource and thus no risk of conflict.

**Verdict**: No locking is needed for running multiple independent experiments in parallel.

### Scenario 3: Same Experiment Running Twice Simultaneously
**Status**: UNSAFE BUT UNLIKELY

If you manually run the same experiment in two terminals:
```bash
# Terminal 1
docker compose run --rm tofu-aicl python3 run.py experiments/test.aicl

# Terminal 2 (at the same time)
docker compose run --rm tofu-aicl python3 run.py experiments/test.aicl
```

**What happens:**
1. Both load the same state file
2. Both execute resources independently
3. Both try to save state
4. Last write wins (race condition)

**Verdict**: This is a user error scenario, not a system design issue.

## Architecture Document vs Reality

### Document Says (line 64):
> "State locking for concurrent operations"

### Reality:
- No concurrent operations implemented
- No locking mechanism exists
- Sequential execution only

### Document Says (lines 115-119):
> "Parallel Execution
> - Independent resources execute concurrently
> - Dependency graph determines safe parallelism
> - Configurable max concurrency"

### Reality:
- Dependency graph exists (planner.py)
- Topological sort is performed
- But execution is still sequential (for loop)

## Recommendation

### Short Term: Update Documentation
The architecture document should reflect actual implementation:

```markdown
## Execution Model

### Sequential Execution (Current)
- Resources execute one at a time in dependency order
- Topological sort ensures dependencies are satisfied
- No concurrent state modifications
- No locking required

### Future: Parallel Execution (Planned)
- Independent resources could execute concurrently
- Would require state locking mechanism
- Configurable max concurrency
```

### Medium Term: If Implementing Parallel Execution

**Then** you would need locking:

```python
import fcntl  # File locking on Unix
import time

class StateManager:
    def __init__(self, state_dir: str = "./terraform.tfstate.d"):
        self.state_dir = Path(state_dir)
        self.state_dir.mkdir(parents=True, exist_ok=True)
        self.current_state: Optional[StateFile] = None
        self._lock_file = None
    
    def acquire_lock(self, experiment_id: str, timeout: int = 30):
        """Acquire exclusive lock on state file"""
        lock_path = self.state_dir / f"{experiment_id}.tfstate.lock"
        self._lock_file = open(lock_path, 'w')
        
        start_time = time.time()
        while True:
            try:
                fcntl.flock(self._lock_file, fcntl.LOCK_EX | fcntl.LOCK_NB)
                return
            except (IOError, BlockingIOError):
                if time.time() - start_time >= timeout:
                    raise TimeoutError("Could not acquire state lock")
                time.sleep(0.1)

    def release_lock(self):
        """Release state lock"""
        if self._lock_file:
            fcntl.flock(self._lock_file, fcntl.LOCK_UN)
            self._lock_file.close()
            self._lock_file = None

    def save(self):
        # ... acquire lock before write ...
        self.acquire_lock(self.current_state.experiment_id)
        try:
            # ... existing save logic ...
        finally:
            self.release_lock()
```

## Conclusion

**State locking is NOT required for the current implementation.** You are correct in your assessment. The system's design supports two potential types of parallelism:

1.  **Parallel Experiment Runs**: This is safe without locking due to each experiment using a separate state file.
2.  **Parallel Resource Execution (within a run)**: This is not implemented. If it were, locking would become necessary.

The architecture document is slightly ambiguous and should be updated to clarify this distinction. The mention of "State locking" is a forward-looking statement for a potential future feature, not a description of the current state.
