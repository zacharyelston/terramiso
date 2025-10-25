# Persona System - Usage Guide

## Quick Start

### Run a Simple Persona Evaluation

```bash
# Single persona
docker compose run --rm tofu-aicl python3 run.py experiments/test_single_persona.aicl

# Quick 3-persona workflow
docker compose run --rm tofu-aicl python3 run.py experiments/n1n_quick_workflow.aicl

# Full 14-persona workflow
docker compose run --rm tofu-aicl python3 experiments/run_full_n1n_workflow.py
```

### Extract Responses

```python
import json

with open('terraform.tfstate.d/default-exp.tfstate') as f:
    state = json.load(f)

# Get specific persona response
pm_response = state['resources']['naga_completion-pm_review']['attributes']['response']
print(pm_response)
```

## Creating Your Own Workflow

### 1. Define Your Feature

```hcl
locals {
  feature = "Your feature description here"
}
```

### 2. Add Personas

```hcl
resource "naga_completion" "pm_review" {
  model = "gpt-4o-mini-2024-07-18"
  prompt = "As PM, evaluate: ${local.feature}"
  max_tokens = 500
  temperature = 0.7
  aiclResourceName = "pm_review"
}
```

### 3. Chain Personas (Optional)

```hcl
resource "naga_completion" "tech_review" {
  model = "gpt-4o-mini-2024-07-18"
  prompt = <<-EOT
    As Tech Lead, review this feature:
    ${local.feature}
    
    PM Assessment: ${resource.naga_completion.pm_review.response}
    
    Provide technical architecture.
  EOT
  max_tokens = 800
  temperature = 0.7
  aiclResourceName = "tech_review"
}
```

## Available Personas

### Discovery Phase
- **Patricia (PM)**: Business value, ROI, priority
- **Oscar (Grouch)**: Devil's advocate, find flaws
- **Casey (CSM)**: Customer impact, support needs

### Technical Planning
- **Terry (Tech Lead)**: Architecture, complexity
- **Morgan (Manager)**: Resources, timeline, risks

### Security & Compliance
- **Sam (Security)**: Threats, vulnerabilities, compliance

### Implementation
- **Dana (Senior Dev)**: Task breakdown, implementation plan
- **Jamie (Junior Dev)**: Questions, learning opportunities

### Quality Assurance
- **Quinn (QA)**: Test scenarios, edge cases
- **Peyton (Performance)**: Performance implications

### Operations
- **Devon (DevOps)**: Deployment strategy, CI/CD
- **Riley (SRE)**: Reliability, monitoring, SLOs

### Documentation
- **Drew (Doc Writer)**: Documentation needs, user guides

### Final Review
- **Oscar (Final)**: Last reality check, go/no-go

## Best Practices

### 1. Keep Prompts Focused
```hcl
# Good - specific and concise
prompt = "As PM, assess business value and priority. 200 words max."

# Avoid - too vague
prompt = "What do you think about this?"
```

### 2. Set Appropriate Token Limits
- Quick assessments: 300-500 tokens
- Detailed analysis: 800-1200 tokens
- Implementation plans: 1500-2000 tokens

### 3. Use Temperature Wisely
- `0.3-0.5`: Technical accuracy, security reviews
- `0.7`: Balanced creativity and accuracy
- `0.8-0.9`: Creative brainstorming, Oscar's critiques

### 4. Chain Context Appropriately
```hcl
# Pass relevant context to next persona
prompt = <<-EOT
  Feature: ${local.feature}
  PM says: ${resource.naga_completion.pm.response}
  
  Now provide technical assessment.
EOT
```

## Response Structure

Each persona response includes:

```json
{
  "response": "The LLM's text output",
  "model": "gpt-4o-mini-2024-07-18",
  "usage": {
    "prompt_tokens": 150,
    "completion_tokens": 300,
    "total_tokens": 450
  },
  "cost": {
    "total_usd": 0.000675,
    "source": "estimated"
  },
  "performance": {
    "response_time_ms": 1250,
    "latency_ms": 1250,
    "tokens_per_second": 240
  }
}
```

## Example Workflows

### Quick Feature Validation (3 personas)
1. PM - Business case
2. Oscar - Find problems
3. Tech Lead - Feasibility

### Full Feature Development (14 personas)
1. Discovery (PM, Oscar, CSM)
2. Technical Planning (Tech Lead, Manager)
3. Security Review
4. Implementation (Senior Dev, Junior Dev)
5. Testing (QA, Performance)
6. Operations (DevOps, SRE)
7. Documentation
8. Final Review (Oscar)

### Security-Focused Review (4 personas)
1. Security Engineer - Threat model
2. SRE - Operational security
3. DevOps - Deployment security
4. Oscar - Attack scenarios

## Troubleshooting

### No Response in State
```bash
# Verify the fix is applied
docker compose run --rm tofu-aicl grep -n "naga_completion" /app/providers/naga/server.py

# Should show line 76 with naga_completion in the list
```

### Variable Not Interpolating
Currently, `${local.variable}` in prompts is sent literally to LLM. Use direct strings:

```hcl
# Current workaround
prompt = "Evaluate: Add N1N provider with 400+ models"

# Future (when evaluator fixed)
prompt = "Evaluate: ${local.feature}"
```

### Timeout Issues
For workflows with many personas, increase timeout:
```python
result = subprocess.run(..., timeout=300)  # 5 minutes
```

## Tips

1. **Start Small**: Test with 1-3 personas before running full workflow
2. **Review Costs**: Each persona call costs ~$0.0005-0.002 depending on model
3. **Save Responses**: Always extract and save responses to files
4. **Iterate**: Use persona feedback to refine your feature design
5. **Mix Perspectives**: Balance optimistic (PM, CSM) with critical (Oscar, Security)

## Next Steps

1. Fix variable interpolation in evaluator
2. Add more specialized personas (Data Scientist, UX Designer, etc.)
3. Create workflow templates for common scenarios
4. Build response analysis tools
5. Add persona response chaining with memory

---

For more examples, see:
- `experiments/n1n_provider/` - Full workflow example
- `experiments/personas/software_team_prompts.json` - All persona definitions
- `N1N_WORKFLOW_SUCCESS.md` - Complete success story
