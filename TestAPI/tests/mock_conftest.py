import pytest
from unittest.mock import patch

@pytest.fixture
def mock_get_request():
    with patch('requests.Session.get') as mock_get:
        mock_get.return_value.status_code = 200
        mock_get.return_value.json.return_value = {"success": True, "data": "dummy"}
        yield mock_get

@pytest.fixture
def mock_post_request():
    with patch('requests.Session.post') as mock_post:
        mock_post.return_value.status_code = 201
        mock_post.return_value.json.return_value = {"success": True, "created_id": 123}
        yield mock_post

@pytest.fixture
def create_payload():
    return {"name": "test_item"}
