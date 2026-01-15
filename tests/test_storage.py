"""
Unit tests for the TaskStorage class
"""

import pytest
import os
import json
from storage import TaskStorage
from models import Task


class TestTaskStorage:
    """Test suite for TaskStorage class."""
    
    def test_storage_initialization(self, temp_json_file):
        """Test that storage initializes correctly."""
        storage = TaskStorage(temp_json_file)
        assert storage.filename == temp_json_file
        assert os.path.exists(temp_json_file)
    
    def test_storage_creates_file_if_not_exists(self):
        """Test that storage creates file if it doesn't exist."""
        filename = "test_nonexistent.json"
        
        # Ensure file doesn't exist
        if os.path.exists(filename):
            os.remove(filename)
        
        storage = TaskStorage(filename)
        assert os.path.exists(filename)
        
        # Cleanup
        os.remove(filename)
    
    def test_save_empty_tasks_list(self, task_storage, temp_json_file):
        """Test saving an empty list of tasks."""
        task_storage.save_tasks([])
        
        with open(temp_json_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        assert data == []
    
    def test_save_single_task(self, task_storage, sample_task, temp_json_file):
        """Test saving a single task."""
        task_storage.save_tasks([sample_task])
        
        with open(temp_json_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        assert len(data) == 1
        assert data[0]["id"] == sample_task.id
        assert data[0]["title"] == sample_task.title
    
    def test_save_multiple_tasks(self, task_storage, sample_tasks_list, temp_json_file):
        """Test saving multiple tasks."""
        task_storage.save_tasks(sample_tasks_list)
        
        with open(temp_json_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        assert len(data) == 3
        assert data[0]["title"] == "Task 1"
        assert data[1]["title"] == "Task 2"
        assert data[2]["title"] == "Task 3"
    
    def test_load_empty_tasks(self, task_storage, temp_json_file):
        """Test loading when file is empty."""
        with open(temp_json_file, 'w', encoding='utf-8') as f:
            json.dump([], f)
        
        tasks = task_storage.load_tasks()
        assert tasks == []
    
    def test_load_single_task(self, task_storage, sample_task, temp_json_file):
        """Test loading a single task."""
        # Save task first
        with open(temp_json_file, 'w', encoding='utf-8') as f:
            json.dump([sample_task.to_dict()], f)
        
        # Load tasks
        tasks = task_storage.load_tasks()
        
        assert len(tasks) == 1
        assert isinstance(tasks[0], Task)
        assert tasks[0].id == sample_task.id
        assert tasks[0].title == sample_task.title
    
    def test_load_multiple_tasks(self, task_storage, sample_tasks_list, temp_json_file):
        """Test loading multiple tasks."""
        # Save tasks first
        task_dicts = [t.to_dict() for t in sample_tasks_list]
        with open(temp_json_file, 'w', encoding='utf-8') as f:
            json.dump(task_dicts, f)
        
        # Load tasks
        tasks = task_storage.load_tasks()
        
        assert len(tasks) == 3
        assert all(isinstance(t, Task) for t in tasks)
        assert tasks[0].title == "Task 1"
        assert tasks[1].title == "Task 2"
        assert tasks[2].title == "Task 3"
    
    def test_save_and_load_roundtrip(self, task_storage, sample_tasks_list):
        """Test that save -> load preserves all task data."""
        # Save tasks
        task_storage.save_tasks(sample_tasks_list)
        
        # Load tasks
        loaded_tasks = task_storage.load_tasks()
        
        assert len(loaded_tasks) == len(sample_tasks_list)
        
        for original, loaded in zip(sample_tasks_list, loaded_tasks):
            assert loaded.id == original.id
            assert loaded.title == original.title
            assert loaded.description == original.description
            assert loaded.status == original.status
            assert loaded.created_at == original.created_at
    
    def test_load_corrupted_json_file(self, task_storage, temp_json_file):
        """Test loading from a corrupted JSON file."""
        # Write invalid JSON
        with open(temp_json_file, 'w', encoding='utf-8') as f:
            f.write("this is not valid json{{{")
        
        # Should return empty list instead of crashing
        tasks = task_storage.load_tasks()
        assert tasks == []
    
    def test_load_nonexistent_file(self):
        """Test loading from a file that doesn't exist."""
        storage = TaskStorage("nonexistent_file_xyz.json")
        tasks = storage.load_tasks()
        
        # Should create the file and return empty list
        assert tasks == []
        assert os.path.exists("nonexistent_file_xyz.json")
        
        # Cleanup
        os.remove("nonexistent_file_xyz.json")
    
    def test_json_format_is_readable(self, task_storage, sample_task, temp_json_file):
        """Test that saved JSON is properly formatted and readable."""
        task_storage.save_tasks([sample_task])
        
        with open(temp_json_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Should be indented (not minified)
        assert '\n' in content
        assert '  ' in content  # Should have indentation
    
    def test_utf8_encoding_support(self, task_storage, temp_json_file):
        """Test that UTF-8 characters are properly saved and loaded."""
        task_with_unicode = Task(
            title="Tarea con acentos: ñ, á, é, í, ó, ú",
            description="Descripción con emojis 🎉 📋 ✓",
            status="pending"
        )
        
        # Save and load
        task_storage.save_tasks([task_with_unicode])
        loaded_tasks = task_storage.load_tasks()
        
        assert len(loaded_tasks) == 1
        assert loaded_tasks[0].title == task_with_unicode.title
        assert loaded_tasks[0].description == task_with_unicode.description
    
    def test_get_file_path(self, task_storage, temp_json_file):
        """Test getting the absolute file path."""
        path = task_storage.get_file_path()
        
        assert os.path.isabs(path)
        assert path == os.path.abspath(temp_json_file)
    
    def test_save_preserves_task_order(self, task_storage, sample_tasks_list, temp_json_file):
        """Test that task order is preserved after save/load."""
        task_storage.save_tasks(sample_tasks_list)
        loaded_tasks = task_storage.load_tasks()
        
        for i, (original, loaded) in enumerate(zip(sample_tasks_list, loaded_tasks)):
            assert loaded.id == original.id, f"Task at index {i} has different ID"
    
    def test_save_tasks_with_different_statuses(self, task_storage, temp_json_file):
        """Test saving tasks with mixed statuses."""
        tasks = [
            Task(title="Pending 1", description="", status="pending"),
            Task(title="Completed 1", description="", status="completed"),
            Task(title="Pending 2", description="", status="pending"),
        ]
        
        task_storage.save_tasks(tasks)
        loaded_tasks = task_storage.load_tasks()
        
        assert loaded_tasks[0].status == "pending"
        assert loaded_tasks[1].status == "completed"
        assert loaded_tasks[2].status == "pending"
