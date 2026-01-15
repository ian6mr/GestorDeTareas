"""
Fixtures for pytest tests
"""

import pytest
import os
import json
import tempfile
from models import Task
from storage import TaskStorage


@pytest.fixture
def sample_task():
    """Create a sample task for testing."""
    return Task(
        title="Test Task",
        description="This is a test task",
        task_id="test-id-123",
        status="pending",
        created_at="2026-01-15 12:00:00"
    )


@pytest.fixture
def sample_task_data():
    """Sample task data as dictionary."""
    return {
        "id": "test-id-456",
        "title": "Another Test",
        "description": "Another test task",
        "status": "completed",
        "created_at": "2026-01-15 13:00:00"
    }


@pytest.fixture
def temp_json_file():
    """Create a temporary JSON file for testing storage."""
    with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.json') as f:
        temp_path = f.name
        json.dump([], f)
    
    yield temp_path
    
    # Cleanup
    if os.path.exists(temp_path):
        os.remove(temp_path)


@pytest.fixture
def task_storage(temp_json_file):
    """Create a TaskStorage instance with temporary file."""
    return TaskStorage(temp_json_file)


@pytest.fixture
def sample_tasks_list():
    """Create a list of sample tasks."""
    return [
        Task(
            title="Task 1",
            description="First task",
            task_id="id-1",
            status="pending",
            created_at="2026-01-15 10:00:00"
        ),
        Task(
            title="Task 2",
            description="Second task",
            task_id="id-2",
            status="completed",
            created_at="2026-01-15 11:00:00"
        ),
        Task(
            title="Task 3",
            description="Third task",
            task_id="id-3",
            status="pending",
            created_at="2026-01-15 12:00:00"
        )
    ]
