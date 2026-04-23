from fastapi import FastAPI

from app.schemas.scan_schema import ScanRequest, ScanResponse
from app.services.scan_service import scan_url


app = FastAPI(
    title="Website Monitor Bot API",
    description="A website monitoring API for scanning status code, response time, and page title.",
    version="0.1.0",
)


@app.get("/health")
def health_check() -> dict:
    return {"status": "ok"}


@app.post("/scan", response_model=ScanResponse)
def scan_website(payload: ScanRequest) -> dict:
    return scan_url(str(payload.url))