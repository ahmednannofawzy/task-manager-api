# Task & Project Management REST API (Python & FastAPI)

A clean, modular RESTful Task Management backend API built with **Python** and **FastAPI**, featuring task CRUD operations, status and priority filtering, automatic `completed_at` timestamp tracking, status transition validation, and centralized JSON error responses.

## Architecture

The codebase separates routing, business logic, and data storage:

```text
Routes (app/routes) ──▶ Services (app/services) ──▶ Data (app/data)

    Routes (app/routes): Define HTTP endpoints, request schemas (Pydantic), and response payloads.

    Services (app/services): Enforce status and priority validation, filtering logic, state transitions, and completed_at management.

    Data (app/data): In-memory dataset for tasks.

Quick Start

    Create and activate a virtual environment
    Bash

    python -m venv .venv
    # Windows PowerShell
    .\.venv\Scripts\Activate.ps1

    Install dependencies
    Bash

    pip install -r requirements.txt

    Configure environment variables
    Bash

    cp .env.example .env
    # Windows PowerShell: Copy-Item .env.example .env

    Run the server
    Bash

    python -m app.main

The API runs on http://localhost:8000 by default (configurable via PORT in .env). Interactive Swagger docs are also available at http://localhost:8000/docs.
API Endpoints

    GET /health — Health check endpoint.

    GET /api/tasks — List all tasks (supports optional status_filter and priority query parameters).

    GET /api/tasks/{task_id} — Retrieve a single task by ID.

    POST /api/tasks — Create a new task (title, description, status, priority).

    PATCH /api/tasks/{task_id}/status — Update task status (todo, in_progress, done) and manage completed_at.

    DELETE /api/tasks/{task_id} — Delete a task by ID.

Example Requests & Responses
Update Task Status to Done (PATCH /api/tasks/2/status)

Request Body:
JSON

{
  "status": "done"
}

Response (200 OK):
JSON

{
  "message": "Task status updated",
  "data": {
    "id": 2,
    "title": "Set up API documentation",
    "description": "Document endpoints and sample JSON payloads in README.md",
    "status": "done",
    "priority": "medium",
    "completed_at": "2026-12-01T14:00:00.000000+00:00"
  }
}
```
