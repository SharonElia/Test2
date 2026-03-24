import requests

class APIClient:
    """Core layer for making HTTP requests."""
    def __init__(self, base_url: str, api_key: str):
        if base_url.endswith("/"):
            base_url = base_url[:-1]
        self.base_url = base_url
            
        self.session = requests.Session()
        self.session.params = {"api_key": api_key}
        
    def get(self, path: str, **kwargs):
        """Execute a GET request."""
        if not path.startswith("/"):
            path = f"/{path}"
        url = f"{self.base_url}{path}"
        response = self.session.get(url, **kwargs)
        # Note: Testing endpoints often test failure statuses. 
        # We can raise an error here or let the user handle the response object.
        # For this skeleton, we'll return the response so the service layer can assert.
        return response

    def post(self, path: str, json: dict = None, **kwargs):
        """Execute a POST request."""
        if not path.startswith("/"):
            path = f"/{path}"
        url = f"{self.base_url}{path}"
        response = self.session.post(url, json=json, **kwargs)
        return response
