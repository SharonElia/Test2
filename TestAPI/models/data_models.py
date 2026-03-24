from dataclasses import dataclass
from typing import Any, Dict, Optional

@dataclass
class APIResponseData:
    """Data object representing the expected JSON from /api/data."""
    raw_data: Dict[str, Any]
    status_code: int
    error_message: Optional[str] = None
    
    @classmethod
    def from_response(cls, response):
        """Parse the requests.Response into our Model layer."""
        try:
            data = response.json()
            error = None
        except ValueError:
            data = {}
            error = "Invalid JSON response"
            
        return cls(
            raw_data=data,
            status_code=response.status_code,
            error_message=error
        )
