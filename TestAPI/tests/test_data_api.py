import pytest
from unittest.mock import patch


class TestDataAPI:
    def test_fetch_data_api(self, data_service, mock_get_request):
        """
        Test the 5 layers by initiating a call through the Service.
        """
        response_model = data_service.fetch_and_validate_data()
        
        assert response_model is not None, "Expected a valid APIResponseData object"
        assert response_model.status_code == 200
        assert response_model.raw_data == {"success": True, "data": "dummy"}
        mock_get_request.assert_called_once()

    def test_create_data_api(self, data_service, mock_post_request, create_payload):
        """
        Test the 5 layers by initiating a POST call through the Service.
        """
        response_model = data_service.create_and_validate_data(create_payload)
        
        assert response_model is not None, "Expected a valid APIResponseData object"
        assert response_model.status_code == 201
        assert response_model.raw_data == {"success": True, "created_id": 123}
        mock_post_request.assert_called_once()


