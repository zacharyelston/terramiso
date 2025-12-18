#!/usr/bin/env python3
"""
Parallel Baseline Test Runner
Runs all provider tests in parallel with real-time progress updates
"""

import subprocess
import threading
import time
import sys
from datetime import datetime
from collections import defaultdict

# ANSI color codes
class Colors:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    END = '\033[0m'

# Test definitions
TESTS = [
    {
        "name": "file_loader_docs",
        "provider": "file_loader",
        "category": "File I/O",
        "description": "Load markdown docs",
        "resource": "test_docs"
    },
    {
        "name": "file_loader_code",
        "provider": "file_loader",
        "category": "File I/O",
        "description": "Load Python code",
        "resource": "test_code"
    },
    {
        "name": "text_splitter",
        "provider": "text_splitter",
        "category": "Text Processing",
        "description": "Chunk text",
        "resource": "test_chunks"
    },
    {
        "name": "naga_llm",
        "provider": "naga",
        "category": "LLM",
        "description": "Naga completion",
        "resource": "test_naga"
    },
    {
        "name": "openrouter_llm",
        "provider": "openrouter",
        "category": "LLM",
        "description": "OpenRouter query",
        "resource": "test_openrouter"
    },
    {
        "name": "openai_llm",
        "provider": "openai",
        "category": "LLM",
        "description": "OpenAI completion",
        "resource": "test_openai"
    },
    {
        "name": "azure_llm",
        "provider": "azure_openai",
        "category": "LLM",
        "description": "Azure completion",
        "resource": "test_azure"
    },
    {
        "name": "pinecone_vector",
        "provider": "pinecone",
        "category": "Vector DB",
        "description": "Pinecone upsert",
        "resource": "test_pinecone"
    },
    {
        "name": "ragie_rag",
        "provider": "ragie",
        "category": "RAG",
        "description": "Ragie query",
        "resource": "test_ragie"
    },
    {
        "name": "command_exec",
        "provider": "command_assertion",
        "category": "System",
        "description": "Execute command",
        "resource": "test_command"
    }
]

