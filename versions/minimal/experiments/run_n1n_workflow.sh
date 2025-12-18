#!/bin/bash 
set -x
# Run N1N provider workflow and extract all persona responses

echo "🚀 Running N1N Provider Build Workflow..."
echo ""

python3 run.py experiments/n1n_provider/build_n1n_provider_workflow.aicl > /tmp/workflow.log 2>&1

echo "✅ Workflow complete. Extracting responses..."
echo ""

python3 << 'PYEOF'
import json

with open('terraform.tfstate.d/default-exp.tfstate') as f:
    state = json.load(f)

resources = state.get('resources', {})

personas = [
    ('pm_review', 'Patricia (PM)'),
    ('oscar_critique', 'Oscar (Grouch)'),
    ('csm_validation', 'Casey (CSM)'),
    ('tech_lead_review', 'Terry (Tech Lead)'),
    ('manager_planning', 'Morgan (Manager)'),
    ('security_review', 'Sam (Security)'),
    ('dev_breakdown', 'Dana (Developer)'),
    ('junior_questions', 'Jamie (Junior Dev)'),
    ('qa_plan', 'Quinn (QA)'),
    ('performance_review', 'Peyton (Performance)'),
    ('devops_plan', 'Devon (DevOps)'),
    ('sre_review', 'Riley (SRE)'),
    ('documentation_plan', 'Drew (Doc Writer)'),
    ('oscar_final_review', 'Oscar (Final)'),
]

print("="*70)
print("N1N PROVIDER BUILD - PERSONA RESPONSES")
print("="*70)
print("")

for persona_key, persona_name in personas:
    resource_key = f'naga_completion-{persona_key}'
    if resource_key in resources:
        attrs = resources[resource_key].get('attributes', {})
        response = attrs.get('response', 'No response')
        
        print(f"{'='*70}")
        print(f"{persona_name}")
        print(f"{'='*70}")
        print(response[:500] + "..." if len(response) > 500 else response)
        print("")
    else:
        print(f"⚠️  {persona_name}: Resource not found")
        print("")

print("="*70)
print("Workflow complete!")
print("="*70)
PYEOF
