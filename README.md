# Task API

A simple CRUD API built with FastAPI.

## Features

- Create tasks
- Read all tasks
- Read a task by ID
- Update tasks
- Delete tasks

## Requirements

- Python 3.10+
- FastAPI
- uvicorn

## Installation

```bash
pip install -r requirements.txt
```

## Run

```bash
uvicorn main:app --reload
```

The API will run at:

http://127.0.0.1:8000

Swagger UI:

http://127.0.0.1:8000/docs

## API Endpoints

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | / | API information |
| GET | /health | Health check |
| GET | /tasks | Get all tasks |
| GET | /tasks/{id} | Get one task |
| POST | /tasks | Create a task |
| PUT | /tasks/{id} | Update a task |
| DELETE | /tasks/{id} | Delete a task |

## Example curl

```bash
curl -i http://127.0.0.1:8000/tasks
```

Example output:

```text
HTTP/1.1 200 OK
content-type: application/json

[
  {
    "id":1,
    "title":"Study",
    "done":false
  }
]
```

## Swagger

![Swagger UI](images/swagger.png)
