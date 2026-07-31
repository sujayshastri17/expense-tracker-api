import os
import tempfile

import pytest
from fastapi.testclient import TestClient

from src.main import app
from src.routes import storage
from src.storage import ExpenseStorage


@pytest.fixture
def client():
    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        storage.file_path = temp_file.name
        storage._save([])

    client = TestClient(app)

    yield client

    os.remove(temp_file.name)