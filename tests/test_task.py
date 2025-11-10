"""
Tests for the Task class.

IMPORTANT: Follow Test-Driven Development (TDD) principles!
1. Write a test first
2. Run the test (it should fail)
3. Implement the minimal code to make it pass
4. Commit your changes
5. Repeat for the next feature

Remember to commit after each test/implementation pair!
"""

import pytest
from src.task import Task


# TODO: Write your tests here
# Required tests (minimum 4):
# 1. Test task creation with valid data
# 2. Test task creation with empty title raises ValueError
# 3. Test mark_complete changes status
# 4. Test to_dict returns correct format

# Example test structure (uncomment and complete):
def test_create_task_with_valid_data():
    """Test creating a task with valid title and description."""
    #Arrange
    task = Task("Write tests", "Practice TDD")
    #Act & Assert
    assert task.title == "Write tests"
    assert task.description == "Practice TDD"
    assert task.is_complete == False

def test_create_task_with_empty_title():
    """Test that empty title raises ValueError."""
    with pytest.raises(ValueError):
        Task("", "Some description")

def test_mark_complete_changes_status():
    """Test that mark_complete sets is_complete to True."""
    task = Task("Sample Task", "Sample Description")
    task.mark_complete()
    assert task.is_complete == True

def test_to_dict_returns_correct_format():
    """Test that to_dict returns the correct dictionary representation."""
    task = Task("Sample Task", "Sample Description")
    expected_dict = {
        "title": "Sample Task",
        "description": "Sample Description",
        "is_complete": False
    }
    assert task.to_dict() == expected_dict

# TODO: Add a pytest fixture for common test setup (Part 4)
@pytest.fixture
def sample_task():
    """Create a sample task for testing."""
    return Task("Test Task", "Test Description")

def test_mark_complete(sample_task):
    """Test marking a task as complete."""
    sample_task.mark_complete()
    assert sample_task.is_complete == True

# TODO: Add a parametrized test (Part 4)
@pytest.mark.parametrize("title,description", [
    ("Task 1", "Description 1"),
    ("Task 2", "Description 2"),
])
def test_create_multiple_tasks(title, description):
    task = Task(title, description)
    assert task.title == title
    assert task.description == description
    assert task.is_complete == False

