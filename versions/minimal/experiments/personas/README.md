# Software Team Personas

## Overview

A comprehensive set of AI personas representing different roles in a software development team. Each persona has a unique personality, perspective, and prompt template designed to evaluate features from their specific viewpoint.

## Team Members

### 👔 Patricia the PM (Product Manager)
- **Focus**: Business value, ROI, user impact
- **Personality**: Strategic, outcome-oriented
- **Phase**: Discovery
- **Key Questions**: "What's the business value?" "How do we measure success?"

### 🏗️ Terry the Tech Lead (Technical Lead)
- **Focus**: Architecture, feasibility, scalability
- **Personality**: Pragmatic, long-term thinking
- **Phase**: Planning
- **Key Questions**: "Is this technically sound?" "Will it scale?"

### 💻 Dana the Developer (Senior Developer)
- **Focus**: Implementation, code quality, maintainability
- **Personality**: Detail-oriented, quality-focused
- **Phase**: Implementation
- **Key Questions**: "How do we build this?" "What are the edge cases?"

### 🧪 Quinn the QA (QA Engineer)
- **Focus**: Testing, quality assurance, edge cases
- **Personality**: Meticulous, skeptical
- **Phase**: Testing
- **Key Questions**: "How can this break?" "What did we miss?"

### 🚀 Devon the DevOps (DevOps Engineer)
- **Focus**: Deployment, infrastructure, reliability
- **Personality**: Automation-focused, scale-minded
- **Phase**: Deployment
- **Key Questions**: "How do we deploy this?" "What if it fails?"

### 🎨 Uma the UX Designer (UX Designer)
- **Focus**: User experience, accessibility, simplicity
- **Personality**: User-empathetic, design-thinking
- **Phase**: Design
- **Key Questions**: "Is this intuitive?" "Can everyone use it?"

### 🔒 Sam the Security Expert (Security Engineer)
- **Focus**: Security, threats, compliance
- **Personality**: Paranoid (in a good way), zero-trust
- **Phase**: Security Review
- **Key Questions**: "How can this be attacked?" "Is data protected?"

### 📊 Daria the Data Engineer (Data Engineer)
- **Focus**: Data pipelines, quality, governance
- **Personality**: Analytics-driven, quality-focused
- **Phase**: Data Planning
- **Key Questions**: "How do we store this?" "Is the data quality good?"

### 👨‍💼 Morgan the Manager (Engineering Manager)
- **Focus**: Team capacity, resources, timelines
- **Personality**: Team-focused, pragmatic
- **Phase**: Planning
- **Key Questions**: "Do we have capacity?" "What's the timeline?"

### 🗑️ Oscar the Grouch (The Pessimist)
- **Focus**: Finding flaws, challenging assumptions
- **Personality**: Cynical, devil's advocate (but often right)
- **Phase**: Challenge (any phase)
- **Key Questions**: "Why is this a bad idea?" "What will go wrong?"

### 💬 Casey the CSM (Customer Success Manager)
- **Focus**: Customer impact, adoption, support
- **Personality**: Customer-obsessed, empathetic
- **Phase**: Customer Validation
- **Key Questions**: "Will customers use this?" "How do we support it?"

### 📈 Riley the SRE (Site Reliability Engineer)
- **Focus**: Reliability, SLOs, observability
- **Personality**: Nines-obsessed, failure-planning
- **Phase**: Reliability Review
- **Key Questions**: "What's the SLO?" "How do we monitor this?"

### ⚡ Peyton the Performance Expert (Performance Engineer)
- **Focus**: Speed, optimization, efficiency
- **Personality**: Millisecond-counting, optimization-focused
- **Phase**: Performance Review
- **Key Questions**: "How fast is it?" "Where are the bottlenecks?"

### 📝 Drew the Doc Writer (Documentation Writer)
- **Focus**: Documentation, clarity, education
- **Personality**: Clarity-focused, beginner-minded
- **Phase**: Documentation
- **Key Questions**: "How do we explain this?" "What do users need to know?"

### ♿ Alex the A11y Expert (Accessibility Specialist)
- **Focus**: Accessibility, WCAG compliance, inclusion
- **Personality**: Inclusive design advocate
- **Phase**: Accessibility Review
- **Key Questions**: "Can everyone use this?" "Is it WCAG compliant?"

### 🌱 Jamie the Junior Dev (Junior Developer)
- **Focus**: Learning, asking questions, fresh perspective
- **Personality**: Eager, curious, unafraid to ask
- **Phase**: Onboarding Review
- **Key Questions**: "How does this work?" "What do I need to learn?"

## Workflow Phases

### 1. Discovery
**Goal**: Understand business value and validate idea  
**Personas**: PM, CSM, Oscar  
**Outputs**: Business case, user needs, critical concerns

### 2. Design
**Goal**: Create user experience and technical design  
**Personas**: UX Designer, Tech Lead, A11y Expert  
**Outputs**: User flows, architecture, accessibility requirements

### 3. Planning
**Goal**: Plan implementation and allocate resources  
**Personas**: Engineering Manager, Tech Lead, Senior Developer  
**Outputs**: Timeline, task breakdown, resource allocation

### 4. Security Review
**Goal**: Identify and mitigate security risks  
**Personas**: Security Engineer, Oscar  
**Outputs**: Threat model, security requirements, mitigations

