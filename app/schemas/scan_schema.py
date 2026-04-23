from pydantic import BaseModel, HttpUrl
from typing import Optional

class ScanRequest(BaseModel):
    url: HttpUrl

class ScanResponse(BaseModel):
    url: str
    status_code: Optional[int] 
    response_time: Optional[int]
    title: Optional[str]
    is_secure: bool
    error: Optional[str]