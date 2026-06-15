# AI Agent Task Manager

## Overview

This project is a simple RESTful API built using FastAPI for managing AI agent tasks.

Each task contains:

* id
* agent_id
* description
* status

Supported task statuses:

* PENDING
* IN_PROGRESS
* COMPLETED
* FAILED

The application uses an in-memory Python dictionary for storage. No database is required.

---

## Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/agent-task-manager.git
cd agent-task-manager
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
uvicorn main:app --reload
```

API Documentation:

```text
http://127.0.0.1:8000/docs
```

---

## API Endpoints

### Create Task

POST /tasks

Request:

```json
{
  "agent_id": "agent-101",
  "description": "Analyze customer data"
}
```

---

### Get Task

GET /tasks/{id}

Example:

```bash
curl http://127.0.0.1:8000/tasks/1
```

---

### Update Task Status

PATCH /tasks/{id}/status

Request:

```json
{
  "status": "COMPLETED"
}
```

---

### List Tasks for Agent

GET /agents/{agent_id}/tasks

Example:

```bash
curl http://127.0.0.1:8000/agents/agent-101/tasks
```

---

## Error Handling

The API returns:

* 404 Not Found when a task does not exist.
* Validation errors for invalid request payloads.

---

## API Design

The API follows REST principles:

* POST for resource creation.
* GET for resource retrieval.
* PATCH for partial updates.
* Agent-specific tasks are grouped under /agents/{agent_id}/tasks.

---

## AI Assistance

ChatGPT was used for brainstorming project structure, reviewing implementation ideas, and documentation support.

All final implementation, testing, and code submission were completed by the author.
