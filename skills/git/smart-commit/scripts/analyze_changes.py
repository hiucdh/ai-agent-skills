#!/usr/bin/env python3
"""
Git Change Analysis Script

Analyzes git changes and suggests appropriate commit type and message.

Usage:
    python analyze_changes.py
"""

import subprocess
import sys
import re
from pathlib import Path
from collections import Counter


def run_git_command(cmd: list[str]) -> str:
    """Run a git command and return output."""
    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            check=True
        )
        return result.stdout
    except subprocess.CalledProcessError as e:
        print(f"Error running git command: {e}")
        return ""


def analyze_file_types(files: list[str]) -> dict:
    """Analyze file types and categorize them."""
    categories = {
        'source': [],
        'test': [],
        'docs': [],
        'config': [],
        'build': [],
        'ci': []
    }
    
    for file in files:
        path = Path(file)
        
        # Test files
        if 'test' in file.lower() or file.endswith('_test.py') or file.endswith('.test.js'):
            categories['test'].append(file)
        # Documentation
        elif path.suffix in ['.md', '.rst', '.txt'] or 'docs/' in file or 'README' in file:
            categories['docs'].append(file)
        # CI/CD
        elif '.github/' in file or '.gitlab-ci' in file or 'Jenkinsfile' in file:
            categories['ci'].append(file)
        # Build/Config
        elif file in ['package.json', 'requirements.txt', 'Cargo.toml', 'pom.xml', 'build.gradle']:
            categories['build'].append(file)
        elif path.suffix in ['.yaml', '.yml', '.toml', '.json', '.ini', '.conf']:
            categories['config'].append(file)
        # Source code
        else:
            categories['source'].append(file)
    
    return categories


def suggest_commit_type(categories: dict, diff_content: str) -> tuple[str, str]:
    """
    Suggest commit type based on file categories and diff content.
    
    Returns:
        Tuple of (type, reason)
    """
    # Check for breaking changes
    if 'BREAKING' in diff_content or 'breaking change' in diff_content.lower():
        return 'feat', 'Breaking change detected'
    
    # Priority order for commit types
    if categories['test'] and not categories['source']:
        return 'test', 'Only test files modified'
    
    if categories['docs'] and not categories['source'] and not categories['test']:
        return 'docs', 'Only documentation modified'
    
    if categories['ci']:
        return 'ci', 'CI/CD configuration modified'
    
    if categories['build']:
        return 'build', 'Build configuration or dependencies modified'
    
    # Analyze diff content for source files
    if categories['source']:
        # Check for new features (new functions, classes, files)
        if re.search(r'^\+\s*(def|class|function|const|let|var)\s+\w+', diff_content, re.MULTILINE):
            new_additions = len(re.findall(r'^\+\s*(def|class|function)', diff_content, re.MULTILINE))
            if new_additions > 0:
                return 'feat', f'New code additions detected ({new_additions} new definitions)'
        
        # Check for bug fixes (fix, bug, issue keywords)
        if re.search(r'(fix|bug|issue|error|crash)', diff_content, re.IGNORECASE):
            return 'fix', 'Bug fix keywords detected in changes'
        
        # Check for refactoring (mostly modifications, no new features)
        additions = diff_content.count('\n+')
        deletions = diff_content.count('\n-')
        if additions > 0 and deletions > 0 and abs(additions - deletions) < 10:
            return 'refactor', 'Balanced additions/deletions suggest refactoring'
        
        # Check for performance improvements
        if re.search(r'(performance|optimize|cache|speed)', diff_content, re.IGNORECASE):
            return 'perf', 'Performance-related keywords detected'
        
        # Check for style changes
        if re.search(r'(format|style|lint|prettier)', diff_content, re.IGNORECASE):
            return 'style', 'Style/formatting keywords detected'
        
        # Default to feat for source changes
        return 'feat', 'Source code modifications (default to feat)'
    
    # Default
    return 'chore', 'Miscellaneous changes'


def extract_scope(files: list[str]) -> str:
    """Extract a suggested scope from modified files."""
    if not files:
        return ''
    
    # Try to find common directory
    paths = [Path(f) for f in files]
    
    # Get first-level directories
    dirs = [p.parts[0] if len(p.parts) > 1 else p.stem for p in paths]
    
    # Find most common directory
    if dirs:
        most_common = Counter(dirs).most_common(1)[0][0]
        # Clean up scope name
        scope = most_common.replace('_', '-').replace('.', '-').lower()
        return scope
    
    return ''


def main():
    """Main entry point."""
    print("🔍 Analyzing Git Changes...\n")
    
    # Get staged files
    status_output = run_git_command(['git', 'status', '--porcelain'])
    if not status_output:
        print("❌ No changes detected or not in a git repository")
        sys.exit(1)
    
    # Parse staged files
    staged_files = []
    for line in status_output.strip().split('\n'):
        if line.startswith('M ') or line.startswith('A ') or line.startswith('D '):
            file = line[3:].strip()
            staged_files.append(file)
    
    if not staged_files:
        print("⚠️  No staged files found. Run 'git add' first.")
        print("\nModified files:")
        for line in status_output.strip().split('\n'):
            print(f"  {line}")
        sys.exit(0)
    
    print(f"📁 Staged files ({len(staged_files)}):")
    for file in staged_files:
        print(f"   • {file}")
    print()
    
    # Analyze file types
    categories = analyze_file_types(staged_files)
    
    print("📊 File Categories:")
    for category, files in categories.items():
        if files:
            print(f"   • {category}: {len(files)} file(s)")
    print()
    
    # Get diff content
    diff_output = run_git_command(['git', 'diff', '--staged'])
    
    # Suggest commit type
    commit_type, reason = suggest_commit_type(categories, diff_output)
    
    print(f"💡 Suggested Commit Type: {commit_type}")
    print(f"   Reason: {reason}")
    print()
    
    # Suggest scope
    scope = extract_scope(staged_files)
    if scope:
        print(f"🎯 Suggested Scope: {scope}")
        print()
    
    # Generate example commit message
    example_desc = "describe your changes here"
    if scope:
        example_message = f"{commit_type}({scope}): {example_desc}"
    else:
        example_message = f"{commit_type}: {example_desc}"
    
    print("📝 Example Commit Message:")
    print(f"   {example_message}")
    print()
    
    # Check for potential breaking changes
    if 'BREAKING' in diff_output or 'breaking' in diff_output.lower():
        print("⚠️  BREAKING CHANGE DETECTED!")
        print("   Consider adding '!' after scope and BREAKING CHANGE footer:")
        if scope:
            print(f"   {commit_type}({scope})!: {example_desc}")
        else:
            print(f"   {commit_type}!: {example_desc}")
        print()
        print("   BREAKING CHANGE: Describe the breaking change here")
        print()
    
    print("✅ Analysis complete!")
    print("\nNext steps:")
    print("1. Generate commit message based on suggestions above")
    print("2. Validate with: python scripts/validate_commit.py \"<message>\"")
    print("3. Commit with: git commit -m \"<message>\"")


if __name__ == '__main__':
    main()
