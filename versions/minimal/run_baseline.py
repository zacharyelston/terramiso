#!/usr/bin/env python3
"""
Baseline Test Runner
Runs the baseline test and displays results in a formatted matrix table
"""

import subprocess
import json
import sys
from datetime import datetime

def run_baseline_test():
    """Run the baseline test and capture output"""
    print("🔬 Running Terramiso Baseline Test...")
    print("=" * 70)
    
    try:
        # The CWD is the project root, /app. We need to provide the full path to the script and experiment file.
        # Explicitly pass the PYTHONPATH to the subprocess environment
        env = {"PYTHONPATH": "/app"}
        result = subprocess.run(
            ["/usr/bin/python3", "versions/minimal/run.py", "versions/minimal/experiments/baseline_test.aicl"],
            capture_output=True,
            text=True,
            cwd="/app",
            env=env
        )
        
        # Parse the output to find resource creation status
        output_lines = result.stdout.split('\n') + result.stderr.split('\n')
        
        resources_created = []
        resources_failed = []
        
        for line in output_lines:
            if '+ Resource' in line and 'created successfully' in line:
                # Extract resource name
                parts = line.split("'")
                if len(parts) >= 2:
                    resources_created.append(parts[1])
            elif 'ERROR' in line or 'FAILED' in line:
                resources_failed.append(line)
        
        return resources_created, resources_failed, result.returncode, result.stdout, result.stderr
        
    except Exception as e:
        print(f"❌ Error running test: {e}")
        # Return 5 values to match the try block's return signature
        return [], [str(e)], 1, "", str(e)

def display_results(resources_created, resources_failed, return_code, stdout, stderr):
    """Display results in a formatted matrix table"""
    
    print("\n")
    print("╔" + "═" * 68 + "╗")
    print("║" + " " * 15 + "TERRAMISO BASELINE TEST RESULTS" + " " * 22 + "║")
    print("╚" + "═" * 68 + "╝")
    print()
    print(f"📅 Test Run: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()
    
    # Define expected tests
    tests = [
        {
            "provider": "file_loader",
            "test": "Load markdown docs",
            "resource": "test_docs",
            "category": "File I/O"
        },
        {
            "provider": "file_loader",
            "test": "Load Python code",
            "resource": "test_code",
            "category": "File I/O"
        },
        {
            "provider": "text_splitter",
            "test": "Chunk text",
            "resource": "test_chunks",
            "category": "Text Processing"
        },
        {
            "provider": "naga",
            "test": "LLM completion",
            "resource": "test_llm",
            "category": "AI/LLM"
        }
    ]
    
    # Print matrix header
    print("┌" + "─" * 68 + "┐")
    print(f"│ {'PROVIDER':<15} │ {'TEST':<25} │ {'STATUS':<8} │ {'CATEGORY':<10} │")
    print("├" + "─" * 68 + "┤")
    
    # Check each test
    total_tests = len(tests)
    passed_tests = 0
    
    for test in tests:
        resource_name = test["resource"]
        status = "✅ PASS" if resource_name in resources_created else "❌ FAIL"
        
        if "✅" in status:
            passed_tests += 1
        
        print(f"│ {test['provider']:<15} │ {test['test']:<25} │ {status:<8} │ {test['category']:<10} │")
    
    print("└" + "─" * 68 + "┘")
    print()
    
    # Summary section
    print("╔" + "═" * 68 + "╗")
    print("║" + " " * 25 + "SUMMARY" + " " * 36 + "║")
    print("╚" + "═" * 68 + "╝")
    print()
    
    health_percentage = (passed_tests / total_tests * 100) if total_tests > 0 else 0
    
    print(f"  Total Tests:        {total_tests}")
    print(f"  Passed:             {passed_tests} ✅")
    print(f"  Failed:             {total_tests - passed_tests}")
    print(f"  Health:             {health_percentage:.0f}%")
    print()
    
    # Provider summary
    providers = {}
    for test in tests:
        provider = test["provider"]
        if provider not in providers:
            providers[provider] = {"total": 0, "passed": 0}
        providers[provider]["total"] += 1
        if test["resource"] in resources_created:
            providers[provider]["passed"] += 1
    
    print("  Provider Status:")
    for provider, stats in providers.items():
        status_icon = "✅" if stats["passed"] == stats["total"] else "⚠️"
        print(f"    {status_icon} {provider:<15} {stats['passed']}/{stats['total']} tests passed")
    
    print()
    
    # Overall status
    if passed_tests == total_tests:
        print("  🎉 " + "═" * 60)
        print("     ALL SYSTEMS OPERATIONAL - Ready for production!")
        print("  " + "═" * 62)
    elif passed_tests > 0:
        print("  ⚠️  " + "═" * 60)
        print("     PARTIAL FUNCTIONALITY - Some providers need attention")
        print("  " + "═" * 62)
    else:
        print("  ❌ " + "═" * 60)
        print("     SYSTEM FAILURE - Please check configuration")
        print("  " + "═" * 62)
    
    print()
    
    # Show failures if any
    if passed_tests < total_tests:
        print("❌ Raw output from failed test run:")
        print("""
STDOUT:
{stdout}

STDERR:
{stderr}
""")
        print()
    
    # Recommendations
    print("📋 Next Steps:")
    if passed_tests == total_tests:
        print("   ✅ All providers validated - system is healthy")
        print("   ✅ Safe to run production experiments")
        print("   ✅ All core functionality is operational")
    else:
        print("   ⚠️  Review failed tests above")
        print("   ⚠️  Check provider configurations")
        print("   ⚠️  Verify API keys in .env file")
    
    print()
    print("=" * 70)
    
    return 0 if passed_tests == total_tests else 1

if __name__ == "__main__":
    resources_created, resources_failed, return_code, stdout, stderr = run_baseline_test()
    exit_code = display_results(resources_created, resources_failed, return_code, stdout, stderr)
    sys.exit(exit_code)
