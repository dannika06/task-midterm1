#!/usr/bin/env python3
"""
Autograding Test: Check Task Class Implementation
Verifies that the Task class has required functionality.
"""

import sys
import os

# Add src to path
sys.path.insert(0, os.path.abspath('src'))

def test_task_class():
    """Test the Task class implementation."""
    try:
        from task import Task
        
        # Test 1: Task creation with valid data
        print("Testing task creation...")
        task = Task("Test Title", "Test Description")
        
        assert hasattr(task, 'title'), "Task must have 'title' attribute"
        assert hasattr(task, 'description'), "Task must have 'description' attribute"
        assert hasattr(task, 'is_complete'), "Task must have 'is_complete' attribute"
        
        assert task.title == "Test Title", "Title not set correctly"
        assert task.description == "Test Description", "Description not set correctly"
        assert task.is_complete == False, "is_complete should default to False"
        
        print("✅ Task creation works correctly")
        
        # Test 2: Empty title validation
        print("\nTesting empty title validation...")
        try:
            invalid_task = Task("", "Description")
            print("❌ Empty title should raise ValueError")
            return False
        except ValueError:
            print("✅ Empty title correctly raises ValueError")
        
        # Test 3: mark_complete method
        print("\nTesting mark_complete method...")
        task.mark_complete()
        assert task.is_complete == True, "mark_complete should set is_complete to True"
        print("✅ mark_complete method works correctly")
        
        # Test 4: to_dict method
        print("\nTesting to_dict method...")
        task2 = Task("Title", "Desc")
        task_dict = task2.to_dict()
        
        assert isinstance(task_dict, dict), "to_dict should return a dictionary"
        assert 'title' in task_dict, "Dictionary should contain 'title'"
        assert 'description' in task_dict, "Dictionary should contain 'description'"
        assert 'is_complete' in task_dict, "Dictionary should contain 'is_complete'"
        
        assert task_dict['title'] == "Title"
        assert task_dict['description'] == "Desc"
        assert task_dict['is_complete'] == False
        
        print("✅ to_dict method works correctly")
        
        return True
        
    except ImportError as e:
        print(f"❌ Could not import Task class: {e}")
        return False
    except AttributeError as e:
        print(f"❌ Task class missing required attribute or method: {e}")
        return False
    except AssertionError as e:
        print(f"❌ Task class test failed: {e}")
        return False
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return False

if __name__ == "__main__":
    if test_task_class():
        print("\n✅ All Task class checks passed!")
        sys.exit(0)
    else:
        print("\n❌ Task class checks failed")
        sys.exit(1)

