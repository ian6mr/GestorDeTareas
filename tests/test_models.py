"""
Unit tests for the Task model
"""

import pytest
from models import Task
from datetime import datetime


class TestTask:
    """Test suite for Task class."""
    
    def test_task_creation_with_defaults(self):
        """Test creating a task with minimal parameters."""
        task = Task(title="Test Task", description="Test Description")
        
        assert task.title == "Test Task"
        assert task.description == "Test Description"
        assert task.status == "pending"  # Default status
        assert task.id is not None  # UUID should be generated
        assert task.created_at is not None  # Timestamp should be generated
    
    def test_task_creation_with_all_parameters(self, sample_task):
        """Test creating a task with all parameters provided."""
        assert sample_task.id == "test-id-123"
        assert sample_task.title == "Test Task"
        assert sample_task.description == "This is a test task"
        assert sample_task.status == "pending"
        assert sample_task.created_at == "2026-01-15 12:00:00"
    
    def test_task_id_is_unique(self):
        """Test that each task gets a unique ID when created."""
        task1 = Task(title="Task 1", description="Description 1")
        task2 = Task(title="Task 2", description="Description 2")
        
        assert task1.id != task2.id
    
    def test_task_to_dict(self, sample_task):
        """Test converting task to dictionary."""
        task_dict = sample_task.to_dict()
        
        assert isinstance(task_dict, dict)
        assert task_dict["id"] == "test-id-123"
        assert task_dict["title"] == "Test Task"
        assert task_dict["description"] == "This is a test task"
        assert task_dict["status"] == "pending"
        assert task_dict["created_at"] == "2026-01-15 12:00:00"
    
    def test_task_from_dict(self, sample_task_data):
        """Test creating task from dictionary."""
        task = Task.from_dict(sample_task_data)
        
        assert task.id == "test-id-456"
        assert task.title == "Another Test"
        assert task.description == "Another test task"
        assert task.status == "completed"
        assert task.created_at == "2026-01-15 13:00:00"
    
    def test_task_serialization_roundtrip(self, sample_task):
        """Test that to_dict -> from_dict preserves all data."""
        task_dict = sample_task.to_dict()
        restored_task = Task.from_dict(task_dict)
        
        assert restored_task.id == sample_task.id
        assert restored_task.title == sample_task.title
        assert restored_task.description == sample_task.description
        assert restored_task.status == sample_task.status
        assert restored_task.created_at == sample_task.created_at
    
    def test_is_completed_when_pending(self, sample_task):
        """Test is_completed returns False for pending tasks."""
        assert sample_task.is_completed() is False
    
    def test_is_completed_when_completed(self, sample_task_data):
        """Test is_completed returns True for completed tasks."""
        task = Task.from_dict(sample_task_data)
        assert task.is_completed() is True
    
    def test_toggle_status_pending_to_completed(self, sample_task):
        """Test toggling status from pending to completed."""
        assert sample_task.status == "pending"
        sample_task.toggle_status()
        assert sample_task.status == "completed"
        assert sample_task.is_completed() is True
    
    def test_toggle_status_completed_to_pending(self, sample_task):
        """Test toggling status from completed to pending."""
        sample_task.status = "completed"
        assert sample_task.status == "completed"
        
        sample_task.toggle_status()
        assert sample_task.status == "pending"
        assert sample_task.is_completed() is False
    
    def test_toggle_status_multiple_times(self, sample_task):
        """Test toggling status multiple times."""
        original_status = sample_task.status
        
        sample_task.toggle_status()
        assert sample_task.status != original_status
        
        sample_task.toggle_status()
        assert sample_task.status == original_status
    
    def test_task_str_representation_pending(self):
        """Test string representation for pending task."""
        task = Task(title="My Task", description="Description", status="pending")
        task_str = str(task)
        
        assert "○" in task_str  # Pending indicator
        assert "My Task" in task_str
    
    def test_task_str_representation_completed(self):
        """Test string representation for completed task."""
        task = Task(title="My Task", description="Description", status="completed")
        task_str = str(task)
        
        assert "✓" in task_str  # Completed indicator
        assert "My Task" in task_str
    
    def test_task_creation_with_empty_description(self):
        """Test creating a task with empty description."""
        task = Task(title="Only Title", description="")
        
        assert task.title == "Only Title"
        assert task.description == ""
        assert task.status == "pending"
    
    def test_task_timestamp_format(self):
        """Test that created_at timestamp has correct format."""
        task = Task(title="Test", description="Test")
        
        # Try parsing the timestamp to verify format
        try:
            datetime.strptime(task.created_at, "%Y-%m-%d %H:%M:%S")
            timestamp_valid = True
        except ValueError:
            timestamp_valid = False
        
        assert timestamp_valid is True
