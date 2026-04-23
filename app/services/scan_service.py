import time
from typing import Optional

import httpx
from bs4 import BeautifulSoup

def extract_title(html: str) -> Optional[str]:
    soup = BeautifulSoup(html, 'html.parser')
    title_tag = soup.find('title')

    if title_tag is None:
        return None

    title = title_tag.get_text(strip=True)
    return title if title else None

def scan_url(url: str) -> dict:
    start_time = time.perf_counter()

    try:
        response = httpx.get(
            url,
            timeout=10.0,
            follow_redirects=True,
            headers={
                'User-Agent': "WebsiteMonitor/0.1"
                },
        )

        elapsed_ms = int((time.perf_counter() - start_time) * 1000)
        title = extract_title(response.text)

        return {
            'url': url,
            "status_code": response.status_code,
            "response_time_ms": elapsed_ms,
            "title": title,
            "is_secure": 200 <= response.status_code < 400,
            "error_message": None
        }
    
    except httpx.TimeoutException:
        return {
            'url': url,
            "status_code": None,
            "response_time_ms": elapsed_ms,
            "title": None,
            "is_secure": False,
            "error_message": "Request timed out"
        }
    
    except httpx.HTTPError as exc:
        elapsed_ms = int((time.perf_counter() - start_time) * 1000)
        return {
            'url': url,
            "status_code": None,
            "response_time_ms": elapsed_ms,
            "title": None,
            "is_secure": False,
            "error_message": str(exc),
        }