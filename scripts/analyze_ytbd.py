#!/usr/bin/env python3
"""
YTBD Pipeline Analysis Script for Terramiso Container
Analyzes YTBD pipeline structure and generates recommendations
"""

import os
import sys
import json
import re
from pathlib import Path

def analyze_ytbd_pipelines():
    """Analyze YTBD pipeline structure"""
    ytbd_path = Path("/workspace/ytbd")
    results_path = Path("/workspace/results")
    results_path.mkdir(exist_ok=True)
    
    print("📊 Analyzing YTBD pipeline structure...")
    
    # Find all YAML files
    yaml_files = []
    for pattern in ["pipelines/**/*.yml", "*.yml", "docker/**/*.yml", "terraform/**/*.tf", "terraform/**/*.tfvars"]:
        yaml_files.extend(ytbd_path.glob(pattern))
    
    analysis = {
        "total_files": len(yaml_files),
        "files_by_directory": {},
        "template_usage": {},
        "complexity_metrics": {},
        "recommendations": [],
        "managed_db_analysis": {}
    }
    
    # Analyze each file
    for yaml_file in yaml_files:
        try:
            rel_path = yaml_file.relative_to(ytbd_path)
            directory = str(rel_path.parent)
            
            # Count files by directory
            analysis["files_by_directory"].setdefault(directory, 0)
            analysis["files_by_directory"][directory] += 1
            
            # Read and analyze content
            with open(yaml_file, 'r', encoding='utf-8') as f:
                content = f.read()
                lines = len(content.splitlines())
                
                # Track template usage
                if "template:" in content:
                    templates = re.findall(r'template:\s*([^\s\n]+)', content)
                    for template in templates:
                        template = template.strip('"\'')
                        analysis["template_usage"].setdefault(template, [])
                        analysis["template_usage"][template].append(str(rel_path))
                
                # Complexity metrics
                analysis["complexity_metrics"][str(rel_path)] = {
                    "lines": lines,
                    "has_stages": "stages:" in content,
                    "has_jobs": "jobs:" in content,
                    "has_templates": "template:" in content,
                    "has_parameters": "parameters:" in content,
                    "has_variables": "variables:" in content
                }
                
                # Special analysis for managed DB pipeline
                if "azure-pipelines-managed-db.yml" in str(rel_path):
                    analysis["managed_db_analysis"] = analyze_managed_db_pipeline(content, rel_path)
                
        except Exception as e:
            print(f"⚠️ Error analyzing {yaml_file}: {e}")
    
    # Generate recommendations
    generate_recommendations(analysis)
    
    # Find most used templates
    if analysis["template_usage"]:
        most_used = sorted(analysis["template_usage"].items(), key=lambda x: len(x[1]), reverse=True)[:5]
        analysis["most_used_templates"] = {template: len(usage) for template, usage in most_used}
    
    # Save results
    with open(results_path / "terramiso_analysis.json", "w") as f:
        json.dump(analysis, f, indent=2)
    
    # Print summary
    print_summary(analysis)
    
    return analysis

def analyze_managed_db_pipeline(content, file_path):
    """Special analysis for the managed DB pipeline"""
    analysis = {
        "file_path": str(file_path),
        "template_references": [],
        "potential_issues": [],
        "environment_config": {}
    }
    
    # Extract template references
    templates = re.findall(r'template:\s*([^\s\n]+)', content)
    analysis["template_references"] = [t.strip('"\'') for t in templates]
    
    # Check for potential issues
    if "dependsOn:" in content and "template:" in content:
        analysis["potential_issues"].append("Potential dependency conflict between stage and job templates")
    
    if "dev-csp" in content and "dev" in content:
        analysis["potential_issues"].append("Mixed environment naming (dev-csp and dev)")
    
    # Extract environment configuration
    env_matches = re.findall(r'environment.*?:\s*([^\s\n]+)', content)
    if env_matches:
        analysis["environment_config"]["environments"] = env_matches
    
    return analysis

def generate_recommendations(analysis):
    """Generate simplification recommendations"""
    recommendations = []
    
    # File count recommendations
    total_files = analysis["total_files"]
    if total_files > 50:
        recommendations.append(f"High file count ({total_files}): Consider consolidating to <20 files")
    elif total_files > 30:
        recommendations.append(f"Moderate file count ({total_files}): Consider consolidating to <15 files")
    
    # Template complexity
    template_count = len(analysis["template_usage"])
    if template_count > 30:
        recommendations.append(f"Complex template hierarchy ({template_count} templates): Consider flattening to <15 templates")
    elif template_count > 20:
        recommendations.append(f"Moderate template complexity ({template_count} templates): Consider consolidation")
    
    # Large files
    large_files = [f for f, metrics in analysis["complexity_metrics"].items() if metrics["lines"] > 200]
    if large_files:
        recommendations.append(f"Found {len(large_files)} large files (>200 lines): Consider breaking into smaller components")
    
    # Directory distribution
    pipeline_dirs = [d for d in analysis["files_by_directory"].keys() if "pipeline" in d.lower()]
    if len(pipeline_dirs) > 3:
        recommendations.append(f"Pipeline files spread across {len(pipeline_dirs)} directories: Consider consolidation")
    
    # Managed DB specific recommendations
    managed_db = analysis.get("managed_db_analysis", {})
    if managed_db.get("potential_issues"):
        recommendations.append("Resolve configuration issues in managed DB pipeline")
    
    analysis["recommendations"] = recommendations

def print_summary(analysis):
    """Print analysis summary"""
    print("\n" + "="*60)
    print("📊 YTBD PIPELINE ANALYSIS SUMMARY")
    print("="*60)
    
    print(f"\n📈 OVERVIEW")
    print(f"Total files analyzed: {analysis['total_files']}")
    print(f"Template references: {len(analysis['template_usage'])}")
    print(f"Large files (>200 lines): {len([f for f, m in analysis['complexity_metrics'].items() if m['lines'] > 200])}")
    
    print(f"\n📁 FILES BY DIRECTORY")
    for directory, count in sorted(analysis["files_by_directory"].items()):
        print(f"  {directory}: {count} files")
    
    if analysis.get("most_used_templates"):
        print(f"\n🔗 MOST USED TEMPLATES")
        for template, usage_count in analysis["most_used_templates"].items():
            print(f"  {template}: used {usage_count} times")
    
    # Managed DB analysis
    managed_db = analysis.get("managed_db_analysis", {})
    if managed_db:
        print(f"\n🗄️ MANAGED DB PIPELINE ANALYSIS")
        print(f"Template references: {len(managed_db.get('template_references', []))}")
        if managed_db.get("potential_issues"):
            print(f"Issues found:")
            for issue in managed_db["potential_issues"]:
                print(f"  ⚠️ {issue}")
    
    print(f"\n💡 RECOMMENDATIONS ({len(analysis['recommendations'])})")
    for i, rec in enumerate(analysis["recommendations"], 1):
        print(f"  {i}. {rec}")
    
    print(f"\n✅ Analysis complete! Results saved to /workspace/results/terramiso_analysis.json")

def main():
    """Main function"""
    try:
        print("🚀 Starting YTBD Pipeline Analysis with Terramiso")
        result = analyze_ytbd_pipelines()
        print("🎉 Terramiso analysis completed successfully!")
        return 0
    except Exception as e:
        print(f"❌ Analysis failed: {e}")
        import traceback
        traceback.print_exc()
        return 1

if __name__ == "__main__":
    sys.exit(main())
