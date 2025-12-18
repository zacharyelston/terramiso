#!/usr/bin/env python3
"""
Run N1N provider workflow and capture responses to files
This runs outside Docker and captures responses in real-time
"""

import subprocess
import json
import os
from pathlib import Path

# Output directory
output_dir = Path("experiments/n1n_provider/responses")
output_dir.mkdir(parents=True, exist_ok=True)

print("="*70)
print("N1N PROVIDER BUILD WORKFLOW - WITH RESPONSE CAPTURE")
print("="*70)
print(f"\nOutput directory: {output_dir}")
print("\nRunning workflow...\n")

# Run the workflow
result = subprocess.run(
    ["docker", "compose", "run", "--rm", "tofu-aicl", 
     "python3", "run.py", "experiments/n1n_provider/build_n1n_provider_workflow.aicl"],
    cwd="/Users/zacelston/code/terramiso/versions/minimal",
    capture_output=True,
    text=True
)

print("Workflow completed. Checking state file...")

# Load the state file
state_file = Path("terraform.tfstate.d/default-exp.tfstate")
if not state_file.exists():
    print(f"❌ State file not found: {state_file}")
    exit(1)

with open(state_file) as f:
    state = json.load(f)

resources = state.get('resources', {})

# Persona mapping
personas = {
    'pm_review': {'name': 'Patricia (PM)', 'file': '01_pm_review.md', 'title': 'Product Manager Review'},
    'oscar_critique': {'name': 'Oscar (Grouch)', 'file': '02_oscar_critique.md', 'title': "Oscar's Critical Review"},
    'csm_validation': {'name': 'Casey (CSM)', 'file': '03_csm_validation.md', 'title': 'Customer Success Validation'},
    'tech_lead_review': {'name': 'Terry (Tech Lead)', 'file': '04_tech_lead_review.md', 'title': 'Technical Lead Review'},
    'manager_planning': {'name': 'Morgan (Manager)', 'file': '05_manager_planning.md', 'title': 'Engineering Manager Planning'},
    'security_review': {'name': 'Sam (Security)', 'file': '06_security_review.md', 'title': 'Security Review'},
    'dev_breakdown': {'name': 'Dana (Developer)', 'file': '07_dev_breakdown.md', 'title': 'Implementation Breakdown'},
    'junior_questions': {'name': 'Jamie (Junior Dev)', 'file': '08_junior_questions.md', 'title': 'Junior Developer Questions'},
    'qa_plan': {'name': 'Quinn (QA)', 'file': '09_qa_plan.md', 'title': 'QA Test Plan'},
    'performance_review': {'name': 'Peyton (Performance)', 'file': '10_performance_review.md', 'title': 'Performance Review'},
    'devops_plan': {'name': 'Devon (DevOps)', 'file': '11_devops_plan.md', 'title': 'Deployment Plan'},
    'sre_review': {'name': 'Riley (SRE)', 'file': '12_sre_review.md', 'title': 'SRE Reliability Review'},
    'documentation_plan': {'name': 'Drew (Doc Writer)', 'file': '13_documentation_plan.md', 'title': 'Documentation Plan'},
    'oscar_final_review': {'name': 'Oscar (Final)', 'file': '14_oscar_final_review.md', 'title': "Oscar's Final Verdict"}
}

responses_found = 0

# Extract responses from state
for persona_key, persona_info in personas.items():
    resource_key = f'naga_completion-{persona_key}'
    
    if resource_key in resources:
        resource = resources[resource_key]
        attrs = resource.get('attributes', {})
        
        # Try to get response - it might not be stored
        response = attrs.get('response', None)
        
        if response:
            responses_found += 1
            output_file = output_dir / persona_info['file']
            
            with open(output_file, 'w') as f:
                f.write(f"# {persona_info['title']}\n\n")
                f.write(f"**Persona**: {persona_info['name']}\n\n")
                f.write(f"---\n\n")
                f.write(response)
                f.write(f"\n")
            
            print(f"✅ Saved: {persona_info['name']} -> {persona_info['file']}")
        else:
            print(f"⚠️  No response found for: {persona_info['name']}")
            # Write a placeholder
            output_file = output_dir / persona_info['file']
            with open(output_file, 'w') as f:
                f.write(f"# {persona_info['title']}\n\n")
                f.write(f"**Persona**: {persona_info['name']}\n\n")
                f.write(f"---\n\n")
                f.write(f"*Response not captured in state file.*\n\n")
                f.write(f"This is a known limitation - responses are generated but not persisted to state.\n")

# Create index
index_file = output_dir / "README.md"
with open(index_file, 'w') as f:
    f.write("# N1N Provider Build - Team Persona Responses\n\n")
    f.write("## Workflow Results\n\n")
    f.write(f"- **Responses captured**: {responses_found}/{len(personas)}\n")
    f.write(f"- **Status**: {'✅ Complete' if responses_found > 0 else '⚠️ No responses captured'}\n\n")
    f.write("## Files\n\n")
    
    for persona_key, persona_info in personas.items():
        f.write(f"- [{persona_info['title']}]({persona_info['file']}) - {persona_info['name']}\n")
    
    f.write("\n## Note\n\n")
    if responses_found == 0:
        f.write("Responses were not captured because Terramiso doesn't persist LLM output attributes to state.\n")
        f.write("This is a known limitation we're working to address.\n")

print(f"\n{'='*70}")
print(f"Summary: {responses_found}/{len(personas)} responses captured")
print(f"Output: {output_dir}/")
print(f"{'='*70}\n")
