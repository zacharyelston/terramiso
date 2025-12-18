# run_rag_baseline.py
import subprocess
import json
import sys

# Define the partitions and a representative test query for each
PARTITIONS_TO_TEST = {
    "terramiso-design": "What is the core vision of Terramiso v3?",
    "terramiso-minimal": "How does the AICL parser work in the minimal version?",
    "terramiso-opentofu": "How do OpenTofu providers use gRPC for communication?",
    "ragie-docs": "How do I upload documents to a Ragie partition via the API?"
}


def run_test(partition, query):
    """Runs a single RAG query test."""
    print(f"  Testing partition: {partition}...", end="", flush=True)
    try:
        # The working directory in the container is the project root, /app.
        command = [
            "python3",
            "scripts/query_rag.py",
            partition,
            query,
            "--json_output" # Add a flag for machine-readable output
        ]
        
        result = subprocess.run(command, capture_output=True, text=True, check=True, cwd="/app")
        
        # Check if the command produced valid JSON output
        try:
            output = json.loads(result.stdout)
        except json.JSONDecodeError:
            return False, "Invalid JSON output"

        # A successful test means we got at least one chunk back
        if output.get("results", 0) > 0:
            return True, f"{output['results']} chunks"
        else:
            return False, "No chunks returned"
            
    except subprocess.CalledProcessError as e:
        return False, f"Error: {e.stderr[:100]}"
    except Exception as e:
        return False, f"An unexpected error occurred: {str(e)}"


def main():
    """Main test execution function."""
    print("\n🔬 Running Terramiso RAG Baseline Test...")
    print("="*60)

    results = []
    all_passed = True

    for partition, query in PARTITIONS_TO_TEST.items():
        success, message = run_test(partition, query)
        results.append({
            "partition": partition,
            "status": "✅ PASS" if success else "❌ FAIL",
            "details": message
        })
        if not success:
            all_passed = False
        print(f" {message} -> {'PASS' if success else 'FAIL'}")

    # --- Print Summary Table ---
    print("\n" + "╔" + "═"*60 + "╗")
    print("║" + "TERRAMISO RAG BASELINE RESULTS".center(60) + "║")
    print("╚" + "═"*60 + "╝")
    print(f"│ {'Partition'.ljust(20)} │ {'Status'.ljust(10)} │ {'Details'.ljust(23)} │")
    print("├" + "─"*22 + "┼" + "─"*12 + "┼" + "─"*25 + "┤")

    for res in results:
        print(f"│ {res['partition'].ljust(20)} │ {res['status'].ljust(10)} │ {res['details'].ljust(23)} │")

    print("└" + "─"*22 + "┴" + "─"*12 + "┴" + "─"*25 + "┘")

    if all_passed:
        print("\n🎉 All RAG partitions are healthy and queryable!")
        sys.exit(0)
    else:
        print("\n🔥 One or more RAG partitions failed the baseline test.")
        sys.exit(1)

if __name__ == "__main__":
    main()
