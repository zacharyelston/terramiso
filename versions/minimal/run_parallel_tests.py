#!/usr/bin/env python3
"""
Parallel Test Runner - Single Container, Multiple Threads
Runs provider tests concurrently using a thread pool within one Docker container
"""

import subprocess
import threading
import time
import sys
import os
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor, as_completed
from collections import defaultdict
from queue import Queue

# ANSI color codes
class Colors:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BOLD = '\033[1m'
    END = '\033[0m'

# Test definitions
TESTS = [
    {"name": "file_loader_docs", "provider": "file_loader", "category": "File I/O", 
     "description": "Load markdown docs", "file": "test_file_loader_docs.aicl"},
    {"name": "file_loader_code", "provider": "file_loader", "category": "File I/O", 
     "description": "Load Python code", "file": "test_file_loader_code.aicl"},
    {"name": "text_splitter", "provider": "text_splitter", "category": "Text Processing", 
     "description": "Chunk text", "file": "test_text_splitter.aicl"},
    {"name": "naga_llm", "provider": "naga", "category": "LLM", 
     "description": "Naga completion", "file": "test_naga.aicl"},
    {"name": "openrouter_llm", "provider": "openrouter", "category": "LLM", 
     "description": "OpenRouter query", "file": "test_openrouter.aicl"},
    {"name": "openai_llm", "provider": "openai", "category": "LLM", 
     "description": "OpenAI completion", "file": "test_openai.aicl"},
    {"name": "azure_llm", "provider": "azure_openai", "category": "LLM", 
     "description": "Azure completion", "file": "test_azure.aicl"},
    {"name": "pinecone_vector", "provider": "pinecone", "category": "Vector DB", 
     "description": "Pinecone upsert", "file": "test_pinecone.aicl"},
    {"name": "ragie_rag", "provider": "ragie", "category": "RAG", 
     "description": "Ragie query", "file": "test_ragie.aicl"},
    {"name": "command_exec", "provider": "command_assertion", "category": "System", 
     "description": "Execute command", "file": "test_command.aicl"}
]

