# FastAPI Thread Info Demo

This is a FastAPI application that demonstrates thread information and blocking IO operations.

## Features

- Two API endpoints showing thread information
- Simulated blocking IO operations
- Pydantic models for request/response validation
- Interactive API documentation at `/docs`

## Setup

1. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the application:
   ```bash
   uvicorn main:app --reload
   ```

## API Endpoints

- `GET /api/thread-info-1`: First endpoint with 2-second blocking IO
- `GET /api/thread-info-2`: Second endpoint with 3-second blocking IO

## Accessing the API

- Interactive API documentation: http://localhost:8000/docs
- Alternative documentation: http://localhost:8000/redoc
- Direct endpoint: http://localhost:8000/api/thread-info-1

## Response Format

Both endpoints return JSON responses with the following structure:

```json
{
  "thread_id": 12345,
  "thread_name": "MainThread",
  "is_alive": true,
  "is_daemon": false,
  "native_id": 12345,
  "message": "This is the first API endpoint with blocking IO"
}
```
