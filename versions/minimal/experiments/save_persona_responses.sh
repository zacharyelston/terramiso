#!/bin/bash
# Run N1N workflow and save all persona responses to files

OUTPUT_DIR="experiments/n1n_provider/responses"
mkdir -p "$OUTPUT_DIR"

echo "🚀 Running N1N Provider Build Workflow..."
echo "   This will take 2-3 minutes (14 LLM calls)..."
echo ""

python3 run.py experiments/n1n_provider/build_n1n_provider_workflow.aicl > /tmp/workflow.log 2>&1

if [ $? -ne 0 ]; then
    echo "❌ Workflow failed. Check /tmp/workflow.log"
    exit 1
fi

echo "✅ Workflow complete!"
echo ""
echo "📝 Extracting persona responses to files..."
echo ""

python3 << 'PYEOF'
import json
from pathlib import Path

output_dir = Path("experiments/n1n_provider/responses")
output_dir.mkdir(parents=True, exist_ok=True)

with open('terraform.tfstate.d/default-exp.tfstate') as f:
    state = json.load(f)

resources = state.get('resources', {})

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
            print(f"⚠️  {persona_name:25} -> No response in state")
    else:
        print(f"❌ {persona_name:25} -> Resource not found")

# Create index
index_file = output_dir / "README.md"
with open(index_file, 'w') as f:
    f.write("# N1N Provider Build - Team Persona Responses\n\n")
    f.write("## Workflow Results\n\n")
    f.write(f"- **Responses captured**: {responses_found}/{len(personas)}\n")
    f.write(f"- **Status**: {'✅ Complete' if responses_found == len(personas) else f'⚠️ Partial ({responses_found}/{len(personas)})'}\n\n")
    f.write("## Files\n\n")
    
    for _, persona_name, filename, title in personas:
        f.write(f"- [{title}]({filename}) - {persona_name}\n")
    
    f.write("\n## Feature Summary\n\n")
    f.write("**Add N1N.ai API as LLM Provider**\n")
    f.write("- 400+ models through one API\n")
    f.write("- OpenAI-compatible\n")
    f.write("- Cost savings\n")
    f.write("- Unified billing\n\n")
    f.write(f"Generated: $(date)\n")

print("")
print("="*70)
print(f"✅ SUCCESS! {responses_found}/{len(personas)} responses saved to:")
print(f"   {output_dir}/")
print("="*70)
PYEOF