class TestRunner:
    def __init__(self):
        self.results = {}
        self.lock = threading.Lock()
        self.start_time = None
        self.output = None
        
    def run_all_tests(self):
        """Run the comprehensive test and capture output"""
        print(f"{Colors.BLUE}🔬 Running comprehensive baseline test...{Colors.END}")
        print(f"{Colors.CYAN}   Starting all providers in parallel...{Colors.END}\n")
        
        try:
            result = subprocess.run(
                ["docker", "compose", "run", "--rm", "tofu-aicl", 
                 "python3", "run.py", "experiments/baseline_all_providers.aicl"],
                capture_output=True,
                text=True,
                timeout=120  # Increased timeout to 2 minutes
            )
            self.output = result.stdout + result.stderr
            return result.returncode == 0
        except subprocess.TimeoutExpired:
            print(f"{Colors.RED}❌ Test timed out after 120 seconds{Colors.END}")
            self.output = ""
            return False
        except Exception as e:
            print(f"{Colors.RED}❌ Error running test: {e}{Colors.END}")
            self.output = ""
            return False
    
    def parse_results(self):
        """Parse test output to determine which tests passed"""
        if not self.output:
            return
        
        for test in TESTS:
            resource_name = test["resource"]
            # Check if resource was created successfully
            if f"{resource_name}.*created successfully" in self.output or \
               f"'{resource_name}'.*created successfully" in self.output:
                self.results[test["name"]] = "PASS"
            else:
                self.results[test["name"]] = "FAIL"
    
    def display_progress(self):
        """Display animated progress while test runs"""
        spinner = ['⠋', '⠙', '⠹', '⠸', '⠼', '⠴', '⠦', '⠧', '⠇', '⠏']
        idx = 0
        
        # Group tests by category
        categories = defaultdict(list)
        for test in TESTS:
            categories[test["category"]].append(test)
        
        # Wait for start_time to be set
        while self.start_time is None:
            time.sleep(0.1)
        
        while self.output is None:
            # Clear screen and move cursor to top
            sys.stdout.write('\033[2J\033[H')
            
            elapsed = time.time() - self.start_time
            
            print(f"{Colors.BOLD}╔════════════════════════════════════════════════════════════════════╗{Colors.END}")
            print(f"{Colors.BOLD}║     TERRAMISO PARALLEL BASELINE TEST - LIVE PROGRESS              ║{Colors.END}")
            print(f"{Colors.BOLD}╚════════════════════════════════════════════════════════════════════╝{Colors.END}\n")
            
            print(f"📅 Started: {datetime.fromtimestamp(self.start_time).strftime('%H:%M:%S')}")
            print(f"⏱️  Elapsed: {elapsed:.1f}s")
            print(f"{spinner[idx]} Running tests in parallel...\n")
            
            # Display progress by category
            for category, tests in sorted(categories.items()):
                print(f"{Colors.BOLD}{category}:{Colors.END}")
                for test in tests:
                    status = self.results.get(test["name"], "RUNNING")
                    if status == "PASS":
                        icon = f"{Colors.GREEN}✅{Colors.END}"
                    elif status == "FAIL":
                        icon = f"{Colors.RED}❌{Colors.END}"
                    else:
                        icon = f"{Colors.YELLOW}{spinner[idx]}{Colors.END}"
                    
                    print(f"  {icon} {test['provider']:<18} {test['description']:<25}")
                print()
            
            sys.stdout.flush()
            idx = (idx + 1) % len(spinner)
            time.sleep(0.1)
    
    def display_final_results(self):
        """Display final test results in matrix format"""
        # Clear screen
        sys.stdout.write('\033[2J\033[H')
        
        elapsed = time.time() - self.start_time
        
        print(f"{Colors.BOLD}╔════════════════════════════════════════════════════════════════════╗{Colors.END}")
        print(f"{Colors.BOLD}║     TERRAMISO COMPREHENSIVE BASELINE TEST RESULTS                  ║{Colors.END}")
        print(f"{Colors.BOLD}╚════════════════════════════════════════════════════════════════════╝{Colors.END}\n")
        
        print(f"📅 Completed: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"⏱️  Runtime: {elapsed:.2f}s\n")
        
        # Display matrix
        print("┌────────────────────────────────────────────────────────────────────────────┐")
        print("│ CATEGORY        │ PROVIDER          │ TEST                │ STATUS       │")
        print("├────────────────────────────────────────────────────────────────────────────┤")
        
        for test in TESTS:
            status = self.results.get(test["name"], "UNKNOWN")
            if status == "PASS":
                status_str = f"{Colors.GREEN}✅ PASS{Colors.END}     "
            else:
                status_str = f"{Colors.RED}❌ FAIL{Colors.END}     "
            
            print(f"│ {test['category']:<15} │ {test['provider']:<17} │ {test['description']:<19} │ {status_str} │")
        
        print("└────────────────────────────────────────────────────────────────────────────┘\n")
        
        # Summary
        total_tests = len(TESTS)
        passed = sum(1 for r in self.results.values() if r == "PASS")
        failed = total_tests - passed
        health = (passed * 100 // total_tests) if total_tests > 0 else 0
        
        print(f"{Colors.BOLD}╔════════════════════════════════════════════════════════════════════╗{Colors.END}")
        print(f"{Colors.BOLD}║                            SUMMARY                                 ║{Colors.END}")
        print(f"{Colors.BOLD}╚════════════════════════════════════════════════════════════════════╝{Colors.END}\n")
        
        print(f"  Total Providers:    9")
        print(f"  Total Tests:        {total_tests}")
        print(f"  Passed:             {passed} {Colors.GREEN}✅{Colors.END}")
        print(f"  Failed:             {failed}")
        print(f"  Health:             {health}%")
        print(f"  Runtime:            {elapsed:.2f}s\n")
        
        # Provider summary by category
        categories = defaultdict(lambda: {"total": 0, "passed": 0})
        for test in TESTS:
            cat = test["category"]
            categories[cat]["total"] += 1
            if self.results.get(test["name"]) == "PASS":
                categories[cat]["passed"] += 1
        
        print("  Provider Status by Category:\n")
        for category, stats in sorted(categories.items()):
            if stats["passed"] == stats["total"]:
                icon = f"{Colors.GREEN}✅{Colors.END}"
            else:
                icon = f"{Colors.YELLOW}⚠️{Colors.END} "
            print(f"    {icon} {category:<18} {stats['passed']}/{stats['total']} tests passed")
        
        print()
        
        # Overall status
        if passed == total_tests:
            print(f"  {Colors.GREEN}🎉 ══════════════════════════════════════════════════════════════{Colors.END}")
            print(f"  {Colors.GREEN}   ALL 9 PROVIDERS OPERATIONAL - Full system validated!{Colors.END}")
            print(f"  {Colors.GREEN}  ════════════════════════════════════════════════════════════════{Colors.END}")
        elif passed > total_tests * 0.7:
            print(f"  {Colors.YELLOW}⚠️  ══════════════════════════════════════════════════════════════{Colors.END}")
            print(f"  {Colors.YELLOW}   MOSTLY OPERATIONAL - Some providers need attention{Colors.END}")
            print(f"  {Colors.YELLOW}  ════════════════════════════════════════════════════════════════{Colors.END}")
        else:
            print(f"  {Colors.RED}❌ ══════════════════════════════════════════════════════════════{Colors.END}")
            print(f"  {Colors.RED}   SYSTEM FAILURE - Please check configuration{Colors.END}")
            print(f"  {Colors.RED}  ════════════════════════════════════════════════════════════════{Colors.END}")
        
        print()
        
        # Next steps
        print(f"{Colors.BOLD}📋 Next Steps:{Colors.END}")
        if passed == total_tests:
            print(f"   {Colors.GREEN}✅ All 9 providers validated - full system health{Colors.END}")
            print(f"   {Colors.GREEN}✅ Safe to run complex multi-provider experiments{Colors.END}")
            print(f"   {Colors.GREEN}✅ All categories operational{Colors.END}")
        else:
            print(f"   {Colors.YELLOW}⚠️  Review failed tests above{Colors.END}")
            print(f"   {Colors.YELLOW}⚠️  Check API keys in .env file{Colors.END}")
        
        print()
        print("══════════════════════════════════════════════════════════════════════")
        
        return 0 if passed == total_tests else 1

def main():
    runner = TestRunner()
    
    # Start progress display in separate thread
    progress_thread = threading.Thread(target=runner.display_progress, daemon=True)
    progress_thread.start()
    
    # Set start time and run tests
    runner.start_time = time.time()
    success = runner.run_all_tests()
    
    # Parse results
    runner.parse_results()
    
    # Wait a moment for progress thread to finish
    time.sleep(0.2)
    
    # Display final results
    exit_code = runner.display_final_results()
    
    sys.exit(exit_code)

if __name__ == "__main__":
    main()
