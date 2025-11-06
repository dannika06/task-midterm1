#!/usr/bin/env python3
"""
Autograding Test: Check Test Coverage
Verifies that test coverage meets the 85% requirement.
"""

import subprocess
import sys
import re

def check_coverage():
    """Run pytest with coverage and check if it meets 85% threshold."""
    try:
        result = subprocess.run(
            ['pytest', '--cov=src', '--cov-report=term-missing'],
            capture_output=True,
            text=True
        )
        
        print(result.stdout)
        if result.stderr:
            print(result.stderr)
        
        # Extract coverage percentage
        match = re.search(r'TOTAL\s+\d+\s+\d+\s+(\d+)%', result.stdout)
        if match:
            coverage = int(match.group(1))
            print(f"\n📊 Test Coverage: {coverage}%")
            
            if coverage >= 85:
                print(f"✅ Coverage meets requirement (≥85%)")
                return True
            else:
                print(f"❌ Coverage below requirement: {coverage}% < 85%")
                return False
        else:
            print("❌ Could not determine coverage percentage")
            return False
            
    except FileNotFoundError:
        print("❌ pytest or pytest-cov not found")
        return False
    except Exception as e:
        print(f"❌ Error checking coverage: {e}")
        return False

if __name__ == "__main__":
    if check_coverage():
        print("\n✅ Coverage check passed!")
        sys.exit(0)
    else:
        print("\n❌ Coverage check failed")
        sys.exit(1)

