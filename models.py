"""
Task Model
Defines the Task class with attributes and methods for serialization.
"""

from datetime import datetime
import uuid


class Task:
    """Represents a single task with title, description, and status."""
    
    def __init__(self, title, description, task_id=None, status="pending", created_at=None):
        """
        Initialize a new task.
        
        Args:
            title (str): Task title
            description (str): Task description
            task_id (str, optional): Unique identifier. Generated if not provided.
            status (str, optional): Task status ('pending' or 'completed'). Defaults to 'pending'.
            created_at (str, optional): Creation timestamp. Generated if not provided.
        """
        self.id = task_id or str(uuid.uuid4())
        self.title = title
        self.description = description
        self.status = status
        self.created_at = created_at or datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    def to_dict(self):
        """
        Convert task to dictionary for JSON serialization.
        
        Returns:
            dict: Task data as dictionary
        """
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "status": self.status,
            "created_at": self.created_at
        }
    
    @classmethod
    def from_dict(cls, data):
        """
        Create a Task instance from a dictionary.
        
        Args:
            data (dict): Dictionary containing task data
            
        Returns:
            Task: New Task instance
        """
        return cls(
            title=data["title"],
            description=data["description"],
            task_id=data["id"],
            status=data["status"],
            created_at=data["created_at"]
        )
    
    def toggle_status(self):
        """Toggle task status between 'pending' and 'completed'."""
        self.status = "completed" if self.status == "pending" else "pending"
    
    def is_completed(self):
        """
        Check if task is completed.
        
        Returns:
            bool: True if completed, False otherwise
        """
        return self.status == "completed"
    
    def __str__(self):
        """
        String representation of the task.
        
        Returns:
            str: Formatted task information
        """
        status_icon = "✓" if self.is_completed() else "○"
        return f"[{status_icon}] {self.title}"
