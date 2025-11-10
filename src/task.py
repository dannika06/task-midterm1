"""
Task class implementation for midterm project.

TODO: Implement the Task class following TDD principles.
      Remember to write tests BEFORE implementing each feature!
"""


class Task:
    """
    A class representing a task with title, description, and completion status.
    
    TODO: Implement this class with the following requirements:
    - Properties: title, description, is_complete (defaults to False)
    - Method: mark_complete() - sets is_complete to True
    - Method: to_dict() - returns task as dictionary
    - Validation: title must not be empty (raise ValueError)
    """
    
    def __init__(self, title: str, description: str):
        """
        Initialize a new Task.
        
        Args:
            title: The task title (must not be empty)
            description: The task description
            
        Raises:
            ValueError: If title is empty
        """
        # TODO: Implement initialization
        # Remember to validate that title is not empty!
        if not title:
            raise ValueError("Title cannot be empty")
        self.title = title
        self.description = description
        self.is_complete = False
    
    def mark_complete(self):
        """Mark the task as complete."""
        # TODO: Implement this method
        self.is_complete = True
    
    def to_dict(self):
        """
        Convert the task to a dictionary.
        
        Returns:
            dict: Dictionary with 'title', 'description', and 'is_complete' keys
        """
        # TODO: Implement this method
        return {
            "title": self.title,
            "description": self.description,
            "is_complete": self.is_complete
        }

