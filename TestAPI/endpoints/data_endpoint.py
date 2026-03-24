from TestAPI.core.api_client import APIClient
from TestAPI.models.data_models import APIResponseData

class DataEndpoint:
    """Endpoint layer for interacting with /api/data."""
    def __init__(self, client: APIClient):
        self.client = client
        self.path = "/api/data"
        
    def get_data(self) -> APIResponseData:
        """Fetch data from the endpoint and return the Data Model."""
        response = self.client.get(self.path)
        return APIResponseData.from_response(response)

    def create_data(self, payload: dict) -> APIResponseData:
        """Create new data via the endpoint and return the Data Model."""
        response = self.client.post(self.path, json=payload)
        return APIResponseData.from_response(response)
