# Orchestrator script for RAG-powered outline generation

import subprocess
import json
import sys
from pathlib import Path

def run_command(command, cwd):
    """Run a shell command and handle errors."""
    result = subprocess.run(command, cwd=cwd, capture_output=True, text=True, shell=True)
    if result.returncode != 0:
        print(f"Error running command: {' '.join(command)}")
        print(result.stderr)
        sys.exit(1)
    return result.stdout


def main():
    # --- Configuration ---
    question = "What are the required RPCs for a TofuMiso provider, and what are the optional AI extensions?"
    outline_section = "06-api-specifications"
    # This script runs inside the Docker container, where the working dir is /app
    terramiso_root = Path("/app")

    print("=========================================")
    print("TofuMiso RAG Outline Generator")
    print("=========================================")
    print(f"\n📝 Section: {outline_section}")
    print(f"❓ Question: {question}")

    # --- Step 1: Query RAG --- 
    print("\nStep 1: Querying RAG systems...")
    run_command(
        f'docker compose run --rm tofu-aicl python3 run.py experiments/rag/1_query_rag.aicl -var="question={question}"',
        cwd=terramiso_root
    )
    print("✅ RAG queries complete.")

    # --- Step 2: Build Final Prompt ---
    print("\nStep 2: Building final prompt...")
    state_file = terramiso_root / "terraform.tfstate.d" / "default-exp.tfstate"
    with open(state_file, 'r') as f:
        state = json.load(f)

    terramiso_context = "\n".join(state['outputs']['terramiso_context']['value'])
    opentofu_context = "\n".join(state['outputs']['opentofu_context']['value'])

    prompt_template = f"""You are writing the TofuMiso outline document: {outline_section}

Question: {question}

Context from Terramiso (current implementation):
{terramiso_context}

Context from OpenTofu (target protocol):
{opentofu_context}

Requirements:
1. TofuMiso uses OpenTofu's tfplugin6.9 protocol as base.
2. Add AI extensions (Execute, Validate) as optional RPCs.
3. Keep content concise and modular.
4. Focus on practical implementation.
5. Show how OpenTofu and TofuMiso work together.

Generate the content for this outline section in Markdown format.
Be specific, technical, and reference actual code patterns from both sources.
"""
    final_prompt = prompt_template
    print("✅ Final prompt built.")

    # --- Step 3: Generate Outline Content ---
    print("\nStep 3: Generating outline content with LLM...")
    # Use a unique experiment ID for the second run to avoid state conflicts
    run_command(
        f'docker compose run --rm tofu-aicl python3 run.py experiments/rag/2_generate_outline.aicl -var="final_prompt={final_prompt}" -var="experiment_id=rag-step2"',
        cwd=terramiso_root
    )
    print("✅ Outline content generated.")

    # --- Step 4: Display Result ---
    print("\nStep 4: Displaying final result...")
    state_file_step2 = terramiso_root / "terraform.tfstate.d" / "rag-step2.tfstate"
    with open(state_file_step2, 'r') as f:
        state_step2 = json.load(f)
    
    generated_content = state_step2['outputs']['generated_content']['value']

    print("\n" + "="*70)
    print(f"Generated Content for: {outline_section}")
    print("="*70 + "\n")
    print(generated_content)

if __name__ == "__main__":
    main()
