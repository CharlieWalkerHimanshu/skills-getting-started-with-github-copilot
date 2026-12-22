import copy

import pytest
from fastapi.testclient import TestClient

from src.app import app, activities

# Snapshot of the original in-memory data to restore between tests
_ORIGINAL_ACTIVITIES = copy.deepcopy(activities)


@pytest.fixture
def client():
    """Provides a TestClient with activities reset to their original state."""
    activities.clear()
    activities.update(copy.deepcopy(_ORIGINAL_ACTIVITIES))
    return TestClient(app)
