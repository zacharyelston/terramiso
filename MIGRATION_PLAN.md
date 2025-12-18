# TofuMiso Migration Plan

## Project Rename: Terramiso → TofuMiso

**Rationale:** 
- "Tofu" = OpenTofu foundation
- "Miso" = AI/ML flavor (miso = fermented, transformed - like AI transforms data)
- Clear signal: OpenTofu-compatible with AI extensions

---

## Phase 0: Preparation (Week 1)

### 0.1 Documentation & Planning
- [x] Create migration plan (this document)
- [ ] Update outline to reflect OpenTofu alignment
- [ ] Create RAG knowledge bases:
  - [ ] TofuMiso outline RAG
  - [ ] Current Terramiso source RAG
  - [ ] OpenTofu source RAG
- [ ] Document breaking changes for users

### 0.2 Repository Setup
- [x] Create new branch: `opentofu-alignment`
- [ ] Update project name throughout codebase
- [ ] Update README with new positioning
- [ ] Create CHANGELOG documenting v2.0 breaking changes

### 0.3 Dependencies
- [ ] Add OpenTofu protocol dependencies
- [ ] Add `hashicorp/go-plugin` (if needed)
- [ ] Update protobuf dependencies
- [ ] Set up build system for new protocol

---

## Phase 1: Protocol Migration (Weeks 2-4)

### 1.1 Protocol Definition
- [ ] Copy `tfplugin6.9.proto` to `proto/tfplugin6.proto`
- [ ] Create `proto/tofumiso.proto` with AI extensions
- [ ] Generate Python stubs from new protocol
- [ ] Update gRPC service definitions

**Files to create:**
```
proto/
├── tfplugin6.proto          # OpenTofu base protocol (copied)
├── tofumiso.proto           # TofuMiso AI extensions
└── tofumiso_pb2.py          # Generated Python stubs
```

### 1.2 Core Engine Updates
- [ ] Update `src/aicl/core/engine.py` to use DynamicValue
- [ ] Implement OpenTofu handshake (magic cookie)
- [ ] Add support for all required OpenTofu RPCs
- [ ] Update state manager for DynamicValue format

**Key changes:**
```python
# OLD (Terramiso)
from google.protobuf.struct_pb2 import Struct
attributes = MessageToDict(state.attributes)

# NEW (TofuMiso)
from proto import tfplugin6_pb2
attributes = decode_dynamic_value(state.attributes)  # DynamicValue
```

### 1.3 Parser & Evaluator
- [ ] Update HCL parser for OpenTofu compatibility
- [ ] Ensure variable interpolation matches OpenTofu
- [ ] Add support for OpenTofu-specific features (functions, etc.)
- [ ] Test with real OpenTofu .tf files

### 1.4 State Management
- [ ] Update state file format to use DynamicValue
- [ ] Add migration tool for old state files
- [ ] Implement state versioning
- [ ] Add backward compatibility layer (optional)

---

## Phase 2: Provider Migration (Weeks 5-10)

### 2.1 Provider Base Class
- [ ] Create OpenTofu-compatible provider base class
- [ ] Implement all required OpenTofu RPCs
- [ ] Add optional AI extension RPCs (Execute, Validate)
- [ ] Create provider SDK for easy development

**New provider structure:**
```python
# providers/base_provider.py
class TofuMisoProvider:
    # Required OpenTofu RPCs
    def GetProviderSchema(self, request, context): ...
    def ValidateProviderConfig(self, request, context): ...
    def ConfigureProvider(self, request, context): ...
    def PlanResourceChange(self, request, context): ...
    def ApplyResourceChange(self, request, context): ...
    def ReadResource(self, request, context): ...
    
    # Optional AI Extensions
    def Execute(self, request, context): ...  # Streaming
    def Validate(self, request, context): ...  # Assertions
    def GetCapabilities(self, request, context): ...
```

### 2.2 Migrate Existing Providers

#### Week 5: Naga Provider
- [ ] Update to use DynamicValue
- [ ] Implement full OpenTofu lifecycle
- [ ] Add Execute RPC for streaming responses
- [ ] Add proper schema definition
- [ ] Test with OpenTofu engine

#### Week 6: File Loader Provider
- [ ] Update to OpenTofu protocol
- [ ] Add schema for file operations
- [ ] Implement Plan/Apply/Read lifecycle
- [ ] Test compatibility

