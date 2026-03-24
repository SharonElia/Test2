import pytest
from TestAPI.core.api_client import APIClient
from TestAPI.endpoints.data_endpoint import DataEndpoint
from TestAPI.services.data_service import DataService
from unittest.mock import patch

@pytest.fixture(scope="class", autouse=True)
def class_level_setup_teardown(request):
    """
    Setup before and teardown after every test class automatically.
    The rule states each test class should start and close from conftest.
    """
    print(f"\n[conftest] STARTING: {request.cls.__name__} setup")
    
    yield
    
    print(f"\n[conftest] CLOSING: {request.cls.__name__} teardown")




@pytest.fixture
def api_client():
    """Initializes the base HTTP Client."""
    # Connecting to the URL provided: https://example.com/api/data?api_key=YOUR_API_TOKEN
    return APIClient(base_url="https://example.com", api_key="YOUR_API_TOKEN")

@pytest.fixture
def data_endpoint(api_client):
    """Initializes the Endpoint layer."""
    return DataEndpoint(client=api_client)

@pytest.fixture
def data_service(data_endpoint):
    """Initializes the Service layer."""
    return DataService(endpoint=data_endpoint)


pytest_plugins = ["TestAPI.tests.mock_conftest"]
