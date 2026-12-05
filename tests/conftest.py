"""
Pytest fixtures for the Mergington High School API tests.
"""
import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

# Ensure the src directory is importable
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from app import activities, app  # noqa: E402


@pytest.fixture
def client():
    """Provide a TestClient wired to the FastAPI app."""
    return TestClient(app)


@pytest.fixture(autouse=True)
def reset_activities():
    """Snapshot and restore the in-memory activities database around each test."""
    import copy

    original = copy.deepcopy(activities)
    yield
    activities.clear()
    activities.update(original)
