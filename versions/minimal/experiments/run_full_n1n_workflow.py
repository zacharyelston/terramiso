#!/usr/bin/env python3
"""
Run full N1N provider workflow and save all persona responses
"""

import subprocess
import json
import sys
from pathlib import Path

print("="*70)
print("N1N PROVIDER BUILD - FULL TEAM EVALUATION")
print("="*70)
print()

# Run the workflow
print("🚀 Running workflow with 14 personas...")
print("   This will take 2-3 minutes (14 LLM calls)")
print()

result = subprocess.run(
    ["python3", "run.py", "experiments/n1n_provider/build_n1n_provider_workflow.aicl"],
    capture_output=True,
    text=True,
    timeout=300
)

if result.returncode != 0:
    print("❌ Workflow failed!")
    print(result.stderr)
    sys.exit(1)

print("✅ Workflow complete!")
print()

# Load state
state_file = Path("terraform.tfstate.d/default-exp.tfstate")
with open(state_file) as f:
    state = json.load(f)

resources = state.get('resources', {})

# Define personas
personas = [
    ('pm_review', 'Patricia (PM)', '01_pm_review.md', 'Product Manager Review'),
    ('oscar_critique', 'Oscar (Grouch)', '02_oscar_critique.md', "Oscar's Critical Review"),
    ('csm_validation', 'Casey (CSM)', '03_csm_validation.md', 'Customer Success Validation'),
    ('tech_lead_review', 'Terry (Tech Lead)', '04_tech_lead_review.md', 'Technical Lead Review'),
    ('manager_planning', 'Morgan (Manager)', '05_manager_planning.md', 'Engineering Manager Planning'),
    ('security_review', 'Sam (Security)', '06_security_review.md', 'Security Review'),
    ('dev_breakdown', 'Dana (Developer)', '07_dev_breakdown.md', 'Implementation Breakdown'),
    ('junior_questions', 'Jamie (Junior Dev)', '08_junior_questions.md', 'Junior Developer Questions'),
    ('qa_plan', 'Quinn (QA)', '09_qa_plan.md', 'QA Test Plan'),
    ('performance_review', 'Peyton (Performance)', '10_performance_review.md', 'Performance Review'),
    ('devops_plan', 'Devon (DevOps)', '11_devops_plan.md', 'Deployment Plan'),
    ('sre_review', 'Riley (SRE)', '12_sre_review.md', 'SRE Reliability Review'),
    ('documentation_plan', 'Drew (Doc Writer)', '13_documentation_plan.md', 'Documentation Plan'),
    ('oscar_final_review', 'Oscar (Final)', '14_oscar_final_review.md', "Oscar's Final Verdict"),
]

# Create output directory
output_dir = Path("experiments/n1n_provider/responses")
output_dir.mkdir(parents=True, exist_ok=True)

print("📝 Extracting responses...")
print()

responses_found = 0

for persona_key, persona_name, filename, title in personas:
    resource_key = f'naga_completion-{persona_key}'
    
    if resource_key in resources:
        attrs = resources[resource_key].get('attributes', {})
        response = attrs.get('response', None)
        
        if response:
            responses_found += 1
            filepath = output_dir / filename
            
            with open(filepath, 'w') as f:
                f.write(f"# {title}\n\n")
                f.write(f"**Persona**: {persona_name}\n\n")
                f.write(f"---\n\n")
                f.write(response)
                f.write(f"\n")
            
            print(f"✅ {persona_name:25} -> {filename}")
        else:
            print(f"⚠️  {persona_name:25} -> No response")
    else:
        print(f"❌ {persona_name:25} -> Not found")

# Create README
readme = output_dir / "README.md"
with open(readme, 'w') as f:
    f.write("# N1N Provider Build - Team Persona Responses\n\n")
    f.write("## Workflow Results\n\n")
    f.write(f"- **Responses captured**: {responses_found}/{len(personas)}\n")
    status = "✅ Complete" if responses_found == len(personas) else f"⚠️ Partial ({responses_found}/{len(personas)})"
    f.write(f"- **Status**: {status}\n\n")
    f.write("## Team Members\n\n")
    
    for _, persona_name, filename, title in personas:
        f.write(f"- [{title}]({filename}) - {persona_name}\n")
    
    f.write("\n## Feature Summary\n\n")
    f.write("**Add N1N.ai API as LLM Provider**\n\n")
    f.write("- Access to 400+ LLMs through unified API\n")
    f.write("- OpenAI-compatible interface\n")
    f.write("- Significant cost savings (some models 1/10 of official price)\n")
    f.write("- Unified billing and management\n")
    f.write("- Multimodal capabilities\n\n")
    f.write("## How to Read\n\n")
    f.write("1. Start with PM review for business context\n")
    f.write("2. Read Oscar's critique for concerns\n")
    f.write("3. Follow technical planning through deployment\n")
    f.write("4. End with Oscar's final verdict\n")

print()
print("="*70)
print(f"✅ SUCCESS! {responses_found}/{len(personas)} responses saved")
print(f"📁 Output: {output_dir}/")
print("="*70)
