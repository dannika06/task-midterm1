#!/usr/bin/env python3
"""
Autograding Test: Run Student's Tests
Verifies that the student's test suite passes and checks test count.
"""

import subprocess
import sys
import re

def run_pytest():
    """Run pytest and check if all tests pass."""
    try:
        result = subprocess.run(
            ['pytest', '-v', 'tests/'],
            capture_output=True,
            text=True
        )
        
        print(result.stdout)
        if result.stderr:
            print(result.stderr)
        
        # Check if tests passed
        if result.returncode == 0:
            # Count number of tests
            match = re.search(r'(\d+) passed', result.stdout)
            if match:
                test_count = int(match.group(1))
                if test_count >= 4:
                    print(f"\n✅ All {test_count} tests passed (minimum 4 required)")
                    return True
                else:
                    print(f"\n❌ Only {test_count} tests found (minimum 4 required)")
                    return False
            else:
                print("\n✅ Tests passed but could not count them")
                return True
        else:
            print("\n❌ Some tests failed")
            return False
            
    except FileNotFoundError:
        print("❌ pytest not found. Make sure it's installed.")
        return False
    except Exception as e:
        print(f"❌ Error running tests: {e}")
        return False

def check_test_requirements():
    """Check if tests include required test types."""
    try:
        with open('tests/test_task.py', 'r') as f:
            content = f.read()
        
        checks = {
            'pytest.fixture': 'fixture',
            'pytest.mark.parametrize': 'parametrized test',
            'pytest.raises': 'exception test'
        }
        
        missing = []
        for pattern, name in checks.items():
            if pattern not in content:
                missing.append(name)
        
        if missing:
            print(f"⚠️  Consider adding: {', '.join(missing)}")
        else:
            print("✅ Advanced testing features detected")
        
        return True  # Don't fail for this, just inform
        
    except FileNotFoundError:
        print("❌ tests/test_task.py not found")
        return False

if __name__ == "__main__":
    results = [
        run_pytest(),
        check_test_requirements()
    ]
    
    if results[0]:  # Only require pytest to pass
        print("\n✅ Test execution passed!")
        sys.exit(0)
    else:
        print("\n❌ Test execution failed")
        sys.exit(1)

