from TestAPI.endpoints.data_endpoint import DataEndpoint
from TestAPI.models.data_models import APIResponseData

class DataService:
    """Service layer for business logic and orchestrating endpoint calls."""
    def __init__(self, endpoint: DataEndpoint):
        self.endpoint = endpoint
        
    def fetch_and_validate_data(self) -> APIResponseData:
        """
        Action: Retrieve data.
        In a real service layer step, this might do complex setup before returning.
        """
        data_model = self.endpoint.get_data()
        return data_model

    def create_and_validate_data(self, payload: dict) -> APIResponseData:
        """
        Action: Create data using a POST request.
        """
        data_model = self.endpoint.create_data(payload=payload)
        return data_model
