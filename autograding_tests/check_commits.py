#!/usr/bin/env python3
"""
Autograding Test: Check Git Commit History
Verifies that students have made sufficient commits with meaningful messages.
"""

import subprocess
import sys

def check_commit_count():
    """Check if there are at least 6 commits."""
    try:
        result = subprocess.run(
            ['git', 'rev-list', '--count', 'HEAD'],
            capture_output=True,
            text=True,
            check=True
        )
        count = int(result.stdout.strip())
        
        if count >= 6:
            print(f"✅ Found {count} commits (minimum 6 required)")
            return True
        else:
            print(f"❌ Only {count} commits found (minimum 6 required)")
            return False
    except subprocess.CalledProcessError:
        print("❌ Could not check commit history")
        return False
    except ValueError:
        print("❌ Invalid commit count")
        return False

def check_commit_messages():
    """Check if commit messages are meaningful (not too short)."""
    try:
        result = subprocess.run(
            ['git', 'log', '--pretty=format:%s'],
            capture_output=True,
            text=True,
            check=True
        )
        
        messages = result.stdout.strip().split('\n')
        short_messages = [msg for msg in messages if len(msg) < 10]
        
        if len(short_messages) > len(messages) / 2:
            print(f"❌ Too many short commit messages ({len(short_messages)}/{len(messages)})")
            print("   Commit messages should be descriptive")
            return False
        
        print(f"✅ Commit messages are adequately descriptive")
        return True
    except subprocess.CalledProcessError:
        print("❌ Could not check commit messages")
        return False

if __name__ == "__main__":
    results = [
        check_commit_count(),
        check_commit_messages()
    ]
    
    if all(results):
        print("\n✅ All commit checks passed!")
        sys.exit(0)
    else:
        print("\n❌ Some commit checks failed")
        sys.exit(1)

