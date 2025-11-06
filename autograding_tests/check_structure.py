#!/usr/bin/env python3
"""
Autograding Test: Check Project Structure
Verifies that the required directory structure and files exist.
"""

import os
import sys

def check_structure():
    """Check if required files and directories exist."""
    required_items = [
        ('src', True),
        ('tests', True),
        ('src/__init__.py', False),
        ('tests/__init__.py', False),
        ('src/task.py', False),
        ('tests/test_task.py', False),
        ('.gitignore', False),
        ('requirements.txt', False),
        ('README.md', False),
    ]
    
    missing = []
    for item, is_dir in required_items:
        if is_dir:
            if not os.path.isdir(item):
                missing.append(f"Directory: {item}")
        else:
            if not os.path.isfile(item):
                missing.append(f"File: {item}")
    
    if missing:
        print("❌ Missing required items:")
        for item in missing:
            print(f"  - {item}")
        return False
    
    print("✅ All required files and directories exist")
    return True

def check_gitignore():
    """Check if .gitignore contains required entries."""
    required_entries = ['venv/', '__pycache__/', '*.pyc', '.pytest_cache/']
    
    try:
        with open('.gitignore', 'r') as f:
            content = f.read()
        
        missing = [entry for entry in required_entries if entry not in content]
        
        if missing:
            print("❌ .gitignore missing entries:")
            for entry in missing:
                print(f"  - {entry}")
            return False
        
        print("✅ .gitignore properly configured")
        return True
    except FileNotFoundError:
        print("❌ .gitignore file not found")
        return False

def check_venv_not_committed():
    """Check that venv directory is not in the repository."""
    if os.path.isdir('venv') and os.path.isdir('.git'):
        # Check if venv is tracked
        import subprocess
        result = subprocess.run(['git', 'ls-files', 'venv/'], 
                              capture_output=True, text=True)
        if result.stdout.strip():
            print("❌ venv directory should not be committed to git")
            return False
    
    print("✅ venv properly excluded from repository")
    return True

if __name__ == "__main__":
    results = [
        check_structure(),
        check_gitignore(),
        check_venv_not_committed()
    ]
    
    if all(results):
        print("\n✅ All structure checks passed!")
        sys.exit(0)
    else:
        print("\n❌ Some structure checks failed")
        sys.exit(1)