#### Week 7: Command Assertion Provider
- [ ] Align with OpenTofu's `local-exec`
- [ ] Add proper schema
- [ ] Implement lifecycle methods
- [ ] Add validation support

#### Week 8: Pinecone Provider
- [ ] Update to DynamicValue format
- [ ] Add OpenTofu-style schema
- [ ] Implement full lifecycle
- [ ] Test vector operations

#### Week 9: Text Splitter Provider
- [ ] Update protocol
- [ ] Add schema definition
- [ ] Implement lifecycle
- [ ] Test chunking operations

#### Week 10: OpenAI/OpenRouter Providers
- [ ] Consolidate into single pattern
- [ ] Update to OpenTofu protocol
- [ ] Add streaming support via Execute
- [ ] Test with real API calls

### 2.3 Provider Testing
- [ ] Create test suite for each provider
- [ ] Test with TofuMiso engine
- [ ] Test with real OpenTofu (if possible)
- [ ] Document any limitations

---

## Phase 3: AI Extensions (Weeks 11-12)

### 3.1 Execute RPC (Streaming)
- [ ] Implement streaming response handler
- [ ] Add progress reporting
- [ ] Support for long-running AI operations
- [ ] Test with LLM providers

### 3.2 Validate RPC (Assertions)
- [ ] Implement assertion framework
- [ ] Add quality scoring support
- [ ] Support for LLM-as-Judge
- [ ] Test with validation scenarios

### 3.3 Capabilities Detection
- [ ] Implement GetCapabilities RPC
- [ ] Add capability flags for providers
- [ ] Update engine to query capabilities
- [ ] Document capability system

---

## Phase 4: OpenTofu Provider Testing (Week 13)

### 4.1 Test with Real OpenTofu Providers
- [ ] Test `hashicorp/local` provider
- [ ] Test `hashicorp/null` provider
- [ ] Test `hashicorp/random` provider
- [ ] Test `hashicorp/aws` provider (if possible)

### 4.2 Compatibility Layer
- [ ] Identify any incompatibilities
- [ ] Implement adapter layer if needed
- [ ] Document limitations
- [ ] Create workarounds for common issues

### 4.3 Integration Testing
- [ ] Test mixed workflows (OpenTofu + AI providers)
- [ ] Test state management across provider types
- [ ] Test dependency resolution
- [ ] Performance testing

---

## Phase 5: Documentation & Launch (Week 14)

### 5.1 Documentation
- [ ] Update all documentation for TofuMiso
- [ ] Create migration guide for Terramiso users
- [ ] Document OpenTofu compatibility
- [ ] Create provider development guide
- [ ] Write tutorials for common patterns

### 5.2 Examples
- [ ] Create example workflows
- [ ] Show OpenTofu provider usage
- [ ] Demonstrate AI extensions
- [ ] Build reference architectures

### 5.3 Communication
- [ ] Announce TofuMiso v2.0
- [ ] Explain breaking changes
- [ ] Highlight new capabilities
- [ ] Provide migration support

---

## RAG Knowledge Base Strategy

### RAG 1: TofuMiso Outline
**Purpose:** Design decisions and architecture

**Sources:**
- `outline/01-vision-and-goals.md` (updated)
- `outline/02-architecture-overview.md` (updated)
- `outline/03-core-components.md` (updated)
- `outline/04-provider-system.md` (updated)
- All other outline documents

**Use Cases:**
- Answer design questions
- Guide implementation decisions
- Ensure consistency
- Generate documentation

### RAG 2: Terramiso Source
**Purpose:** Understand current implementation

**Sources:**
- `src/aicl/**/*.py`
- `providers/**/*.py`
- `tests/**/*.py`
- Current protocol definitions

**Use Cases:**
- Identify code to migrate
- Understand current patterns
- Find dependencies
- Plan refactoring

### RAG 3: OpenTofu Source
**Purpose:** Learn OpenTofu patterns and best practices

**Sources:**
- `/Users/zacelston/code/opentofu/internal/plugin/**/*.go`
- `/Users/zacelston/code/opentofu/internal/providers/**/*.go`
- `/Users/zacelston/code/opentofu/docs/plugin-protocol/*.proto`
- OpenTofu provider examples

