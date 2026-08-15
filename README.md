# Todo API

A simple RESTful API built with FastAPI to manage a to-do list.

## Endpoints

- `POST /todos/create` — create a new todo
- `GET /todos/alltodos` — get all todos (optional: filter by title)
- `GET /todos/alltodos/{status}` — get todos by status
- `PUT /todos/update/{id}` — update a todo
- `PUT /todos/setstatus/{id}/{status}` — set todo status
- `DELETE /todos/delete/{id}` — delete a todo

## Status Options

- Not started
- In Progress
- Completed
- Paused

## Setup

pip install -r requirements.txt

## Run

python -m uvicorn main:app --reload
