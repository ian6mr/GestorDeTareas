"""
Storage Module
Handles JSON persistence for tasks.
"""

import json
import os
from models import Task


class TaskStorage:
    """Manages loading and saving tasks to a JSON file."""
    
    def __init__(self, filename="tasks.json"):
        """
        Initialize storage with a filename.
        
        Args:
            filename (str): Name of the JSON file to use for storage
        """
        self.filename = filename
        self._ensure_file_exists()
    
    def _ensure_file_exists(self):
        """Create an empty JSON file if it doesn't exist."""
        if not os.path.exists(self.filename):
            with open(self.filename, 'w', encoding='utf-8') as f:
                json.dump([], f)
    
    def load_tasks(self):
        """
        Load all tasks from the JSON file.
        
        Returns:
            list[Task]: List of Task objects
        """
        try:
            with open(self.filename, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return [Task.from_dict(task_data) for task_data in data]
        except (json.JSONDecodeError, FileNotFoundError):
            # If file is corrupted or missing, return empty list
            return []
    
    def save_tasks(self, tasks):
        """
        Save all tasks to the JSON file.
        
        Args:
            tasks (list[Task]): List of Task objects to save
        """
        try:
            with open(self.filename, 'w', encoding='utf-8') as f:
                task_dicts = [task.to_dict() for task in tasks]
                json.dump(task_dicts, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"Error saving tasks: {e}")
    
    def get_file_path(self):
        """
        Get the absolute path of the storage file.
        
        Returns:
            str: Absolute path to the JSON file
        """
        return os.path.abspath(self.filename)