**Use Cases:**
- Understand OpenTofu conventions
- Learn provider patterns
- Ensure compatibility
- Adopt best practices

### RAG Integration Workflow

```
User Question → Query all 3 RAGs → Synthesize Answer
                                  ↓
                    Consider: Design + Current + OpenTofu
                                  ↓
                    Generate: Code/Docs/Decisions
```

---

## Success Criteria

### Technical
- [ ] All OpenTofu required RPCs implemented
- [ ] At least 1 real OpenTofu provider works
- [ ] All migrated Terramiso providers work
- [ ] AI extensions (Execute/Validate) functional
- [ ] State migration tool works
- [ ] Test coverage >90%

### Compatibility
- [ ] Can use OpenTofu providers
- [ ] Can use TofuMiso AI providers
- [ ] Can mix both in same workflow
- [ ] State files are OpenTofu-compatible (where possible)

### Documentation
- [ ] Complete migration guide
- [ ] Updated architecture docs
- [ ] Provider development guide
- [ ] Example workflows
- [ ] API reference

### Performance
- [ ] No regression in execution speed
- [ ] Provider startup <2 seconds
- [ ] State operations <100ms
- [ ] Memory usage reasonable

---

## Risk Mitigation

### Risk 1: OpenTofu Provider Incompatibility
**Mitigation:**
- Start with simple providers (local, null)
- Document limitations clearly
- Provide adapter layer if needed
- Focus on AI providers as primary use case

### Risk 2: Breaking Changes Impact
**Mitigation:**
- Provide migration tool
- Maintain v1 branch for legacy users
- Clear communication about changes
- Offer migration support

### Risk 3: Timeline Overrun
**Mitigation:**
- Prioritize core functionality
- Make AI extensions optional
- Release incrementally
- Get early feedback

### Risk 4: Community Confusion
**Mitigation:**
- Clear positioning: "OpenTofu for AI"
- Explain benefits of alignment
- Show concrete examples
- Engage with community early

---

## Rollout Strategy

### Alpha (Week 8)
- Core engine working
- 2-3 providers migrated
- Internal testing only
- Gather feedback

### Beta (Week 12)
- All providers migrated
- AI extensions working
- Limited external testing
- Documentation 80% complete

### v2.0 Release (Week 14)
- Full OpenTofu compatibility
- All features working
- Complete documentation
- Public announcement

---

## Post-Launch

### Ongoing Maintenance
- Track OpenTofu protocol updates
- Maintain compatibility
- Add new AI features
- Grow provider ecosystem

### Community Building
- Create provider SDK
- Encourage contributions
- Build example library
- Foster ecosystem

### Future Enhancements
- More AI extensions
- Advanced observability
- Cloud-native features
- Enterprise features

---

## Next Immediate Steps

1. **Update Outline** (Today)
   - Revise all outline documents for OpenTofu alignment
   - Document new architecture
   - Clarify AI extensions

2. **Create RAG Systems** (This Week)
   - Set up Pinecone indexes
   - Load TofuMiso outline
   - Load Terramiso source
   - Load OpenTofu source

3. **Protocol Work** (Next Week)
   - Copy tfplugin6.9.proto
   - Create tofumiso.proto extensions
   - Generate Python stubs
   - Test basic connectivity

4. **First Provider Migration** (Week After)
   - Start with Naga provider (most important)
   - Validate approach
   - Document learnings
   - Refine process

---

## Timeline Summary

| Phase | Duration | Key Deliverables |
|-------|----------|------------------|
| 0. Preparation | 1 week | Plan, RAGs, setup |
| 1. Protocol | 3 weeks | New protocol, engine updates |
| 2. Providers | 6 weeks | All providers migrated |
| 3. AI Extensions | 2 weeks | Execute, Validate RPCs |
| 4. Testing | 1 week | OpenTofu provider tests |
| 5. Launch | 1 week | Docs, examples, release |
| **Total** | **14 weeks** | **TofuMiso v2.0** |

**Target Launch:** ~3.5 months from now

---

## Status Tracking

- [x] Decision made: Adopt OpenTofu protocol
- [x] New branch created: `opentofu-alignment`
- [x] Migration plan created
- [ ] Outline updated
- [ ] RAG systems created
- [ ] Protocol migration started

**Current Phase:** 0 - Preparation
**Next Milestone:** Updated outline + RAG systems ready