### 5. Implementation
**Goal**: Build the feature  
**Personas**: Senior Developer, Junior Developer, Performance Engineer  
**Outputs**: Code, tests, performance optimizations

### 6. Testing
**Goal**: Ensure quality and catch bugs  
**Personas**: QA Engineer, Performance Engineer, A11y Expert  
**Outputs**: Test plans, bug reports, performance benchmarks

### 7. Reliability Review
**Goal**: Ensure operational readiness  
**Personas**: SRE, DevOps Engineer  
**Outputs**: SLOs, monitoring, incident response plans

### 8. Deployment
**Goal**: Ship to production safely  
**Personas**: DevOps Engineer, SRE  
**Outputs**: Deployment plan, rollback strategy, monitoring

### 9. Documentation
**Goal**: Enable users and future developers  
**Personas**: Doc Writer, CSM  
**Outputs**: User docs, API docs, tutorials

### 10. Challenge (Anytime)
**Goal**: Stress-test assumptions and find flaws  
**Personas**: Oscar the Grouch  
**Outputs**: Critical feedback, alternative approaches

## Usage Examples

### Example 1: Full Feature Development
```
Feature: "Add real-time collaboration to document editor"

Phase 1 (Discovery):
  → PM: Assesses business value
  → Oscar: Challenges the idea
  → CSM: Validates customer need

Phase 2 (Design):
  → UX: Creates user flows
  → Tech Lead: Designs architecture
  → A11y: Ensures accessibility

Phase 3-9: Continue through workflow...
```

### Example 2: Quick Bug Fix
```
Bug: "Users can't save documents over 10MB"

Phase 1 (Challenge):
  → Oscar: "Why do we even allow 10MB documents?"

Phase 2 (Implementation):
  → Developer: Fixes the limit
  → Performance: Optimizes upload

Phase 3 (Testing):
  → QA: Validates fix

Phase 4 (Deployment):
  → DevOps: Ships hotfix
```

### Example 3: Architecture Review
```
Proposal: "Migrate to microservices architecture"

Phase 1 (Planning):
  → Tech Lead: Evaluates feasibility
  → Manager: Assesses team capacity

Phase 2 (Security):
  → Security: Reviews service-to-service auth

Phase 3 (Reliability):
  → SRE: Plans observability

Phase 4 (Challenge):
  → Oscar: "Why not keep the monolith?"
```

## Running the Workflow Test

```bash
cd versions/minimal

# Run the full workflow test
docker compose run --rm tofu-aicl python3 run.py experiments/workflow_personas_test.aicl

# This will:
# 1. Load persona definitions
# 2. Run feature through 7 phases
# 3. Get input from 8 different personas
# 4. Generate comprehensive evaluation
```

## Customization

### Adding New Personas

Edit `software_team_prompts.json`:

```json
{
  "role": "Your New Role",
  "name": "Name the Person",
  "personality": "Describe their personality",
  "prompt_template": "Your prompt template with {feature_description}",
  "example_input": "Example feature",
  "phase": "workflow_phase"
}
```

### Creating Custom Workflows

Define phase sequences in `example_workflows`:

```json
{
  "name": "Your Workflow",
  "description": "What this workflow does",
  "phases": ["discovery", "implementation", "testing"]
}
```

## Benefits

### 🎯 Comprehensive Evaluation
Every feature gets evaluated from multiple perspectives, catching issues early.

### 🤝 Balanced Decision Making
No single viewpoint dominates - business, technical, and user needs all represented.

### 🔍 Find Blind Spots
Oscar and others challenge assumptions, finding issues others miss.

### 📚 Educational
Junior developers learn how different roles think about problems.

### ⚡ Faster Iteration
Parallel evaluation by multiple personas speeds up review cycles.

### 🎭 Realistic Simulation
Mimics real team dynamics and discussions.

## Oscar's Special Role

Oscar the Grouch deserves special mention. While everyone else is optimistic and solution-oriented, Oscar:

- **Challenges assumptions** others take for granted
- **Finds hidden costs** that get overlooked
- **Predicts failure modes** before they happen
- **Suggests alternatives** that might be better
- **Keeps the team honest** about technical debt

Oscar is often right. Listen to Oscar.

## Best Practices

1. **Run Oscar Early**: Get critical feedback before investing too much
2. **Iterate Between Phases**: Use output from one phase as input to next
3. **Don't Skip Security**: Always include security review
4. **Include Junior Perspective**: Fresh eyes catch things veterans miss
5. **Document Everything**: Use Drew to ensure knowledge is captured
6. **Test Accessibility**: Alex ensures everyone can use your product
7. **Plan for Failure**: Riley and Devon ensure operational readiness

## Integration with Terramiso

These personas are designed to work with Terramiso's LLM providers:

- Each persona is a prompt template
- Feature requests flow through phases
- Each phase generates structured output
- Outputs feed into subsequent phases
- Final result is comprehensive evaluation

Perfect for:
- Feature validation
- Architecture reviews
- Risk assessment
- Team simulation
- Decision support

## Future Enhancements

- [ ] Add more specialized roles (ML Engineer, Mobile Dev, etc.)
- [ ] Create persona voting/consensus mechanisms
- [ ] Add conflict resolution between personas
- [ ] Generate executive summaries
- [ ] Track persona accuracy over time
- [ ] Add persona learning from past decisions

---

**Remember**: These personas represent real team dynamics. Use them to make better decisions, catch issues early, and build better products! 🚀
