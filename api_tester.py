import time
from urllib.parse import urlparse

import requests


def validate_endpoint(url):
    """Validate the endpoint URL before making a request."""

    parsed = urlparse(url.strip())

    if parsed.scheme not in {"http", "https"}:
        raise ValueError("Only HTTP and HTTPS URLs are supported.")

    if not parsed.netloc or not parsed.hostname:
        raise ValueError("Enter a valid endpoint URL.")

    return url.strip()


def test_endpoint(url, method="GET", payload=None, timeout=10):
    """Send an HTTP request and measure its response time."""

    url = validate_endpoint(url)
    method = method.upper()

    if method not in {"GET", "POST"}:
        raise ValueError("Only GET and POST methods are supported.")

    start = time.perf_counter()

    try:
        if method == "GET":
            response = requests.get(
                url,
                timeout=timeout
            )

        else:
            response = requests.post(
                url,
                json=payload or {},
                timeout=timeout
            )

        elapsed = (time.perf_counter() - start) * 1000

        return {
            "URL": url,
            "Method": method,
            "Status Code": response.status_code,
            "Response Time (ms)": round(elapsed, 2),
            "Success": response.ok,
            "Response Size (Bytes)": len(response.content),
            "Result": "Success" if response.ok else "HTTP Error",
            "Error": ""
        }

    except requests.exceptions.Timeout:

        elapsed = (time.perf_counter() - start) * 1000

        return {
            "URL": url,
            "Method": method,
            "Status Code": None,
            "Response Time (ms)": round(elapsed, 2),
            "Success": False,
            "Response Size (Bytes)": 0,
            "Result": "Timeout",
            "Error": f"Request exceeded {timeout} seconds."
        }

    except requests.exceptions.RequestException as error:

        elapsed = (time.perf_counter() - start) * 1000

        return {
            "URL": url,
            "Method": method,
            "Status Code": None,
            "Response Time (ms)": round(elapsed, 2),
            "Success": False,
            "Response Size (Bytes)": 0,
            "Result": "Connection Error",
            "Error": str(error)
        }