class ParallelTestRunner:
    def __init__(self, max_workers=5):
        self.max_workers = max_workers
        self.results = {}
        self.lock = threading.Lock()
        self.start_time = None
        self.completed = 0
        self.total = len(TESTS)
        self.running_tests = set()
        
    def run_single_test(self, test):
        """Run a single test file"""
        test_name = test["name"]
        test_file = f"experiments/tests/{test['file']}"
        
        with self.lock:
            self.running_tests.add(test_name)
        
        try:
            result = subprocess.run(
                ["docker", "compose", "run", "--rm", "tofu-aicl",
                 "python3", "run.py", test_file],
                capture_output=True,
                text=True,
                timeout=30
            )
            
            # Check if test passed
            output = result.stdout + result.stderr
            passed = "created successfully" in output and result.returncode == 0
            
            with self.lock:
                self.results[test_name] = {
                    "status": "PASS" if passed else "FAIL",
                    "output": output,
                    "duration": 0
                }
                self.completed += 1
                self.running_tests.discard(test_name)
            
            return test_name, passed
            
        except subprocess.TimeoutExpired:
            with self.lock:
                self.results[test_name] = {"status": "TIMEOUT", "output": "", "duration": 30}
                self.completed += 1
                self.running_tests.discard(test_name)
            return test_name, False
        except Exception as e:
            with self.lock:
                self.results[test_name] = {"status": "ERROR", "output": str(e), "duration": 0}
                self.completed += 1
                self.running_tests.discard(test_name)
            return test_name, False
    
    def display_progress(self):
        """Display real-time progress"""
        spinner = ['⠋', '⠙', '⠹', '⠸', '⠼', '⠴', '⠦', '⠧', '⠇', '⠏']
        idx = 0
        
        # Group tests by category
        categories = defaultdict(list)
        for test in TESTS:
            categories[test["category"]].append(test)
        
        while self.completed < self.total:
            # Clear screen
            sys.stdout.write('\033[2J\033[H')
            
            elapsed = time.time() - self.start_time
            
            print(f"{Colors.BOLD}╔════════════════════════════════════════════════════════════════════╗{Colors.END}")
            print(f"{Colors.BOLD}║   TERRAMISO PARALLEL BASELINE TEST - LIVE PROGRESS                ║{Colors.END}")
            print(f"{Colors.BOLD}╚════════════════════════════════════════════════════════════════════╝{Colors.END}\n")
            
            print(f"📅 Started: {datetime.fromtimestamp(self.start_time).strftime('%H:%M:%S')}")
            print(f"⏱️  Elapsed: {elapsed:.1f}s")
            print(f"📊 Progress: {self.completed}/{self.total} tests completed")
            print(f"🔄 Workers: {self.max_workers} concurrent threads\n")
            
            # Display progress by category
            for category, tests in sorted(categories.items()):
                print(f"{Colors.BOLD}{category}:{Colors.END}")
                for test in tests:
                    test_name = test["name"]
                    
                    with self.lock:
                        if test_name in self.results:
                            status = self.results[test_name]["status"]
                            if status == "PASS":
                                icon = f"{Colors.GREEN}✅{Colors.END}"
                            elif status == "TIMEOUT":
                                icon = f"{Colors.YELLOW}⏱️{Colors.END} "
                            else:
                                icon = f"{Colors.RED}❌{Colors.END}"
                        elif test_name in self.running_tests:
                            icon = f"{Colors.CYAN}{spinner[idx]}{Colors.END} "
                        else:
                            icon = f"{Colors.YELLOW}⏳{Colors.END}"
                    
                    print(f"  {icon} {test['provider']:<18} {test['description']:<25}")
                print()
            
            sys.stdout.flush()
            idx = (idx + 1) % len(spinner)
            time.sleep(0.15)
    
    def run_all_tests(self):
        """Run all tests in parallel using thread pool"""
        print(f"{Colors.BLUE}🚀 Starting parallel test execution...{Colors.END}")
        print(f"{Colors.CYAN}   Running {self.total} tests with {self.max_workers} workers{Colors.END}\n")
        
        self.start_time = time.time()
        
        # Start progress display in background
        progress_thread = threading.Thread(target=self.display_progress, daemon=True)
        progress_thread.start()
        
        # Run tests in parallel
        with ThreadPoolExecutor(max_workers=self.max_workers) as executor:
            futures = {executor.submit(self.run_single_test, test): test for test in TESTS}
            
            for future in as_completed(futures):
                test = futures[future]
                try:
                    test_name, passed = future.result()
                except Exception as e:
                    print(f"{Colors.RED}Error in test {test['name']}: {e}{Colors.END}")
        
        # Wait for progress display to finish
        time.sleep(0.3)
    
    def display_final_results(self):
        """Display final test results"""
        # Clear screen
        sys.stdout.write('\033[2J\033[H')
        
        elapsed = time.time() - self.start_time
        
        print(f"{Colors.BOLD}╔════════════════════════════════════════════════════════════════════╗{Colors.END}")
        print(f"{Colors.BOLD}║     TERRAMISO PARALLEL BASELINE TEST RESULTS                       ║{Colors.END}")
        print(f"{Colors.BOLD}╚════════════════════════════════════════════════════════════════════╝{Colors.END}\n")
        
        print(f"📅 Completed: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"⏱️  Total Runtime: {elapsed:.2f}s")
        print(f"🔄 Concurrency: {self.max_workers} workers\n")
        
        # Display matrix
        print("┌────────────────────────────────────────────────────────────────────────────┐")
        print("│ CATEGORY        │ PROVIDER          │ TEST                │ STATUS       │")
        print("├────────────────────────────────────────────────────────────────────────────┤")
        
        for test in TESTS:
            result = self.results.get(test["name"], {})
            status = result.get("status", "UNKNOWN")
            
            if status == "PASS":
                status_str = f"{Colors.GREEN}✅ PASS{Colors.END}     "
            elif status == "TIMEOUT":
                status_str = f"{Colors.YELLOW}⏱️  TIMEOUT{Colors.END}  "
            else:
                status_str = f"{Colors.RED}❌ FAIL{Colors.END}     "
            
            print(f"│ {test['category']:<15} │ {test['provider']:<17} │ {test['description']:<19} │ {status_str} │")
        
        print("└────────────────────────────────────────────────────────────────────────────┘\n")
        
        # Summary
        passed = sum(1 for r in self.results.values() if r.get("status") == "PASS")
        failed = self.total - passed
        health = (passed * 100 // self.total) if self.total > 0 else 0
        
        print(f"{Colors.BOLD}╔════════════════════════════════════════════════════════════════════╗{Colors.END}")
        print(f"{Colors.BOLD}║                            SUMMARY                                 ║{Colors.END}")
        print(f"{Colors.BOLD}╚════════════════════════════════════════════════════════════════════╝{Colors.END}\n")
        
        print(f"  Total Tests:        {self.total}")
        print(f"  Passed:             {passed} {Colors.GREEN}✅{Colors.END}")
        print(f"  Failed:             {failed}")
        print(f"  Health:             {health}%")
        print(f"  Runtime:            {elapsed:.2f}s")
        print(f"  Avg per test:       {elapsed/self.total:.2f}s\n")
        
        # Speed comparison
        sequential_estimate = self.total * 3  # Assume 3s per test sequentially
        speedup = sequential_estimate / elapsed if elapsed > 0 else 1
        print(f"  ⚡ Speedup:          {speedup:.1f}x faster than sequential")
        print(f"  📈 Efficiency:       {(passed/elapsed):.1f} tests/second\n")
        
        # Overall status
        if passed == self.total:
            print(f"  {Colors.GREEN}🎉 ══════════════════════════════════════════════════════════════{Colors.END}")
            print(f"  {Colors.GREEN}   ALL TESTS PASSED - System fully operational!{Colors.END}")
            print(f"  {Colors.GREEN}  ════════════════════════════════════════════════════════════════{Colors.END}")
        elif passed > self.total * 0.7:
            print(f"  {Colors.YELLOW}⚠️  ══════════════════════════════════════════════════════════════{Colors.END}")
            print(f"  {Colors.YELLOW}   MOSTLY OPERATIONAL - Some providers need attention{Colors.END}")
            print(f"  {Colors.YELLOW}  ════════════════════════════════════════════════════════════════{Colors.END}")
        else:
            print(f"  {Colors.RED}❌ ══════════════════════════════════════════════════════════════{Colors.END}")
            print(f"  {Colors.RED}   MULTIPLE FAILURES - Please check configuration{Colors.END}")
            print(f"  {Colors.RED}  ════════════════════════════════════════════════════════════════{Colors.END}")
        
        print()
        print("══════════════════════════════════════════════════════════════════════")
        
        return 0 if passed == self.total else 1

def main():
    # Default to 5 concurrent workers (adjust based on system resources)
    max_workers = int(os.getenv("PARALLEL_WORKERS", "5"))
    
    runner = ParallelTestRunner(max_workers=max_workers)
    runner.run_all_tests()
    exit_code = runner.display_final_results()
    
    sys.exit(exit_code)

if __name__ == "__main__":
    main()
