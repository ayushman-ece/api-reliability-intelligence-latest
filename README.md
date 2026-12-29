# 🌐 API Testing & Reliability Intelligence

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![Streamlit](https://img.shields.io/badge/Framework-Streamlit-red)
![Requests](https://img.shields.io/badge/HTTP-Requests-green)
![Status](https://img.shields.io/badge/Project-Completed-success)

## Overview

API Testing & Reliability Intelligence is a Python-based
REST API testing and monitoring dashboard.

It tests HTTP endpoints, measures response times,
tracks HTTP status codes and summarizes API reliability.

## Problem Statement

Developers need to verify whether API endpoints respond
correctly and understand their response performance.

This application provides a simple interface for
testing endpoints and reviewing their results.

## Objectives

- Test REST API endpoints.
- Support GET and POST requests.
- Measure response times.
- Track HTTP status codes.
- Identify failed requests and timeouts.
- Calculate success rates.
- Compare endpoint performance.
- Export testing reports.

## Features

- API endpoint testing.
- GET and POST support.
- JSON request body support.
- Configurable request timeout.
- Response time measurement.
- HTTP status monitoring.
- Endpoint-wise performance analysis.
- Test history.
- Interactive charts.
- CSV report export.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core development |
| Requests | HTTP communication |
| Streamlit | Dashboard |
| Pandas | Result processing |
| Plotly | Visualization |

## Methodology

### Response Time

Response Time = Request Completion Time - Request Start Time

The application measures elapsed time in milliseconds.

### Success Rate

Success Rate = Successful Requests / Total Requests × 100

HTTP responses with status codes from 200 to 399
are treated as successful by the Requests library.

### Failure Classification

- HTTP Error
- Timeout
- Connection Error

## Installation

Clone the repository:

    git clone https://github.com/ayushman-ece/api-reliability-intelligence.git

Navigate into the project:

    cd api-reliability-intelligence

Create a virtual environment:

    python -m venv .venv

Activate it:

    .venv\Scripts\activate

Install dependencies:

    pip install -r requirements.txt

Run the dashboard:

    streamlit run app.py

## Testing Example

GET endpoint:

    https://httpbin.org/get

POST endpoint:

    https://httpbin.org/post

These are public demonstration endpoints.

## Limitations

- Supports GET and POST requests.
- Test history is stored only during the session.
- No automated recurring monitoring.
- Response time depends on network conditions.
- No authentication configuration is included.
- This is not a full load-testing tool.

## Security Note

Only test endpoints you own or have permission to access.

Do not expose an unrestricted endpoint-testing interface
to untrusted users. A public deployment should include
server-side destination restrictions, request limits
and appropriate access controls.

## Future Improvements

- PUT, PATCH and DELETE support.
- API authentication.
- Custom request headers.
- Response body validation.
- Scheduled health checks.
- Persistent test history.
- Alert notifications.
- API availability reports.

## Author

Ayushman Tiwari

GitHub:
https://github.com/ayushman-ece